# Пароли и получение ключей

Пароли и получение ключей — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Пароль обрабатывают функцией получения ключа с солью и явно выбранными затратами памяти и времени. Сохранённое представление хеша проверяют соответствующей функцией verify. KDF от готового ключа решает отдельную задачу: получает ключи для разных контекстов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L26165) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-passwords"></a>
## Пароли и получение ключей

### Хеширование и проверка пароля

Выберите соль и затраты вычисления; сохранённую строковую форму проверяют вместе с записанными в ней параметрами.

| Аргументы | Назначение и применение |
| --- | --- |
| `pass`, `passLen`, `passwd`, `passwdlen` | Пароль и его длина в байтах; NUL в конце строки в длину не входит. |
| `salt`, `saltLen`, `iterations`, `opslimit`, `memlimit`, `alg` | `salt` и параметры сохраняются для повторения вычисления. `iterations`/`opslimit` задают работу, `memlimit` — байты памяти, `alg` — конкретный вариант хеш пароля. |
| `out`, `outlen`, `str` | `out` принимает `outlen` байтов производного ключа. `str` принимает кодированный hash либо передаёт сохранённый hash в verify/needs_rehash. |
| APR: `key`, `ivSize`, `type`, `mode`, `doPad`, `f`, `p` | Passphrase создаёт `key` в pool `p` через crypto context `f`; `type`/`mode`/`doPad` выбирают шифр и padding. `ivSize` принимает требуемую длину IV. |

- [`crypto\crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L277)

  Создайте ключ на основе заданной фразы-пароля. По умолчанию для генерации ключа из парольной фразы используется алгоритм PBKDF2. Ожидается, что одна и та же фраза-пароль будет генерировать один и тот же ключ независимо от используемой серверной криптоплатформы. Ключ очищается при очистке context и может быть повторно использован в нескольких операциях шифрования или дешифрования.

  **Результат:** Возвращает APR_ENOKEY, если парольная фраза отсутствует или пуста, или если при создании ключа произошла внутренняя ошибка. APR_ENOCIPHER, если type или режим не поддерживается конкретной серверной частью. APR_EKEYTYPE, если type ключа неизвестен. APR_EPADDING, если заполнение было запрошено, но не поддерживается.
  APR_ENOTIMPL, если не реализовано.

  **Форма вызова [`apr_crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L277):**

  ```lm2
  crypto\apr_util\crypto_passphrase(input_key input_ivSize input_pass input_passLen input_salt input_saltLen input_type input_mode input_doPad input_iterations input_f input_p)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. Если *key — NULL, из пула будет создан apr_crypto_key_t. Если
  *ключ не NULL, *ключ должен указывать на ранее созданную structure.
  устарел: заменен на apr_crypto_key().

  </details>

  **Реализация C:** [apr_crypto.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=ru#line-477)

  Источник: [apr_crypto.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-316) · [Адаптер LMX: crypto.lm2:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-242) · [apr_crypto.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=ru#line-345) · [Адаптер LMX: crypto.lm2:242](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-242)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.ru.md#method-capi_67da53c606587b9c).

  **По теме:** [DevDocs: Указатели: связанный тип C](https://devdocs.io/c/language/pointer) · [Википедия: Apache Portable Runtime](https://ru.wikipedia.org/wiki/Apache_Portable_Runtime) · [Репозиторий: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L6184)

  С помощью этой function не забудьте сохранить все parameter, включая идентификатор алгоритма, чтобы получить детерминированный результат. Определения crypto_pwhash_*, включая crypto_pwhash_ALG_DEFAULT, могут измениться.

  **Форма вызова [`crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L6184):**

  ```lm2
  crypto\libsodium\crypto_pwhash(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
  ```

  **Реализация C:** [crypto_pwhash.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-129)

  Источник: [crypto_pwhash.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-97) · [Адаптер LMX: crypto.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6163) · [crypto_pwhash.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-104) · [Адаптер LMX: crypto.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3e0d22a24ca60e8b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L6771)

  **Форма вызова [`crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L6771):**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_default()
  ```

  **Реализация C:** [crypto_pwhash.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-21)

  Источник: [crypto_pwhash.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_462ebf0d292edb79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7845)

  **Форма вызова [`crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7845):**

  ```lm2
  crypto\libsodium\crypto_pwhash_bytes_max()
  ```

  **Реализация C:** [crypto_pwhash.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-33)

  Источник: [crypto_pwhash.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_641ab7449bbc48b6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7850)

  **Форма вызова [`crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7850):**

  ```lm2
  crypto\libsodium\crypto_pwhash_bytes_min()
  ```

  **Реализация C:** [crypto_pwhash.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-27)

  Источник: [crypto_pwhash.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e47bc0e0fd235559).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7855)

  **Форма вызова [`crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7855):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_interactive()
  ```

  **Реализация C:** [crypto_pwhash.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-99)

  Источник: [crypto_pwhash.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-79) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b47549ead5916342).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7860)

  **Форма вызова [`crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7860):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_max()
  ```

  **Реализация C:** [crypto_pwhash.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-87)

  Источник: [crypto_pwhash.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-71) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3edc9818b711d4cb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7865)

  **Форма вызова [`crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7865):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_min()
  ```

  **Реализация C:** [crypto_pwhash.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-81)

  Источник: [crypto_pwhash.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6b3683bb6ef66d78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7870)

  **Форма вызова [`crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7870):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_moderate()
  ```

  **Реализация C:** [crypto_pwhash.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-111)

  Источник: [crypto_pwhash.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-87) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_01ab61afd90aaba5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7875)

  **Форма вызова [`crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7875):**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_sensitive()
  ```

  **Реализация C:** [crypto_pwhash.c:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-123)

  Источник: [crypto_pwhash.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-95) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b8aa12e6db681b50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7880)

  **Форма вызова [`crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7880):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_interactive()
  ```

  **Реализация C:** [crypto_pwhash.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-93)

  Источник: [crypto_pwhash.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-75) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_488a42e56b223b3c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7885)

  **Форма вызова [`crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7885):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_max()
  ```

  **Реализация C:** [crypto_pwhash.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-75)

  Источник: [crypto_pwhash.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-63) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7fdbd2235227aa1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7890)

  **Форма вызова [`crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7890):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_min()
  ```

  **Реализация C:** [crypto_pwhash.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-69)

  Источник: [crypto_pwhash.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_54aad7121a08a62f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7895)

  **Форма вызова [`crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7895):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_moderate()
  ```

  **Реализация C:** [crypto_pwhash.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-105)

  Источник: [crypto_pwhash.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-83) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_48238ae2fec5fc08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7900)

  **Форма вызова [`crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7900):**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_sensitive()
  ```

  **Реализация C:** [crypto_pwhash.c:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-117)

  Источник: [crypto_pwhash.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a71ed2656325badf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7905)

  **Форма вызова [`crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7905):**

  ```lm2
  crypto\libsodium\crypto_pwhash_passwd_max()
  ```

  **Реализация C:** [crypto_pwhash.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-45)

  Источник: [crypto_pwhash.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0b7f91844ec94b70).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7910)

  **Форма вызова [`crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7910):**

  ```lm2
  crypto\libsodium\crypto_pwhash_passwd_min()
  ```

  **Реализация C:** [crypto_pwhash.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-39)

  Источник: [crypto_pwhash.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ed350b5cba3a1a2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6713)

  **Форма вызова [`crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6713):**

  ```lm2
  crypto\libsodium\crypto_pwhash_primitive()
  ```

  **Реализация C:** [crypto_pwhash.c:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-210)

  Источник: [crypto_pwhash.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-140) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_71608ed385645ed9).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7915)

  **Форма вызова [`crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7915):**

  ```lm2
  crypto\libsodium\crypto_pwhash_saltbytes()
  ```

  **Реализация C:** [crypto_pwhash.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-51)

  Источник: [crypto_pwhash.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3b0f4f2b473dc68f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L2589)

  Выходная string уже содержит все необходимые parameter, включая идентификатор алгоритма. string — это все, что необходимо сохранить для проверки пароля.

  **Форма вызова [`crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L2589):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **Реализация C:** [crypto_pwhash.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-148)

  Источник: [crypto_pwhash.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-110) · [Адаптер LMX: crypto.lm2:2574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2574) · [crypto_pwhash.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:2574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2574)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_fa4a2d7eb34af807).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L2569)

  **Форма вызова [`crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L2569):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_alg(input_out input_passwd input_passwdlen input_opslimit input_memlimit input_alg)
  ```

  **Реализация C:** [crypto_pwhash.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-157)

  Источник: [crypto_pwhash.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-122) · [Адаптер LMX: crypto.lm2:2554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2554)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c3d97821a6b58b39).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2747)

  **Форма вызова [`crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2747):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **Реализация C:** [crypto_pwhash.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-193)

  Источник: [crypto_pwhash.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-134) · [Адаптер LMX: crypto.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5450c06c674d3172).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2712)

  **Форма вызова [`crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2712):**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_verify(input_str input_passwd input_passwdlen)
  ```

  **Реализация C:** [crypto_pwhash.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-175)

  Источник: [crypto_pwhash.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-128) · [Адаптер LMX: crypto.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_6ecd6e766b26d4b4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7990)

  **Форма вызова [`crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7990):**

  ```lm2
  crypto\libsodium\crypto_pwhash_strbytes()
  ```

  <a id="worked-capi_efefb980a5ccbc1a"></a>
  **Пример на LMX · `crypto_pwhash_strbytes`**

  Сравним результат `crypto_pwhash_strbytes` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_pwhash_strbytes()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [crypto_pwhash.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-57)

  Источник: [crypto_pwhash.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_efefb980a5ccbc1a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6723)

  **Форма вызова [`crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6723):**

  ```lm2
  crypto\libsodium\crypto_pwhash_strprefix()
  ```

  **Реализация C:** [crypto_pwhash.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-63)

  Источник: [crypto_pwhash.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dafc0c6063816ab1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Argon2

Вход включает пароль, соль и параметры памяти и вычислений выбранного варианта Argon2.

| Аргументы | Назначение и применение |
| --- | --- |
| Monocypher: `inputs`, `extras` | `inputs` содержит pass/`salt` и их размеры; `extras` — необязательный ключ и дополнительные аутентифицируемые данные с размерами. `crypto_argon2_no_extras` задаёт пустые `extras`. |
| `config`, `work_area` | `config` выбирает Argon2d/i/id, nb_blocks, nb_passes и nb_lanes. Nb_blocks ≥ 8 × nb_lanes, nb_passes ≥ 1; `work_area` вмещает nb_blocks блоков по 1024 байта. |
| Libsodium: `passwd`, `passwdlen`, `salt`, `opslimit`, `memlimit`, `alg` | Пароль передаётся с длиной в байтах; `opslimit` и `memlimit` задают вычислительную стоимость и память в байтах. `alg` выбирает вариант Argon2. |
| `hash`, `hash_size`, `out`, `outlen`, `str` | `hash`/`out` принимает двоичный результат заданной длины; `str` используется для кодированного хеш пароля и его проверки. |

- [`crypto\crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L26788)

  **Форма вызова [`crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L26788):**

  ```lm2
  crypto\monocypher\crypto_argon2(input_hash input_hash_size input_work_area input_config input_inputs input_extras)
  ```

  **Реализация C:** [monocypher.c:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.c&lang=ru#line-749)

  Источник: [monocypher.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-181) · [Адаптер LMX: crypto.lm2:26774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26774)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_008a874a61beec3d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Исходник C: monocypher.h:181 (monocypher: crypto_argon2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Fmonocypher.h&lang=ru#line-181) · [Адаптер LMX: crypto.lm2:26774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26774)

- [`crypto\crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L6761)

  **Форма вызова [`crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L6761):**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_argon2i13()
  ```

  **Реализация C:** [crypto_pwhash.c:9](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-9)

  Источник: [crypto_pwhash.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dcc24781dac94f5d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L6766)

  **Форма вызова [`crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L6766):**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_argon2id13()
  ```

  **Реализация C:** [crypto_pwhash.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fcrypto_pwhash.c&lang=ru#line-15)

  Источник: [crypto_pwhash.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c60a76e3863a31bc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L6196)

  **Форма вызова [`crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L6196):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
  ```

  **Реализация C:** [pwhash_argon2i.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-140)

  Источник: [crypto_pwhash_argon2i.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1b3b04342955c580).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L6776)

  **Форма вызова [`crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L6776):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_alg_argon2i13()
  ```

  **Реализация C:** [pwhash_argon2i.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-22)

  Источник: [crypto_pwhash_argon2i.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_395acf7fa0fb036a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7685)

  **Форма вызова [`crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7685):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_bytes_max()
  ```

  **Реализация C:** [pwhash_argon2i.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-35)

  Источник: [crypto_pwhash_argon2i.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8598a375b1ee9722).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7690)

  **Форма вызова [`crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7690):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_bytes_min()
  ```

  **Реализация C:** [pwhash_argon2i.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-28)

  Источник: [crypto_pwhash_argon2i.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7227bc505a5cf7ad).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7695)

  **Форма вызова [`crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7695):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_interactive()
  ```

  **Реализация C:** [pwhash_argon2i.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-110)

  Источник: [crypto_pwhash_argon2i.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_583a4c9aae5d55e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7700)

  **Форма вызова [`crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7700):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_max()
  ```

  **Реализация C:** [pwhash_argon2i.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-97)

  Источник: [crypto_pwhash_argon2i.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-64) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_07be4f3a23c0f9c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7705)

  **Форма вызова [`crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7705):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_min()
  ```

  **Реализация C:** [pwhash_argon2i.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-90)

  Источник: [crypto_pwhash_argon2i.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4a746d5b651c5a43).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7710)

  **Форма вызова [`crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7710):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_moderate()
  ```

  **Реализация C:** [pwhash_argon2i.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-122)

  Источник: [crypto_pwhash_argon2i.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f155883aac27aa83).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7715)

  **Форма вызова [`crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7715):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_sensitive()
  ```

  **Реализация C:** [pwhash_argon2i.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-134)

  Источник: [crypto_pwhash_argon2i.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_911838eb5a2a225c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7720)

  **Форма вызова [`crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7720):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_interactive()
  ```

  **Реализация C:** [pwhash_argon2i.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-104)

  Источник: [crypto_pwhash_argon2i.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-68) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3ad31b8bd742c2dd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7725)

  **Форма вызова [`crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7725):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_max()
  ```

  **Реализация C:** [pwhash_argon2i.c:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-83)

  Источник: [crypto_pwhash_argon2i.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_697526603beb562f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7730)

  **Форма вызова [`crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7730):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_min()
  ```

  **Реализация C:** [pwhash_argon2i.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-76)

  Источник: [crypto_pwhash_argon2i.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3150234ac34f0b9e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7735)

  **Форма вызова [`crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7735):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_moderate()
  ```

  **Реализация C:** [pwhash_argon2i.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-116)

  Источник: [crypto_pwhash_argon2i.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-76) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8745c2ce5ff3be4c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7740)

  **Форма вызова [`crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7740):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_sensitive()
  ```

  **Реализация C:** [pwhash_argon2i.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-128)

  Источник: [crypto_pwhash_argon2i.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_da3e16fdd06cc600).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7745)

  **Форма вызова [`crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7745):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_passwd_max()
  ```

  **Реализация C:** [pwhash_argon2i.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-49)

  Источник: [crypto_pwhash_argon2i.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_3253e273c3409d40).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7750)

  **Форма вызова [`crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7750):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_passwd_min()
  ```

  **Реализация C:** [pwhash_argon2i.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-42)

  Источник: [crypto_pwhash_argon2i.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9defaa42f57fe75b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7755)

  **Форма вызова [`crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7755):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_saltbytes()
  ```

  **Реализация C:** [pwhash_argon2i.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-56)

  Источник: [crypto_pwhash_argon2i.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_21ea4b56c1dff81d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L2607)

  **Форма вызова [`crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L2607):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_argon2i.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-186)

  Источник: [crypto_pwhash_argon2i.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-101) · [Адаптер LMX: crypto.lm2:2594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e45c94511910ca69).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2726)

  **Форма вызова [`crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2726):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_argon2i.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-283)

  Источник: [crypto_pwhash_argon2i.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-114) · [Адаптер LMX: crypto.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_554bb3b02d59ee3e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2691)

  **Форма вызова [`crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2691):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str_verify(input_str input_passwd input_passwdlen)
  ```

  **Реализация C:** [pwhash_argon2i.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-217)

  Источник: [crypto_pwhash_argon2i.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-108) · [Адаптер LMX: crypto.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_da1133c3298e42ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7760)

  **Форма вызова [`crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7760):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_strbytes()
  ```

  <a id="worked-capi_df799ca12c52ef72"></a>
  **Пример на LMX · `crypto_pwhash_argon2i_strbytes`**

  Сравним результат `crypto_pwhash_argon2i_strbytes` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_pwhash_argon2i_strbytes()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pwhash_argon2i.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-64)

  Источник: [crypto_pwhash_argon2i.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_df799ca12c52ef72).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6703)

  **Форма вызова [`crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6703):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_strprefix()
  ```

  **Реализация C:** [pwhash_argon2i.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-70)

  Источник: [crypto_pwhash_argon2i.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2i.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9767667f50beb2e5).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L6208)

  **Форма вызова [`crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L6208):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit input_alg)
  ```

  **Реализация C:** [pwhash_argon2id.c:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-136)

  Источник: [crypto_pwhash_argon2id.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-91) · [Адаптер LMX: crypto.lm2:6163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5fee9e0711941ec0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L6781)

  **Форма вызова [`crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L6781):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_alg_argon2id13()
  ```

  **Реализация C:** [pwhash_argon2id.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-18)

  Источник: [crypto_pwhash_argon2id.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6751)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0c22c1891d171433).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7765)

  **Форма вызова [`crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7765):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_bytes_max()
  ```

  **Реализация C:** [pwhash_argon2id.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-31)

  Источник: [crypto_pwhash_argon2id.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_13bb9553631dec1c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7770)

  **Форма вызова [`crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7770):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_bytes_min()
  ```

  **Реализация C:** [pwhash_argon2id.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-24)

  Источник: [crypto_pwhash_argon2id.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_16c40e0591b4c8f0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7775)

  **Форма вызова [`crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7775):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_interactive()
  ```

  **Реализация C:** [pwhash_argon2id.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-106)

  Источник: [crypto_pwhash_argon2id.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-72) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8fead4cac59e58d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7780)

  **Форма вызова [`crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7780):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_max()
  ```

  **Реализация C:** [pwhash_argon2id.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-93)

  Источник: [crypto_pwhash_argon2id.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-64) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d4704c7f96beb590).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7785)

  **Форма вызова [`crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7785):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_min()
  ```

  **Реализация C:** [pwhash_argon2id.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-86)

  Источник: [crypto_pwhash_argon2id.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-59) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d973cb2baad79e98).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7790)

  **Форма вызова [`crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7790):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_moderate()
  ```

  **Реализация C:** [pwhash_argon2id.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-118)

  Источник: [crypto_pwhash_argon2id.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ae8031a172111465).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7795)

  **Форма вызова [`crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7795):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_sensitive()
  ```

  **Реализация C:** [pwhash_argon2id.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-130)

  Источник: [crypto_pwhash_argon2id.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-88) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_8de48d923bf20e18).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7800)

  **Форма вызова [`crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7800):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_interactive()
  ```

  **Реализация C:** [pwhash_argon2id.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-100)

  Источник: [crypto_pwhash_argon2id.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-68) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2f87dd5bab364025).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7805)

  **Форма вызова [`crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7805):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_max()
  ```

  **Реализация C:** [pwhash_argon2id.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-79)

  Источник: [crypto_pwhash_argon2id.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-55) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_0e338a175c96c300).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7810)

  **Форма вызова [`crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7810):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_min()
  ```

  **Реализация C:** [pwhash_argon2id.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-72)

  Источник: [crypto_pwhash_argon2id.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-51) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d57359cd2e9417ec).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7815)

  **Форма вызова [`crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7815):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_moderate()
  ```

  **Реализация C:** [pwhash_argon2id.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-112)

  Источник: [crypto_pwhash_argon2id.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-76) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_803061d855ed43a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7820)

  **Форма вызова [`crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7820):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_sensitive()
  ```

  **Реализация C:** [pwhash_argon2id.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-124)

  Источник: [crypto_pwhash_argon2id.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5152039162c9f07d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7825)

  **Форма вызова [`crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7825):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_passwd_max()
  ```

  **Реализация C:** [pwhash_argon2id.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-45)

  Источник: [crypto_pwhash_argon2id.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dce9e92f2fa3e92a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7830)

  **Форма вызова [`crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7830):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_passwd_min()
  ```

  **Реализация C:** [pwhash_argon2id.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-38)

  Источник: [crypto_pwhash_argon2id.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_dc958171ca833fb1).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7835)

  **Форма вызова [`crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7835):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_saltbytes()
  ```

  **Реализация C:** [pwhash_argon2id.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-52)

  Источник: [crypto_pwhash_argon2id.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_01e7a85deb6823f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L2625)

  **Форма вызова [`crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L2625):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_argon2id.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-182)

  Источник: [crypto_pwhash_argon2id.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-101) · [Адаптер LMX: crypto.lm2:2612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_092e8b9e2219a0a2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2733)

  **Форма вызова [`crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2733):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_argon2i.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2i.c&lang=ru#line-290)

  Источник: [crypto_pwhash_argon2id.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-114) · [Адаптер LMX: crypto.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_823c81712694244a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2698)

  **Форма вызова [`crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2698):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str_verify(input_str input_passwd input_passwdlen)
  ```

  **Реализация C:** [pwhash_argon2id.c:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-213)

  Источник: [crypto_pwhash_argon2id.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-108) · [Адаптер LMX: crypto.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e429f4ff4397af81).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7840)

  **Форма вызова [`crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7840):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_strbytes()
  ```

  **Реализация C:** [pwhash_argon2id.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-60)

  Источник: [crypto_pwhash_argon2id.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-43) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_38876971f833cb8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6708)

  **Форма вызова [`crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6708):**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_strprefix()
  ```

  **Реализация C:** [pwhash_argon2id.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fargon2%2Fpwhash_argon2id.c&lang=ru#line-66)

  Источник: [crypto_pwhash_argon2id.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_argon2id.h&lang=ru#line-47) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_230ffc520549a12a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Ключи из готового ключевого материала

Получение дочерних ключей связывает исходный ключ с контекстом, идентификатором или дополнительными данными выбранной KDF.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `k`, `subkey`, `subkey_len`, `subkey_id`, `ctx` | Libsodium KDF получает основной ключ, числовой `subkey` ID и фиксированный context; `subkey` принимает `subkey_len` байтов. Keygen заполняет основной ключ. |
| PSA: `operation`, `alg`, `capacity`, `step` | `operation` хранит derivation; `alg` выбирает алгоритм, `step` — роль следующего входа. `capacity` ограничивает число выводимых байтов. |
| `data`, `data_length`, `value`, `private_key`, `peer_key`, `peer_key_length` | Входом выбранного `step` служат байты, целое значение либо материал `key` agreement. Private `key` задаётся ID, peer `key` — буфером. |
| `output`, `output_length`, `attributes`, `expected`, `expected_length` | `output` получает производные байты; output_key создаёт `key` по `attributes`. Verify сравнивает derivation с `expected` заданной длины. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Дополнительные параметры создания производного ключа. Форма custom читает описание `custom` и отдельные байты `custom_data`; форма ext читает `params`, а `params_data_length` задаёт длину `params->data` в байтах. |

- [`crypto\crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7480)

  **Форма вызова [`crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7480):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_bytes_max()
  ```

  **Реализация C:** [kdf_blake2b.c:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=ru#line-14)

  Источник: [crypto_kdf_blake2b.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_blake2b.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1619d7b83e6d8931).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7485)

  **Форма вызова [`crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7485):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_bytes_min()
  ```

  **Реализация C:** [kdf_blake2b.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=ru#line-8)

  Источник: [crypto_kdf_blake2b.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_blake2b.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d3fd4687f2599436).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7490)

  **Форма вызова [`crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7490):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_contextbytes()
  ```

  **Реализация C:** [kdf_blake2b.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=ru#line-20)

  Источник: [crypto_kdf_blake2b.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_blake2b.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_2c071fd297575f50).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L5988)

  **Форма вызова [`crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L5988):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_derive_from_key(input_subkey input_subkey_len input_subkey_id input_ctx input_key)
  ```

  **Реализация C:** [kdf_blake2b.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=ru#line-31)

  Источник: [crypto_kdf_blake2b.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_blake2b.h&lang=ru#line-34) · [Адаптер LMX: crypto.lm2:5974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5974)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d7718089b83fb59d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7495)

  **Форма вызова [`crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7495):**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_keybytes()
  ```

  **Реализация C:** [kdf_blake2b.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fblake2b%2Fkdf_blake2b.c&lang=ru#line-26)

  Источник: [crypto_kdf_blake2b.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_blake2b.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c029dd1a84038832).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7500)

  **Форма вызова [`crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7500):**

  ```lm2
  crypto\libsodium\crypto_kdf_bytes_max()
  ```

  **Реализация C:** [crypto_kdf.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-18)

  Источник: [crypto_kdf.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-23) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c9e7d3cc37df892f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7505)

  **Форма вызова [`crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7505):**

  ```lm2
  crypto\libsodium\crypto_kdf_bytes_min()
  ```

  **Реализация C:** [crypto_kdf.c:12](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-12)

  Источник: [crypto_kdf.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b1025be23f553c8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7510)

  **Форма вызова [`crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7510):**

  ```lm2
  crypto\libsodium\crypto_kdf_contextbytes()
  ```

  **Реализация C:** [crypto_kdf.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-24)

  Источник: [crypto_kdf.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-27) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_85567a7eda122d4e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L5969)

  **Форма вызова [`crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L5969):**

  ```lm2
  crypto\libsodium\crypto_kdf_derive_from_key(input_subkey input_subkey_len input_subkey_id input_ctx input_key)
  ```

  **Реализация C:** [crypto_kdf.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-36)

  Источник: [crypto_kdf.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-39) · [Адаптер LMX: crypto.lm2:5955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5955)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c1263ef774ba3c78).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7555)

  **Форма вызова [`crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7555):**

  ```lm2
  crypto\libsodium\crypto_kdf_keybytes()
  ```

  **Реализация C:** [crypto_kdf.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-30)

  Источник: [crypto_kdf.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-31) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b66efed617127f94).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8894)

  **Форма вызова [`crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8894):**

  ```lm2
  crypto\libsodium\crypto_kdf_keygen(input_k)
  ```

  **Реализация C:** [crypto_kdf.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-46)

  Источник: [crypto_kdf.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-46) · [Адаптер LMX: crypto.lm2:8890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8890)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d93ab2862c3b5409).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6683)

  **Форма вызова [`crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6683):**

  ```lm2
  crypto\libsodium\crypto_kdf_primitive()
  ```

  **Реализация C:** [crypto_kdf.c:6](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fcrypto_kdf.c&lang=ru#line-6)

  Источник: [crypto_kdf.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf.h&lang=ru#line-35) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_bedff9519fb84c08).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24419)

  Прервать операцию получения ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24419):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции \c. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_key_derivation_setup().

  Эту function можно вызвать в любое время после инициализации object операции, как описано в #psa_key_derivation_operation_t.

  В частности, допустимо дважды вызвать psa_key_derivation_abort() или вызвать psa_key_derivation_abort() для операции, которая не была настроена.

  </details>

  **Реализация C:** [psa_crypto.c:5726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5726)

  Источник: [crypto.h:4082](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4082) · [Адаптер LMX: crypto.lm2:24409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24409) · [crypto.h:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4105) · [Адаптер LMX: crypto.lm2:24409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24409)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_dbb04053485ce555).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L14928)

  Получите текущую мощность операции получения ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L14928):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_get_capacity(input_operation input_capacity)
  ```

  <a id="worked-capi_bac40cc3f1cab66d"></a>
  **Пример на LMX · `psa_key_derivation_get_capacity`**

  Вызовем `psa_key_derivation_get_capacity` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  crypto\mbedtls\psa_status_t: observed := crypto\mbedtls\psa_key_derivation_get_capacity(operation capacity)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Емкость производного ключа — это максимальное количество byte, которое оно может вернуть. Когда вы получаете *N* byte вывода в результате операции создания ключа, это уменьшает его емкость на *N*.

  </details>

  **Реализация C:** [psa_crypto.c:5796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5796)

  Источник: [crypto.h:3317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3317) · [Адаптер LMX: crypto.lm2:14915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14915) · [crypto.h:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3336) · [Адаптер LMX: crypto.lm2:14915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14915)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bac40cc3f1cab66d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L20778)

  Предоставьте входные данные для получения ключа или соглашения о ключах.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Состояние операции недопустимо для этого входа `step`, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L20778):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_bytes(input_operation input_step input_data input_data_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Какие входные данные необходимы и в каком порядке зависит от алгоритма.
  Дополнительную информацию см. в документации по каждому алгоритму получения ключа или согласования ключей.

  Эта function передает прямые входные данные, что обычно подходит для несекретных входных данных. Чтобы передать секретный ввод, который должен находиться в ключевом object, вызовите psa_key_derivation_input_key() вместо этой function.
  Дополнительную информацию см. в документации по отдельным type шагов (значения `PSA_KEY_DERIVATION_INPUT_xxx` type ::psa_key_derivation_step_t).

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  шаг несовместим с алгоритмом операции, или шаг не допускает прямого ввода.

  </details>

  **Реализация C:** [psa_crypto.c:7676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-7676)

  Источник: [crypto.h:3377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3377) · [Адаптер LMX: crypto.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20759) · [crypto.h:3417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3417) · [Адаптер LMX: crypto.lm2:20759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20759)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a9d7d109f6208d89).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L20858)

  Введите числовой ввод для получения ключа или соглашения о ключах.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Состояние операции недопустимо для этого входа `step`, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L20858):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_integer(input_operation input_step input_value)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Какие входные данные необходимы и в каком порядке зависит от алгоритма.
  Однако, когда алгоритм требует определенного порядка, числовые входные данные обычно идут первыми, поскольку они, как правило, являются parameter конфигурации.
  Дополнительную информацию см. в документации по каждому алгоритму получения ключа или согласования ключей.

  Эта function используется для входных данных, которые представляют собой неотрицательные integer фиксированного размера.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  шаг несовместим с алгоритмом операции, или шаг не позволяет вводить числовые значения.

  </details>

  **Реализация C:** [psa_crypto.c:7697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-7697)

  Источник: [crypto.h:3423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3423) · [Адаптер LMX: crypto.lm2:20841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20841) · [crypto.h:3460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3460) · [Адаптер LMX: crypto.lm2:20841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20841)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_272ab15948d727d7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L20836)

  Предоставьте входные данные для получения ключа в виде ключа.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED Ключ не допускает ни #PSA_KEY_USAGE_DERIVE, ни
  #PSA_KEY_USAGE_VERIFY_DERIVATION, или этот алгоритм не поддерживается.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Состояние операции недопустимо для этого входа `step`, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L20836):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_key(input_operation input_step input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Какие входные данные необходимы и в каком порядке зависит от алгоритма.
  Дополнительную информацию см. в документации по каждому алгоритму получения ключа или согласования ключей.

  Эта function получает входные данные от ключевого object, что обычно подходит для секретных входных данных или для несекретных string персонализации, хранящихся в хранилище ключей. Чтобы передать несекретный parameter, которого нет в хранилище ключей, вызовите psa_key_derivation_input_bytes() вместо этой function.
  Дополнительную информацию см. в документации по отдельным type шагов (значения `PSA_KEY_DERIVATION_INPUT_xxx` type ::psa_key_derivation_step_t).

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  шаг несовместим с алгоритмом операции, либо шаг не допускает ввода с клавиатуры данного type или вообще не допускает ввода с клавиатуры.

  Примечание. После завершения всех этапов ввода операции позволят:
  - psa_key_derivation_output_bytes(), если каждый ввод был либо прямым вводом, либо ключом с установленным #PSA_KEY_USAGE_DERIVE;
  - psa_key_derivation_output_key() или psa_key_derivation_output_key_custom(), если входные данные для шага
  #PSA_KEY_DERIVATION_INPUT_SECRET или #PSA_KEY_DERIVATION_INPUT_PASSWORD был из слота ключа с #PSA_KEY_USAGE_DERIVE, а каждый второй ввод был либо прямым вводом, либо ключом с установленным #PSA_KEY_USAGE_DERIVE;
  - psa_key_derivation_verify_bytes(), если каждый ввод был либо прямым вводом, либо ключом с установленным #PSA_KEY_USAGE_VERIFY_DERIVATION;
  - psa_key_derivation_verify_key() при тех же условиях, что и
  psa_key_derivation_verify_bytes().

  </details>

  **Реализация C:** [psa_crypto.c:7705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-7705)

  Источник: [crypto.h:3465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3465) · [Адаптер LMX: crypto.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20816) · [crypto.h:3528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3528) · [Адаптер LMX: crypto.lm2:20816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20816)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_88d03291682cb896).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L20811)

  Выполните соглашение о ключах и используйте общий секрет в качестве входных данных для получения ключа.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Состояние операции недопустимо для этого соглашения о ключах `step`, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L20811):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_key_agreement(input_operation input_step input_private_key input_peer_key input_peer_key_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм согласования ключей принимает два входных параметра: private key `private_key` и public key `peer_key.`. Результат этой function передается в качестве входных данных для получения ключа.
  Выходные данные этого вывода ключа можно извлечь, прочитав результирующую операцию по созданию ключей и другого криптографического материала.

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  alg (значение `PSA_ALG_XXX` такое, что
  #PSA_ALG_IS_KEY_AGREEMENT(`alg`)  — правда, #PSA_ALG_IS_RAW_KEY_AGREEMENT(`alg`)
   — ложь).
  Операция должна быть готова к вводу type `step.`
  private_key , несовместимого с `alg`, или `peer_key`, недопустимого для `alg`, или несовместимого с private_key, или `step`, не допускающего ввода в результате соглашения о ключах.
  alg не поддерживается или не является алгоритмом получения ключей.

  </details>

  **Реализация C:** [psa_crypto.c:7855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-7855)

  Источник: [crypto.h:3533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3533) · [Адаптер LMX: crypto.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20783) · [crypto.h:3596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3596) · [Адаптер LMX: crypto.lm2:20783](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20783)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bc63c1a5421d6f8d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22243)

  Возвращает начальное значение для object операции получения ключа.

  **Форма вызова [`psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22243):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_operation_init()
  ```

  **Реализация в заголовке:** [crypto_struct.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=ru#line-219) · [Адаптер LMX: crypto.lm2:22237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22237)

  Источник: [crypto.h:3250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3250) · [Адаптер LMX: crypto.lm2:22237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22237) · [crypto.h:3252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3252) · [Адаптер LMX: crypto.lm2:22237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_df5f005509b37845).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L20908)

  Считайте некоторые данные из операции получения ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_PERMITTED Одним из входных данных был ключ, политика которого не позволяла
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_DATA Емкость операции была меньше, чем
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и выполнить все необходимые шаги ввода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L20908):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_bytes(input_operation input_output input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вычисляет выходные byte алгоритма получения ключа и возвращает эти byte.
  Если вы рассматриваете выходные данные получения ключа как stream byte, эта function деструктивно считывает запрошенное количество byte из stream.
  Производительность операции уменьшается на количество прочитанных byte.

  Если эта function возвращает статус ошибки, отличный от
  #PSA_ERROR_INSUFFICIENT_DATA, операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  output_length bytes. Обратите внимание, что в этом случае выходные данные не записываются в output buffer.
  Емкость операции установлена ​​на 0, поэтому последующие вызовы этой function не будут успешными, даже при меньшем output buffer.

  </details>

  **Реализация C:** [psa_crypto.c:6260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-6260)

  Источник: [crypto.h:3603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3603) · [Адаптер LMX: crypto.lm2:20891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20891) · [crypto.h:3643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3643) · [Адаптер LMX: crypto.lm2:20891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20891)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_74efe395d72e9c0b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L14876)

  Получите ключ на основе текущей операции получения ключа.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_INSUFFICIENT_DATA Недостаточно данных для создания нужного ключа.
  Обратите внимание, что в этом случае выходные данные не записываются в output buffer.
  Емкость операции установлена ​​на 0, поэтому последующие вызовы этой function не будут успешными, даже при меньшем output buffer.
  #PSA_ERROR_NOT_SUPPORTED type или размер ключа не поддерживаются ни реализацией в целом, ни в этом конкретном месте.
  #PSA_ERROR_INVALID_ARGUMENT Указанные атрибуты ключа недопустимы для данной операции.
  #PSA_ERROR_NOT_PERMITTED #PSA_KEY_DERIVATION_INPUT_SECRET или
  #PSA_KEY_DERIVATION_INPUT_PASSWORD ввод через ключ не осуществлялся; или один из входных данных был ключом, политика которого не позволяла
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и выполнить все необходимые шаги ввода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L14876):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key(input_attributes input_operation input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вычисляет выходные byte алгоритма получения ключа и использует эти byte для детерминированной генерации ключа.
  Местоположение ключа, политика использования, type и размер берутся из атрибутов.

  Если вы рассматриваете выходные данные получения ключа как stream byte, эта function деструктивно считывает из stream столько byte, сколько требуется.
  Производительность операции уменьшается на количество прочитанных byte.

  Если эта function возвращает статус ошибки, отличный от
  #PSA_ERROR_INSUFFICIENT_DATA, операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  Сколько выходных данных создается и потребляется в результате операции, а также способ получения ключа, зависит от type ключа и размера ключа (обозначенного ниже `bits`):

  - Для type ключей, для которых ключ представляет собой произвольную последовательность byte заданного размера, эта function функционально эквивалентна вызову #psa_key_derivation_output_bytes и передаче результирующего вывода в #psa_import_key.
  Однако эта function имеет преимущества безопасности:
  если реализация обеспечивает границу изоляции, то ключевой материал не отображается за пределами границы изоляции.
  Как следствие, для этих type ключей эта function всегда потребляет ровно (`bits` / 8) byte из операции.
  Следующие type ключей, определенные в этой спецификации, следуют этой схеме:

  - #PSA_KEY_TYPE_AES;
  - #PSA_KEY_TYPE_ARIA;
  - #PSA_KEY_TYPE_CAMELLIA;
  - #PSA_KEY_TYPE_DERIVE;
  - #PSA_KEY_TYPE_HMAC;
  - #PSA_KEY_TYPE_PASSWORD_HASH.

  - Для ключей ECC на эллиптической кривой Монтгомери (#PSA_KEY_TYPE_ECC_KEY_PAIR(`curve`) , где `curve` обозначает кривую Монтгомери), эта function всегда рисует string byte, длина которой определяется кривой, и соответствующим образом устанавливает обязательные bit. То есть:

  - Curve25519 (#PSA_ECC_FAMILY_MONTGOMERY, 255 bits): рисует байтовую string 32 и обрабатывает ее, как указано в RFC 7748 §5.
  - Curve448 (#PSA_ECC_FAMILY_MONTGOMERY, 448 bits): рисует байтовую string 56 и обрабатывает ее, как указано в RFC 7748 §5.

  - Для type ключей, для которых ключ представлен одной последовательностью bit с ограничениями относительно того, какие последовательности bit приемлемы, эта function рисует string byte длиной (`bits` / 8) bytes, округленной до ближайшего integer byte). Если полученная string byte приемлема, она становится ключом, в противном случае нарисованные byte отбрасываются.
  Этот процесс повторяется до тех пор, пока не будет нарисована приемлемая string byte.
  string byte, полученная в результате операции, интерпретируется так, как указано для вывода, создаваемого psa_export_key().
  Следующие type ключей, определенные в этой спецификации, следуют этой схеме:

  - #PSA_KEY_TYPE_DES.
  Принудительно установите bit четности, но отбросьте запрещенные слабые ключи.
  Для ключа 2 и тройного ключа 3 DES три ключа генерируются последовательно (например, для тройного ключа 3 DES, если первые byte 8 указывают слабый ключ, а следующие byte 8 не делайте этого, отбросьте первые byte 8, используйте следующие byte 8 в качестве первого ключа и продолжайте читать выходные данные операции для получения двух других ключей).
  - Ключи Диффи-Хеллмана с конечными field (#PSA_KEY_TYPE_DH_KEY_PAIR(`group`)
  , где `group` обозначает любую группу Диффи-Хеллмана) и ключи ECC на эллиптической кривой Вейерштрасса (#PSA_KEY_TYPE_ECC_KEY_PAIR(`curve`) , где `curve` обозначает кривую Вейерштрасса).
  Для этих type ключей интерпретируйте string byte как integer в обратном порядке. Отбросьте его, если он не находится в диапазоне [0, *N* - 2], где *N* — граница области private key (штрих *p* для Диффи-Хеллмана, субпростой *q* для DSA или порядок базовой точки кривой для ECC).
  Добавьте 1 к полученному integer и используйте его в качестве private key *x*.
  Этот method обеспечивает соответствие стандартам NIST, в частности method, названным "key-pair generation by testing candidates" в NIST SP 800-56A §5.6.1.1.4  для Диффи-Хеллмана,
  в FIPS 186-4 §B.1.2 для DSA и в NIST SP 800-56A §5.6.1.2.2  или FIPS 186-4 §B.4.2 для ключей с эллиптической кривой.

  — Для других type ключей, включая #PSA_KEY_TYPE_RSA_KEY_PAIR, способ использования выходных данных операции определяется реализацией.

  Во всех случаях считанные данные отбрасываются из операции.
  Производительность операции уменьшается на количество прочитанных byte.

  Для алгоритмов, которые выполняют шаг ввода #PSA_KEY_DERIVATION_INPUT_SECRET, входные данные для этого шага должны быть предоставлены с помощью psa_key_derivation_input_key().
  Будущие версии этой спецификации могут включать дополнительные ограничения на производный ключ, основанные на атрибутах и стойкости secret key.

  0 при сбое.

  Примечание. Эта function эквивалентна вызову psa_key_derivation_output_key_custom() с пользовательскими производственными parameter #PSA_CUSTOM_KEY_PARAMETERS_INIT и `custom_data_length == 0` (т. е. `custom_data` пуст).

  </details>

  **Реализация C:** [psa_crypto.c:6748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-6748)

  Источник: [crypto.h:3648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3648) · [Адаптер LMX: crypto.lm2:14848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14848) · [crypto.h:3798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3798) · [Адаптер LMX: crypto.lm2:14848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_550ea21bd2f54098).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L14803)

  Получите ключ на основе текущей операции по созданию ключа с настраиваемыми производственными parameter.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_INSUFFICIENT_DATA Недостаточно данных для создания нужного ключа.
  Обратите внимание, что в этом случае выходные данные не записываются в output buffer.
  Емкость операции установлена ​​на 0, поэтому последующие вызовы этой function не будут успешными, даже при меньшем output buffer.
  #PSA_ERROR_NOT_SUPPORTED type или размер ключа не поддерживаются ни реализацией в целом, ни в этом конкретном месте.
  #PSA_ERROR_INVALID_ARGUMENT Указанные атрибуты ключа недопустимы для данной операции.
  #PSA_ERROR_NOT_PERMITTED #PSA_KEY_DERIVATION_INPUT_SECRET или
  #PSA_KEY_DERIVATION_INPUT_PASSWORD ввод через ключ не осуществлялся; или один из входных данных был ключом, политика которого не позволяла
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и выполнить все необходимые шаги ввода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L14803):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key_custom(input_attributes input_operation input_custom input_custom_data input_custom_data_length input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  См. описание psa_key_derivation_out_key() для работы этой function с производственными parameter по умолчанию.
  Mbed TLS в настоящее время не поддерживает какие-либо производственные parameter, отличные от заданных по умолчанию.

  0 при сбое.

  Примечание. Эта function является экспериментальной и может измениться в будущих младших версиях Mbed TLS.

  </details>

  **Реализация C:** [psa_crypto.c:6678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-6678)

  Источник: [crypto.h:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3803) · [Адаптер LMX: crypto.lm2:14767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14767) · [crypto.h:3870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3870) · [Адаптер LMX: crypto.lm2:14767](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14767)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4218d945646c7309).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14843)

  Получите ключ на основе текущей операции по созданию ключа с настраиваемыми производственными parameter.

  **Результат:** #PSA_SUCCESS Успех.
  Если ключ является постоянным, материал ключа и метаданные ключа сохраняются в постоянном storage.
  #PSA_ERROR_ALREADY_EXISTS Это попытка создать постоянный ключ, и постоянный ключ с данным идентификатором уже существует.
  #PSA_ERROR_INSUFFICIENT_DATA Недостаточно данных для создания нужного ключа.
  Обратите внимание, что в этом случае выходные данные не записываются в output buffer.
  Емкость операции установлена ​​на 0, поэтому последующие вызовы этой function не будут успешными, даже при меньшем output buffer.
  #PSA_ERROR_NOT_SUPPORTED type или размер ключа не поддерживаются ни реализацией в целом, ни в этом конкретном месте.
  #PSA_ERROR_INVALID_ARGUMENT Указанные атрибуты ключа недопустимы для данной операции.
  #PSA_ERROR_NOT_PERMITTED #PSA_KEY_DERIVATION_INPUT_SECRET или
  #PSA_KEY_DERIVATION_INPUT_PASSWORD ввод через ключ не осуществлялся; или один из входных данных был ключом, политика которого не позволяла
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и выполнить все необходимые шаги ввода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14843):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key_ext(input_attributes input_operation input_params input_params_data_length input_key)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0 при сбое.

  примечание:
  Это устаревший вариант psa_key_derivation_output_key_custom().
  Это эквивалентно, за исключением того, что связанные данные переменной длины передаются в `params->data` вместо отдельного parameter.
  Эта function будет удалена в будущей версии Mbed TLS.

  </details>

  **Реализация C:** [psa_crypto.c:6734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-6734)

  Источник: [crypto.h:3884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3884) · [Адаптер LMX: crypto.lm2:14808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14808) · [crypto.h:3952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3952) · [Адаптер LMX: crypto.lm2:14808](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14808)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b75b215a962195f7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L20927)

  Установите максимальную мощность операции получения ключа.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L20927):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_set_capacity(input_operation input_capacity)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Емкость операции получения ключа — это максимальное количество byte, которое операция получения ключа может вернуть с этого момента.

  мощность превышает текущую мощность операции.
  В этом случае object операции остается действительным, а его емкость остается неизменной.

  </details>

  **Реализация C:** [psa_crypto.c:5808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-5808)

  Источник: [crypto.h:3340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3340) · [Адаптер LMX: crypto.lm2:20913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20913) · [crypto.h:3364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3364) · [Адаптер LMX: crypto.lm2:20913](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20913)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_218d14f95f1fd715).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20754)

  Настройте операцию key derivation.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть неактивным), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20754):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_setup(input_operation input_alg)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Алгоритм получения ключа принимает некоторые входные данные и использует их для генерации stream byte детерминированным способом.
  Этот stream byte можно использовать для создания ключей и другого криптографического материала.

  Чтобы получить ключ:
  -# Начните с инициализированного object type #psa_key_derivation_operation_t.
  -# Вызовите psa_key_derivation_setup(), чтобы выбрать алгоритм.
  -# Предоставьте входные данные для получения ключа, вызвав psa_key_derivation_input_bytes() или psa_key_derivation_input_key() в зависимости от ситуации. Какие входные данные необходимы, в каком порядке и могут ли они быть ключами, и если да, то какого type, зависит от алгоритма.
  -# При необходимости установите максимальную мощность операции с помощью psa_key_derivation_set_capacity().

  Вы можете сделать это до, в середине или после предоставления входных данных. Для некоторых алгоритмов этот шаг является обязательным, поскольку результат зависит от максимальной мощности.
  -# Чтобы получить ключ, вызовите psa_key_derivation_output_key() или psa_key_derivation_output_key_custom(). Чтобы получить string byte для другой цели, вызовите psa_key_derivation_output_bytes().

  Последовательные вызовы этих function используют последовательные выходные byte, рассчитанные с помощью алгоритма получения ключа.
  -# Очистите object операции получения ключа с помощью psa_key_derivation_abort().

  Если эта function возвращает ошибку, object операции получения ключа не изменяется.

  Если ошибка возникает на любом этапе после вызова psa_key_derivation_setup(), операцию необходимо будет сбросить вызовом psa_key_derivation_abort().

  Реализации должны отклонить попытку получить ключ размера 0.

  alg не является алгоритмом получения ключей.
  alg не поддерживается или не является алгоритмом получения ключей.

  </details>

  **Реализация C:** [psa_crypto.c:6950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-6950)

  Источник: [crypto.h:3254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3254) · [Адаптер LMX: crypto.lm2:20738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20738) · [crypto.h:3313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3313) · [Адаптер LMX: crypto.lm2:20738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20738)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_91404c1c50875221).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L20733)

  Сравните выходные данные операции получения ключа с ожидаемым значением.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE Вывод был успешно прочитан, но он отличается от ожидаемого.
  #PSA_ERROR_NOT_PERMITTED Одним из входных данных был ключ, политика которого не позволяла
  #PSA_KEY_USAGE_VERIFY_DERIVATION.
  #PSA_ERROR_INSUFFICIENT_DATA Объем операции был меньше, чем
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и выполнить все необходимые шаги ввода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Пример из документации:**

  ```c
  psa_key_derivation_output_bytes(operation, tmp, output_length);
  if (memcmp(output, tmp, output_length) != 0)
      return PSA_ERROR_INVALID_SIGNATURE;
  ```

  **Форма вызова [`psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L20733):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_verify_bytes(input_operation input_expected input_expected_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вычисляет выходные byte алгоритма получения ключа и сравнивает эти byte с ожидаемым значением за постоянное время.
  Если вы рассматриваете выходные данные получения ключа как stream byte, эта function деструктивно считывает ожидаемое количество byte из stream перед их сравнением.
  Производительность операции уменьшается на количество прочитанных byte.

  Это функционально эквивалентно следующему коду:
  кроме (1) он работает, даже если политика ключа не позволяет выводить byte, а (2) сравнение будет выполняться за постоянное время.

  Если эта function возвращает статус ошибки, отличный от
  #PSA_ERROR_INSUFFICIENT_DATA или #PSA_ERROR_INVALID_SIGNATURE операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  output_length bytes. Обратите внимание, что в этом случае емкость операции установлена на 0, поэтому последующие вызовы этой function не будут успешными, даже при меньшем ожидаемом результате.

  </details>

  Источник: [crypto.h:3960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-3960) · [Адаптер LMX: crypto.lm2:20715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20715) · [crypto.h:4013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4013) · [Адаптер LMX: crypto.lm2:20715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20715)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5dc65b22fecd9d95).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L20886)

  Сравните выходные данные операции получения ключа с ожидаемым значением, хранящимся в ключевом object.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE Вывод был прочитан успешно, но отличается от ожидаемого вывода.
  #PSA_ERROR_INVALID_HANDLE Ключ, переданный, поскольку ожидаемое значение не существует.
  #PSA_ERROR_INVALID_ARGUMENT Ключ, переданный как ожидаемое значение, имеет недопустимый type.
  #PSA_ERROR_NOT_PERMITTED Ключ, переданный как ожидаемое значение, не допускает такого использования или этого алгоритма; или один из входных данных был ключом, политика которого не допускала #PSA_KEY_USAGE_VERIFY_DERIVATION.
  #PSA_ERROR_INSUFFICIENT_DATA Емкость операции меньше длины ожидаемого значения. В этом случае емкость операции установлена ​​на 0, поэтому последующие вызовы этой function не будут успешными, даже при меньшем ожидаемом результате.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и выполнить все необходимые шаги ввода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L20886):**

  ```lm2
  crypto\mbedtls\psa_key_derivation_verify_key(input_operation input_expected)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function вычисляет выходные byte алгоритма получения ключа и сравнивает эти byte с ожидаемым значением, предоставленным как ключ type
  #PSA_KEY_TYPE_PASSWORD_HASH.
  Если вы рассматриваете выходные данные получения ключа как stream byte, эта function деструктивно считывает количество byte, соответствующее длине ожидаемого значения, из stream, прежде чем сравнивать их.
  Производительность операции уменьшается на количество прочитанных byte.

  Это функционально эквивалентно экспорту ключа и вызову psa_key_derivation_verify_bytes() для результата, за исключением того, что это работает, даже если ключ не может быть экспортирован.

  Если эта function возвращает статус ошибки, отличный от
  #PSA_ERROR_INSUFFICIENT_DATA или #PSA_ERROR_INVALID_SIGNATURE операция переходит в состояние ошибки и должна быть прервана вызовом psa_key_derivation_abort().

  </details>

  Источник: [crypto.h:4018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4018) · [Адаптер LMX: crypto.lm2:20863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20863) · [crypto.h:4078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=ru#line-4078) · [Адаптер LMX: crypto.lm2:20863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-20863)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6116d8d902870251).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### HKDF: извлечение и расширение

Extract получает промежуточный ключ, expand строит выход требуемой длины с заданным info.

| Аргументы | Назначение и применение |
| --- | --- |
| `ikm`, `ikm_len`, `ikm_size`, `salt`, `salt_len`, `salt_size` | Extract получает исходный материал ключа и `salt`; размеры задаются в байтах. |
| `prk`, `prk_len`, `prk_size` | `prk` — выход extract и вход expand; его размер должен соответствовать выбранному хешу. |
| `info`, `info_len`, `info_size`, `ctx`, `ctx_len` | Context/`info` разделяет назначения производных ключей; это строка байтов с явной длиной. |
| `okm`, `okm_len`, `okm_size`, `out`, `out_len` | Выходной материал ключа и требуемая длина. Для Mbed TLS HKDF длина не превышает 255 × размер hash. |
| `md`, `state` | `md` выбирает hash в Mbed TLS; `state` хранит промежуточный extract в пошаговом API. |

- [`crypto\crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7515)

  **Форма вызова [`crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7515):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_max()
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-115)

  Источник: [crypto_kdf_hkdf_sha256.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_38d75f164add473a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7520)

  **Форма вызова [`crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7520):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_min()
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-109)

  Источник: [crypto_kdf_hkdf_sha256.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_b8397e7828a74e6b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L5835)

  **Форма вызова [`crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L5835):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_expand(input_out input_out_len input_ctx input_ctx_len input_prk)
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-55)

  Источник: [crypto_kdf_hkdf_sha256.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-41) · [Адаптер LMX: crypto.lm2:5821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_56e834be3ed0327a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6331)

  **Форма вызова [`crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6331):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract(input_prk input_salt input_salt_len input_ikm input_ikm_len)
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-35)

  Источник: [crypto_kdf_hkdf_sha256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:6317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6317)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5b94c12038119255).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3350)

  **Форма вызова [`crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3350):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_final(input_state input_prk)
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-25)

  Источник: [crypto_kdf_hkdf_sha256.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-66) · [Адаптер LMX: crypto.lm2:3342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7f65557ae95be84a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3337)

  **Форма вызова [`crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3337):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_init(input_state input_salt input_salt_len)
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-11)

  Источник: [crypto_kdf_hkdf_sha256.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:3328](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3328)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7b0a63c22483cabc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3324)

  **Форма вызова [`crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3324):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_update(input_state input_ikm input_ikm_len)
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-18)

  Источник: [crypto_kdf_hkdf_sha256.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:3315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_eafab61bc37c5fac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7525)

  **Форма вызова [`crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7525):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
  ```

  <a id="worked-capi_9a9c67a15c857a86"></a>
  **Пример на LMX · `crypto_kdf_hkdf_sha256_keybytes`**

  Сколько знаков займёт шестнадцатеричная запись блока из `crypto_kdf_hkdf_sha256_keybytes()` байтов?

  ```lm2
  size_t:
      bytes := crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
      hexDigits := bytes * 2
  ```

  Один байт даёт два знака. Например, для 32 байтов понадобится 64 позиции.

  **Реализация C:** [kdf_hkdf_sha256.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-103)

  Источник: [crypto_kdf_hkdf_sha256.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a9c67a15c857a86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8904)

  **Форма вызова [`crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8904):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_keygen(input_prk)
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-49)

  Источник: [crypto_kdf_hkdf_sha256.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:8899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8899)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_431bfc436726991f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7530)

  **Форма вызова [`crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7530):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_statebytes()
  ```

  **Реализация C:** [kdf_hkdf_sha256.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha256.c&lang=ru#line-120)

  Источник: [crypto_kdf_hkdf_sha256.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha256.h&lang=ru#line-53) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f1ff2d5696381dc2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7535)

  **Форма вызова [`crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7535):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_max()
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-115)

  Источник: [crypto_kdf_hkdf_sha512.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-29) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_060e4e9b4ef52ee0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7540)

  **Форма вызова [`crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7540):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_min()
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-109)

  Источник: [crypto_kdf_hkdf_sha512.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-25) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5f1675d3b5b6b682).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L5854)

  **Форма вызова [`crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L5854):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_expand(input_out input_out_len input_ctx input_ctx_len input_prk)
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-55)

  Источник: [crypto_kdf_hkdf_sha512.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-42) · [Адаптер LMX: crypto.lm2:5840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-5840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_81291d6bfcce8a79).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6350)

  **Форма вызова [`crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L6350):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract(input_prk input_salt input_salt_len input_ikm input_ikm_len)
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-35)

  Источник: [crypto_kdf_hkdf_sha512.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:6336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f291b5b86eade9f6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3390)

  **Форма вызова [`crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L3390):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_final(input_state input_prk)
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-25)

  Источник: [crypto_kdf_hkdf_sha512.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-67) · [Адаптер LMX: crypto.lm2:3382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3382)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_9a1a650d1b46a55c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3377)

  **Форма вызова [`crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L3377):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_init(input_state input_salt input_salt_len)
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-11)

  Источник: [crypto_kdf_hkdf_sha512.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-57) · [Адаптер LMX: crypto.lm2:3368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_47fa46365d384b3f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3364)

  **Форма вызова [`crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L3364):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_update(input_state input_ikm input_ikm_len)
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-18)

  Источник: [crypto_kdf_hkdf_sha512.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-62) · [Адаптер LMX: crypto.lm2:3355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-3355)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_1c17e54670902303).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7545)

  **Форма вызова [`crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7545):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_keybytes()
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-103)

  Источник: [crypto_kdf_hkdf_sha512.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-21) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_e177a372776592ca).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8914)

  **Форма вызова [`crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L8914):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_keygen(input_prk)
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-49)

  Источник: [crypto_kdf_hkdf_sha512.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-38) · [Адаптер LMX: crypto.lm2:8909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-8909)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d44998fee53d5486).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7550)

  **Форма вызова [`crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7550):**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_statebytes()
  ```

  **Реализация C:** [kdf_hkdf_sha512.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kdf%2Fhkdf%2Fkdf_hkdf_sha512.c&lang=ru#line-120)

  Источник: [crypto_kdf_hkdf_sha512.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kdf_hkdf_sha512.h&lang=ru#line-54) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_06e37249b61f094d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L26731)

  **Форма вызова [`crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L26731):**

  ```lm2
  crypto\monocypher\crypto_sha512_hkdf(input_okm input_okm_size input_ikm input_ikm_size input_salt input_salt_size input_info input_info_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-399)

  Источник: [monocypher-ed25519.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:26713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26713)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_878bb623edff5862).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Исходник C: monocypher-ed25519.h:109 (monocypher: crypto_sha512_hkdf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-109) · [Адаптер LMX: crypto.lm2:26713](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26713)

- [`crypto\crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L26769)

  **Форма вызова [`crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L26769):**

  ```lm2
  crypto\monocypher\crypto_sha512_hkdf_expand(input_okm input_okm_size input_prk input_prk_size input_info input_info_size)
  ```

  **Реализация C:** [monocypher-ed25519.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.c&lang=ru#line-366)

  Источник: [monocypher-ed25519.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-106) · [Адаптер LMX: crypto.lm2:26755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26755)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.ru.md#method-capi_69de428f899daf0e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: Криптография](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%8F) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Исходник C: monocypher-ed25519.h:106 (monocypher: crypto_sha512_hkdf_expand)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmonocypher%2Fsrc%2Foptional%2Fmonocypher-ed25519.h&lang=ru#line-106) · [Адаптер LMX: crypto.lm2:26755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-26755)

- [`crypto\mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L14044)

  Это function извлечения и расширения ключа на основе HMAC (HKDF).

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA, если parameter недействительны.
  Ошибка MBEDTLS_ERR_MD_* для ошибок, возвращаемых базовым слоем MD.

  **Форма вызова [`mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L14044):**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf(input_md input_salt input_salt_len input_ikm input_ikm_len input_info input_info_len input_okm input_okm_len)
  ```

  **Реализация C:** [hkdf.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhkdf.c&lang=ru#line-16)

  Источник: [hkdf.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhkdf.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:14016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14016) · [hkdf.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhkdf.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:14016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14016)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_9a4c3be5bc28245e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L14119)

  Расширьте предоставленный `prk` на несколько дополнительных псевдослучайных ключей, что является результатом HKDF.

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA, если parameter недействительны.
  Ошибка MBEDTLS_ERR_MD_* для ошибок, возвращаемых базовым слоем MD.

  **Форма вызова [`mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L14119):**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf_expand(input_md input_prk input_prk_len input_info input_info_len input_okm input_okm_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этого mbedtls_hkdf.

  предупреждение: Эту function следует использовать только в том случае, если ее безопасность изучена и установлена в данном конкретном context (например, расписание ключей TLS 1.3
  ). Для стандартных гарантий безопасности HKDF используйте

  </details>

  **Реализация C:** [hkdf.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhkdf.c&lang=ru#line-63)

  Источник: [hkdf.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhkdf.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:14095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14095) · [hkdf.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhkdf.h&lang=ru#line-116) · [Адаптер LMX: crypto.lm2:14095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_77ca5e4580fcf940).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L14090)

  Возьмите входной ключевой материал `ikm` и извлеките из него псевдослучайный ключ фиксированной длины `prk.`.

  **Результат:** 0 об успехе.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA, если parameter недействительны.
  Ошибка MBEDTLS_ERR_MD_* для ошибок, возвращаемых базовым слоем MD.

  **Форма вызова [`mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L14090):**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf_extract(input_md input_salt input_salt_len input_ikm input_ikm_len input_prk)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вместо этого mbedtls_hkdf.

  предупреждение: Эту function следует использовать только в том случае, если ее безопасность изучена и установлена в данном конкретном context (например, расписание ключей TLS 1.3
  ). Для стандартных гарантий безопасности HKDF используйте

  </details>

  **Реализация C:** [hkdf.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fhkdf.c&lang=ru#line-36)

  Источник: [hkdf.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhkdf.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:14070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14070) · [hkdf.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fhkdf.h&lang=ru#line-85) · [Адаптер LMX: crypto.lm2:14070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_99026d1403eeb74c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: HKDF (англ.)](https://en.wikipedia.org/wiki/HKDF) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Википедия: Функция формирования ключа](https://ru.wikipedia.org/wiki/%D0%A4%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F_%D1%84%D0%BE%D1%80%D0%BC%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D1%8F_%D0%BA%D0%BB%D1%8E%D1%87%D0%B0) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### scrypt

Параметры памяти и числа вычислений определяют стоимость получения ключа из пароля.

| Аргументы | Назначение и применение |
| --- | --- |
| `passwd`, `passwdlen`, `salt`, `saltlen` | Пароль и `salt` передаются байтами; явные длины задаются отдельно. |
| `N`, `r`, `p`, `opslimit`, `memlimit` | В scrypt `N` задаёт вычислительную стоимость, `r` — размер блока, `p` — степень параллелизма. В высокоуровневом API `opslimit` ограничивает вычислительную работу, `memlimit` — память в байтах. |
| `out`, `outlen`, `buf`, `buflen`, `str` | `out`/`buf` принимает производные байты; `str` хранит кодированный хеш пароля для verify/needs_rehash. |

- [`crypto\crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L6158)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L6158):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256(input_out input_outlen input_passwd input_passwdlen input_salt input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-158)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-80) · [Адаптер LMX: crypto.lm2:6141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6141)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_09add31a8de09e8d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7920)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7920):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_max()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-74)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-24) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7139a1267eef2e0c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7925)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7925):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_min()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-68)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-19) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f350bb8da6bfa8c4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L2900)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L2900):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_ll(input_passwd input_passwdlen input_salt input_saltlen input_N input_r input_p input_buf input_buflen)
  ```

  **Реализация C:** [crypto_scrypt-common.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fcrypto_scrypt-common.c&lang=ru#line-244)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-104) · [Адаптер LMX: crypto.lm2:2880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2880)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63fb6d1ef35a9559).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7930)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7930):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-140)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-69) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_ac61a7386161c6df).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7935)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7935):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_max()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-128)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-61) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c99ca2a6d79b330d).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7940)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7940):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_min()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-122)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-56) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_a4343603bd190822).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7945)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7945):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-152)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-77) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_860812f33189d01b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7950)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7950):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-134)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-65) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_c4c554f10bc4b504).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7955)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7955):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_max()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-116)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-52) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_63275bc51d8461e6).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7960)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7960):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_min()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-110)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-48) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_7aaf81cc09a39f20).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7965)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7965):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-146)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-73) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_84fa5403bda99924).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7970)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7970):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_max()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-86)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-32) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_4faf2549121cccfa).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7975)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7975):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_min()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-80)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-28) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d3c090d0eafce45a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7980):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_saltbytes()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-92)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-36) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_f8cdd2e63dbd01d8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L2643)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L2643):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str(input_out input_passwd input_passwdlen input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-191)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:2630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2630)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_59713471c680310c).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2740)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2740):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash(input_str input_opslimit input_memlimit)
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-275)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-111) · [Адаптер LMX: crypto.lm2:2717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2717)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_cf0c4b208d0812ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2705)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2705):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_verify(input_str input_passwd input_passwdlen)
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-245)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-98) · [Адаптер LMX: crypto.lm2:2683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-2683)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_5563b58084b3cc2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7985)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7985):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strbytes()
  ```

  <a id="worked-capi_d24a59b115457b86"></a>
  **Пример на LMX · `crypto_pwhash_scryptsalsa208sha256_strbytes`**

  Сравним результат `crypto_pwhash_scryptsalsa208sha256_strbytes` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strbytes()
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-98)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-40) · [Адаптер LMX: crypto.lm2:6789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6789)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_d24a59b115457b86).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6718)

  **Форма вызова [`crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6718):**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strprefix()
  ```

  **Реализация C:** [pwhash_scryptsalsa208sha256.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_pwhash%2Fscryptsalsa208sha256%2Fpwhash_scryptsalsa208sha256.c&lang=ru#line-104)

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_pwhash_scryptsalsa208sha256.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:6658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-6658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.ru.md#method-capi_877eed32ca1de9ef).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: SHA-2](https://ru.wikipedia.org/wiki/SHA-2) · [Википедия: NaCl (библиотека)](https://ru.wikipedia.org/wiki/NaCl_%28%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%29) · [Репозиторий: libsodium](https://github.com/jedisct1/libsodium)

### Обмен ключами на основе пароля

Состояние PAKE связывает пароль, роли сторон и очередность входных и выходных сообщений.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `inputs`, `cipher_suite`, `role` | J-PAKE/PSA context хранит ход обмена; cipher suite и `role` задают параметры и сторону участника. |
| `secret`, `password_len`, `user_id`, `user_id_len`, `user_id_size`, `peer_id`, `peer_id_len`, `peer_id_size` | Пароль и идентификаторы сторон задаются буферами с длинами в байтах. |
| `buf`, `len`, `olen`, `buffer`, `buffer_size`, `buffer_length`, `step` | Read/`input` читает очередной шаг обмена; write/`output` записывает его в буфер и сообщает длину. `step` выбирает вид передаваемой части PSA PAKE. |
| `hash`, `curve`, `point_format`, `algorithm`, `primitive`, `f_rng`, `p_rng` | `hash`/`curve` и формат точки согласуются у обеих сторон; RNG передаётся вместе со своим состоянием. |
| `password`, `peer_id_length`, `peer_len`, `user_len`, `input_length`, `output_size`, `output_length` | `password` в `set_password_key` — ID ключа с паролем. `peer_len`/`user_len` и `peer_id_length` получают длины идентификаторов. `input_length` — число входных байтов шага, `output_size` — ёмкость его выходного буфера, `output_length` — записанное число байтов. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L23052)

  Проверьте, готов ли context ECJPAKE к использованию.

  **Результат:** `0`, если context готов к использованию.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA в противном случае.

  **Форма вызова [`mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L23052):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_check(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Проверьте, готов ли context к использованию

  </details>

  **Реализация C:** [ecjpake.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-142)

  Источник: [ecjpake.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-139) · [ecjpake.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-133) · [Адаптер LMX: crypto.lm2:23045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23045)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cce65f7b5042fa27).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L17151)

  Получите общий секрет (TLS: Pre-Master Secret).

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L17151):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_derive_secret(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecjpake.c:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-759)

  Источник: [ecjpake.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-226) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130) · [ecjpake.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-244) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ad51ba928285282e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L23827)

  Это очищает context ECJPAKE и освобождает любую встроенную structure данных.

  **Форма вызова [`mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L23827):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_free(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  NULL, он должен указывать на инициализированный context ECJPAKE.

  Свободный context

  </details>

  **Реализация C:** [ecjpake.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-70)

  Источник: [ecjpake.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-67) · [ecjpake.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-272) · [Адаптер LMX: crypto.lm2:23821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1315a0a4fe99f3b5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L23833)

  Инициализируйте context ECJPAKE.

  **Форма вызова [`mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L23833):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_init(input_ctx)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Инициализировать context

  </details>

  **Реализация C:** [ecjpake.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-50)

  Источник: [ecjpake.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-47) · [ecjpake.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-82) · [Адаптер LMX: crypto.lm2:23821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_40be432d910d6286).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L17074)

  Прочитайте и обработайте первое сообщение (TLS: содержимое расширения Client/ServerHello, исключая type расширения и длину в byte).

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L17074):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_read_round_one(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочтите и обработайте сообщение первого раунда.

  </details>

  **Реализация C:** [ecjpake.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-516)

  Источник: [ecjpake.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-513) · [ecjpake.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-168) · [Адаптер LMX: crypto.lm2:17061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_60f7bcf8a97a18cc).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L17085)

  Прочитайте и обработайте сообщение второго раунда (TLS: содержимое Client/ServerKeyExchange).

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L17085):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_read_round_two(input_ctx input_buf input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прочитайте и обработайте сообщение второго раунда (C: 7.4.2.5, S: 7.4.2.6)).

  </details>

  **Реализация C:** [ecjpake.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-566)

  Источник: [ecjpake.c:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-563) · [ecjpake.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-209) · [Адаптер LMX: crypto.lm2:17061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_1d5c1fe616842e7a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10333)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10333):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_self_test(input_verbose)
  ```

  **Реализация C — варианты исходников:** [ecjpake.c:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-831) · [ecjpake.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-1053)

  Источник: [ecjpake.c:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-1050) · [ecjpake.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-284) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2402bc260724de9b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L17100)

  Установите format точек для будущих операций чтения и записи.

  **Результат:** `0` в случае успеха.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA, если `point_format` недействителен.

  **Форма вызова [`mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L17100):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_set_point_format(input_ctx input_point_format)
  ```

  **Реализация C:** [ecjpake.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-126)

  Источник: [ecjpake.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-118) · [Адаптер LMX: crypto.lm2:17090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17090) · [ecjpake.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-130) · [Адаптер LMX: crypto.lm2:17090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17090)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_8d94633d6a1e7ae8).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L17125)

  Настройте context ECJPAKE для использования.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L17125):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_setup(input_ctx input_role input_hash input_curve input_secret input_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  context настройки

  Примечание. В настоящее время стандартом разрешены только значения хеша/кривой — #MBEDTLS_MD_SHA256/#MBEDTLS_ECP_DP_SECP256R1.

  </details>

  **Реализация C:** [ecjpake.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-93)

  Источник: [ecjpake.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-90) · [ecjpake.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-90) · [Адаптер LMX: crypto.lm2:17105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_321a9859a2ea9f37).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L17167)

  Сгенерируйте и запишите первое сообщение (TLS: содержимое расширения Client/ServerHello, исключая type расширения и длину в byte).

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L17167):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_round_one(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecjpake.c:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-529)

  Источник: [ecjpake.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-144) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130) · [ecjpake.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-163) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_56be17fd6a70e102).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L17183)

  Сгенерируйте и напишите сообщение второго раунда (TLS: содержимое Client/ServerKeyExchange).

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L17183):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_round_two(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecjpake.c:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-652)

  Источник: [ecjpake.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-186) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130) · [ecjpake.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-204) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_3e2122ea8d9dcd5b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L17199)

  Запишите материал общего ключа, который будет передан в function key derivation, как описано в RFC8236.

  **Результат:** `0` в случае успеха.
  При ошибке возвращает отрицательный код.

  **Форма вызова [`mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L17199):**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_shared_key(input_ctx input_buf input_len input_olen input_f_rng input_p_rng)
  ```

  **Реализация C:** [ecjpake.c:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fecjpake.c&lang=ru#line-793)

  Источник: [ecjpake.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-249) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130) · [ecjpake.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fecjpake.h&lang=ru#line-267) · [Адаптер LMX: crypto.lm2:17130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-17130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cdbea3bce1c7cafb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L14527)

  Получите набор шифров из заданных входных данных.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE
  Cipher_suite  еще не установлен.

  **Форма вызова [`psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L14527):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_cipher_suite(input_inputs input_cipher_suite)
  ```

  **Реализация C:** [psa_crypto.c:8747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8747)

  Источник: [crypto_extra.h:1597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1597) · [Адаптер LMX: crypto.lm2:14518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14518) · [crypto_extra.h:1607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1607) · [Адаптер LMX: crypto.lm2:14518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_250e4a16cb3a61cd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L14585)

  Получите пароль из заданных входов.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Пароль еще не установлен.

  **Форма вызова [`psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L14585):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_password(input_inputs input_buffer input_buffer_size input_buffer_length)
  ```

  **Реализация C:** [psa_crypto.c:8667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8667)

  Источник: [crypto_extra.h:1517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1517) · [Адаптер LMX: crypto.lm2:14572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14572) · [crypto_extra.h:1529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1529) · [Адаптер LMX: crypto.lm2:14572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14572)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_6c5bccd53e95bf1e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L14541)

  Получите длину пароля в byte из заданных входных данных.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Пароль еще не установлен.

  **Форма вызова [`psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L14541):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_password_len(input_inputs input_password_len)
  ```

  **Реализация C:** [psa_crypto.c:8654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8654)

  Источник: [crypto_extra.h:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1503) · [Адаптер LMX: crypto.lm2:14532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14532) · [crypto_extra.h:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1513) · [Адаптер LMX: crypto.lm2:14532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14532)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b02202dc32d0e513).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L14603)

  Получите идентификатор узла из заданных входных данных.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Идентификатор узла еще не установлен.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер `peer_id` слишком мал.

  **Форма вызова [`psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L14603):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_peer(input_inputs input_peer_id input_peer_id_size input_peer_id_length)
  ```

  **Реализация C:** [psa_crypto.c:8729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8729)

  Источник: [crypto_extra.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1579) · [Адаптер LMX: crypto.lm2:14589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14589) · [crypto_extra.h:1593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1593) · [Адаптер LMX: crypto.lm2:14589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_2ce6bf81a75b545a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L14554)

  Получите длину идентификатора узла в byte из заданных входных данных.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Идентификатор узла еще не установлен.

  **Форма вызова [`psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L14554):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_peer_len(input_inputs input_peer_len)
  ```

  <a id="worked-capi_5a1d0cfd383b2367"></a>
  **Пример на LMX · `psa_crypto_driver_pake_get_peer_len`**

  Вызовем `psa_crypto_driver_pake_get_peer_len` один раз и сравним код с ожидаемым для этого случая.

  ```lm2
  crypto\mbedtls\psa_status_t: observed := crypto\mbedtls\psa_crypto_driver_pake_get_peer_len(inputs peer_len)
  int: matched := observed = expectedStatus
  ```

  Пусть `expectedStatus` содержит ожидаемый код того же типа. Тогда 1 означает совпадение, в том числе при проверке ожидаемой ошибки.

  **Реализация C:** [psa_crypto.c:8716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8716)

  Источник: [crypto_extra.h:1547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1547) · [Адаптер LMX: crypto.lm2:14545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14545) · [crypto_extra.h:1557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1557) · [Адаптер LMX: crypto.lm2:14545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5a1d0cfd383b2367).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L14621)

  Получите идентификатор пользователя из заданных входных данных.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Идентификатор пользователя еще не установлен.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер `user_id` слишком мал.

  **Форма вызова [`psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L14621):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_user(input_inputs input_user_id input_user_id_size input_user_id_len)
  ```

  **Реализация C:** [psa_crypto.c:8698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8698)

  Источник: [crypto_extra.h:1561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1561) · [Адаптер LMX: crypto.lm2:14607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14607) · [crypto_extra.h:1575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1575) · [Адаптер LMX: crypto.lm2:14607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b8a6c1e5f38f601b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L14567)

  Получите длину идентификатора пользователя в byte из заданных входных данных.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BAD_STATE Идентификатор пользователя еще не установлен.

  **Форма вызова [`psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L14567):**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_user_len(input_inputs input_user_len)
  ```

  **Реализация C:** [psa_crypto.c:8685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8685)

  Источник: [crypto_extra.h:1533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1533) · [Адаптер LMX: crypto.lm2:14558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14558) · [crypto_extra.h:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1543) · [Адаптер LMX: crypto.lm2:14558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-14558)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_913a88eb8a229daf).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24458)

  Прервите операцию PAKE.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Библиотека ранее не инициализировалась функцией psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L24458):**

  ```lm2
  crypto\mbedtls\psa_pake_abort(input_operation)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Прерывание операции освобождает все связанные ресурсы, за исключением самой structure операции \c. После прерывания object операции можно повторно использовать для другой операции, снова вызвав psa_pake_setup().

  Эту function можно вызвать в любое время после инициализации object операции, как описано в #psa_pake_operation_t.

  В частности, вызов psa_pake_abort() после завершения операции вызовом psa_pake_abort() или psa_pake_get_implicit_key() безопасен и не имеет никакого эффекта.

  </details>

  **Реализация C:** [psa_crypto.c:9327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-9327)

  Источник: [crypto_extra.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2040) · [Адаптер LMX: crypto.lm2:24449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24449) · [crypto_extra.h:2064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2064) · [Адаптер LMX: crypto.lm2:24449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-24449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5e4129c2824ff0fd).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L22261)

  Возвращает начальное значение для object набора шифров PAKE.

  **Форма вызова [`psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L22261):**

  ```lm2
  crypto\mbedtls\psa_pake_cipher_suite_init()
  ```

  **Реализация в заголовке:** [crypto_extra.h:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2129) · [Адаптер LMX: crypto.lm2:22255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22255)

  Источник: [crypto_extra.h:1360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1360) · [Адаптер LMX: crypto.lm2:22255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22255) · [crypto_extra.h:1362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1362) · [Адаптер LMX: crypto.lm2:22255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_970423fe5d685bb7).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L23422)

  Получите алгоритм PAKE из набора шифров PAKE.

  **Результат:** Алгоритм PAKE хранится в structure набора шифров.

  **Форма вызова [`psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L23422):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_algorithm(input_cipher_suite)
  ```

  **Реализация в заголовке:** [crypto_extra.h:2068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2068) · [Адаптер LMX: crypto.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23415)

  Источник: [crypto_extra.h:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1364) · [Адаптер LMX: crypto.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23415) · [crypto_extra.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1370) · [Адаптер LMX: crypto.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_e5e8537444b41d8a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L23463)

  Получите примитивный битовый размер PAKE из набора шифров PAKE.

  **Результат:** Примитивный битовый размер PAKE хранится в structure набора шифров.

  **Форма вызова [`psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L23463):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_bits(input_cipher_suite)
  ```

  **Реализация в заголовке:** [crypto_extra.h:2107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2107) · [Адаптер LMX: crypto.lm2:23456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23456)

  Источник: [crypto_extra.h:1424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1424) · [Адаптер LMX: crypto.lm2:23456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23456) · [crypto_extra.h:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1430) · [Адаптер LMX: crypto.lm2:23456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_46dffea4aaef01ae).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L23441)

  Получите семейство PAKE из набора шифров PAKE.

  **Результат:** Семейство PAKE хранится в structure набора шифров.

  **Форма вызова [`psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L23441):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_family(input_cipher_suite)
  ```

  **Реализация в заголовке:** [crypto_extra.h:2101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2101) · [Адаптер LMX: crypto.lm2:23434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23434)

  Источник: [crypto_extra.h:1415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1415) · [Адаптер LMX: crypto.lm2:23434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23434) · [crypto_extra.h:1421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1421) · [Адаптер LMX: crypto.lm2:23434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23434)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5364548c3e6cf9b2).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L23430)

  Получите алгоритм хеширования из набора шифров PAKE.

  **Результат:** Алгоритм хеширования хранится в structure набора шифров. return value — 0, если PAKE не параметризован алгоритмом хеширования или если алгоритм хеширования не установлен.

  **Форма вызова [`psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L23430):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_hash(input_cipher_suite)
  ```

  **Реализация в заголовке:** [crypto_extra.h:2113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2113) · [Адаптер LMX: crypto.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23415)

  Источник: [crypto_extra.h:1433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1433) · [Адаптер LMX: crypto.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23415) · [crypto_extra.h:1441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1441) · [Адаптер LMX: crypto.lm2:23415](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23415)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_a81fdd8ed59c55ff).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L23452)

  Получите примитив из набора шифров PAKE.

  **Результат:** Примитив, хранящийся в structure набора шифров.

  **Форма вызова [`psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L23452):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_primitive(input_cipher_suite)
  ```

  **Реализация в заголовке:** [crypto_extra.h:2085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2085) · [Адаптер LMX: crypto.lm2:23445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23445)

  Источник: [crypto_extra.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1390) · [Адаптер LMX: crypto.lm2:23445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23445) · [crypto_extra.h:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1396) · [Адаптер LMX: crypto.lm2:23445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-23445)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_79f6013f45111d2a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21050)

  Объявите алгоритм PAKE для набора шифров.

  **Форма вызова [`psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21050):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_algorithm(input_cipher_suite input_algorithm)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перезаписывает любой алгоритм PAKE, ранее установленный в `cipher_suite.`

  cipher_suite , становится неопределенным.

  Примечание. Для #PSA_ALG_JPAKE единственным поддерживаемым алгоритмом хеширования является SHA-256..

  </details>

  **Реализация в заголовке:** [crypto_extra.h:2074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2074) · [Адаптер LMX: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21042)

  Источник: [crypto_extra.h:1373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1373) · [Адаптер LMX: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21042) · [crypto_extra.h:1387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1387) · [Адаптер LMX: crypto.lm2:21042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21042)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e1f00fb039c7264).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L21062)

  Объявите алгоритм хеширования для набора шифров PAKE.

  **Форма вызова [`psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L21062):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_hash(input_cipher_suite input_hash)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перезаписывает любой алгоритм хеширования, ранее установленный в `cipher_suite.`.

  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  cipher_suite становится неопределенным.

  </details>

  **Реализация в заголовке:** [crypto_extra.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2119) · [Адаптер LMX: crypto.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21054)

  Источник: [crypto_extra.h:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1444) · [Адаптер LMX: crypto.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21054) · [crypto_extra.h:1460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1460) · [Адаптер LMX: crypto.lm2:21054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_53064cbcb9371cc3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Криптографическая хеш-функция](https://ru.wikipedia.org/wiki/%D0%9A%D1%80%D0%B8%D0%BF%D1%82%D0%BE%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D1%87%D0%B5%D1%81%D0%BA%D0%B0%D1%8F_%D1%85%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L21075)

  Объявите примитив для набора шифров PAKE.

  **Форма вызова [`psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L21075):**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_primitive(input_cipher_suite input_primitive)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function перезаписывает любой примитив, ранее установленный в `cipher_suite.`.

  Примечание. Для #PSA_ALG_JPAKE единственным поддерживаемым примитивом является ECC на кривой secp256r1, т. е. `PSA_PAKE_PRIMITIVE(PSA_PAKE_PRIMITIVE_TYPE_ECC,
  PSA_ECC_FAMILY_SECP_R1, 256)`.

  </details>

  **Реализация в заголовке:** [crypto_extra.h:2092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2092) · [Адаптер LMX: crypto.lm2:21067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21067)

  Источник: [crypto_extra.h:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1399) · [Адаптер LMX: crypto.lm2:21067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21067) · [crypto_extra.h:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1412) · [Адаптер LMX: crypto.lm2:21067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21067)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_d0a2fe01464bafbb).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L21272)

  Получите неявно подтвержденный общий секрет от PAKE.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_KEY_DERIVATION_INPUT_SECRET несовместим с алгоритмом операции получения ключа `output`.
  #PSA_ERROR_NOT_SUPPORTED Ввод от PAKE не поддерживается алгоритмом операции получения ключа `output`.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Состояние операции PAKE недопустимо (оно должно быть активным, но помимо этого допустимость зависит от алгоритма), или библиотека не была ранее инициализирована с помощью psa_crypto_init(), или состояние `output` недопустимо для шага #PSA_KEY_DERIVATION_INPUT_SECRET. Это может произойти, если шаг не по порядку или приложение уже выполнило этот шаг и его нельзя повторить.
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L21272):**

  ```lm2
  crypto\mbedtls\psa_pake_get_implicit_key(input_operation input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  На этом этапе существует криптографическая гарантия, что только аутентифицированная сторона, использовавшая тот же пароль, сможет вычислить ключ. Но нет никакой гарантии, что партнер является той стороной, за которую он себя выдает, и смог это сделать.

  То есть аутентификация является только неявной. Поскольку партнер еще не аутентифицирован, не следует предпринимать никаких действий, предполагающих, что партнер является тем, за кого себя выдает. Например, не обращайтесь к файлам с ограниченным доступом от имени узла до тех пор, пока не будет выполнена явная аутентификация.

  Эту function можно вызвать после завершения фазы key exchange операции. Он импортирует общий секретный вывод PAKE в предоставленную операцию деривации. Шаг ввода
  #PSA_KEY_DERIVATION_INPUT_SECRET используется при размещении материала общего ключа в операции создания ключа.

  Точная последовательность вызовов для key exchange с аутентификацией по паролю зависит от используемого алгоритма.  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  Когда эта function завершается успешно, `operation` становится неактивным.
  Если эта function возвращает статус ошибки, операции `operation` и `key_derivation` переходят в состояние ошибки и должны быть прерваны вызовом psa_pake_abort() и psa_key_derivation_abort() соответственно.

  </details>

  **Реализация C:** [psa_crypto.c:9278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-9278)

  Источник: [crypto_extra.h:1979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1979) · [Адаптер LMX: crypto.lm2:21253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21253) · [crypto_extra.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2037) · [Адаптер LMX: crypto.lm2:21253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_159d563db859670a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L21196)

  Предоставьте входные данные для этапа key exchange с аутентификацией по паролю.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_SIGNATURE Проверка не удалась для шага ввода #PSA_PAKE_STEP_ZK_PROOF.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и полностью настроенным, и этот вызов должен соответствовать требованиям алгоритма для порядка шагов ввода и вывода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L21196):**

  ```lm2
  crypto\mbedtls\psa_pake_input(input_operation input_step input_input input_input_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В зависимости от выполняемого алгоритма вам может потребоваться вызвать эту function несколько раз или вообще не вызывать ее.

  Точная последовательность вызовов для key exchange с аутентификацией по паролю зависит от используемого алгоритма.  Дополнительную информацию можно найти в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и ее необходимо прервать, вызвав psa_pake_abort().

  PSA_PAKE_STEP_XXX constants для получения дополнительной информации.
  input_length несовместим с алгоритмом `operation`, или `input` недействителен для алгоритма `operation`, набор шифров или шаг p `step.` не поддерживается алгоритмом `operation`, или ввод не поддерживается для Алгоритм `operation`, набор шифров или `step.`

  </details>

  **Реализация C:** [psa_crypto.c:9201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-9201)

  Источник: [crypto_extra.h:1925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1925) · [Адаптер LMX: crypto.lm2:21175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21175) · [crypto_extra.h:1974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1974) · [Адаптер LMX: crypto.lm2:21175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_55489862d4d2ab4b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22270)

  Возвращает начальное значение для object операции PAKE.

  **Форма вызова [`psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L22270):**

  ```lm2
  crypto\mbedtls\psa_pake_operation_init()
  ```

  **Реализация в заголовке:** [crypto_extra.h:2135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-2135) · [Адаптер LMX: crypto.lm2:22264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22264)

  Источник: [crypto_extra.h:1499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1499) · [Адаптер LMX: crypto.lm2:22264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22264) · [crypto_extra.h:1501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1501) · [Адаптер LMX: crypto.lm2:22264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-22264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4e09e97178e52f6a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L21225)

  Получите выходные данные для шага key exchange с аутентификацией паролем.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_BUFFER_TOO_SMALL Размер buffer `output` слишком мал.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть активным и полностью настроенным, и этот вызов должен соответствовать требованиям алгоритма для порядка шагов ввода и вывода), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L21225):**

  ```lm2
  crypto\mbedtls\psa_pake_output(input_operation input_step input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В зависимости от выполняемого алгоритма вам может потребоваться вызвать эту function несколько раз или вообще не вызывать ее.

  Точная последовательность вызовов для key exchange с аутентификацией по паролю зависит от используемого алгоритма.  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  Если эта function возвращает статус ошибки, операция переходит в состояние ошибки и ее необходимо прервать, вызвав psa_pake_abort().

  PSA_PAKE_STEP_XXX constants для получения дополнительной информации.
  примитив — это алгоритм PAKE и примитив в наборе шифров операции, а `step` — выходной шаг.

  шаг несовместим с алгоритмом операции.
  шаг не поддерживается алгоритмом операции.

  </details>

  **Реализация C:** [psa_crypto.c:9124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-9124)

  Источник: [crypto_extra.h:1864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1864) · [Адаптер LMX: crypto.lm2:21201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21201) · [crypto_extra.h:1919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1919) · [Адаптер LMX: crypto.lm2:21201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21201)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_02507c020488d140).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L21148)

  Установите пароль для key exchange с аутентификацией по паролю из ключа ID.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_NOT_PERMITTED Ключ не имеет flag #PSA_KEY_USAGE_DERIVE или не поддерживает алгоритм `operation`.
  #PSA_ERROR_INVALID_ARGUMENT type ключа для `password` не #PSA_KEY_TYPE_PASSWORD или
  #PSA_KEY_TYPE_PASSWORD_HASH или `password` несовместимы с набором шифров `operation`.
  #PSA_ERROR_NOT_SUPPORTED type или размер ключа `password` не поддерживается
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции (оно должно быть установлено), или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L21148):**

  ```lm2
  crypto\mbedtls\psa_pake_set_password_key(input_operation input_password)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function, когда пароль или значение, полученное из пароля, уже присутствует в хранилище ключей.

  пароль не является допустимым идентификатором ключа.
  набор шифров операции.

  </details>

  **Реализация C:** [psa_crypto.c:8810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8810)

  Источник: [crypto_extra.h:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1684) · [Адаптер LMX: crypto.lm2:21126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21126) · [crypto_extra.h:1729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1729) · [Адаптер LMX: crypto.lm2:21126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_4b3f07897239a1ac).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L21099)

  Установите узел ID для key exchange с аутентификацией по паролю.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED Алгоритм не связывает второй идентификатор с сеансом.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Вызов psa_pake_set_peer() недопустим для алгоритма `operation`, состояние операции недопустимо или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L21099):**

  ```lm2
  crypto\mbedtls\psa_pake_set_peer(input_operation input_peer_id input_peer_id_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function в дополнение к psa_pake_set_user() для алгоритмов PAKE, которые связывают идентификатор пользователя с каждой стороной сеанса. Для алгоритмов PAKE, которые связывают с сеансом один идентификатор пользователя, вызывайте только psa_pake_set_user().

  Дополнительную информацию см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  peer_id недействителен для алгоритма и набора шифров `operation`.

  Примечание. При использовании встроенной реализации #PSA_ALG_JPAKE партнер ID должен быть string `"client"` (6-byte) или string `"server"` (6-byte).
  Сторонние драйверы могут иметь или не иметь это ограничение.

  </details>

  **Реализация C:** [psa_crypto.c:8901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8901)

  Источник: [crypto_extra.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1777) · [Адаптер LMX: crypto.lm2:21080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21080) · [crypto_extra.h:1819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1819) · [Адаптер LMX: crypto.lm2:21080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21080)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_12daeb2ce6ccc148).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L21170)

  Установите роль приложения для key exchange с аутентификацией по паролю.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT `role` не является допустимой ролью PAKE в алгоритме `operation`.
  #PSA_ERROR_NOT_SUPPORTED `role` для этого алгоритма не поддерживается или недействителен.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L21170):**

  ```lm2
  crypto\mbedtls\psa_pake_set_role(input_operation input_role)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Не всем алгоритмам PAKE необходимо различать взаимодействующие объекты.
  Вызов этой function не является обязательным для PAKE, для которых не требуется указание роли. Для таких PAKE parameter роли приложения игнорируется или #PSA_PAKE_ROLE_NONE может быть передан как `role.`.

  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  </details>

  **Реализация C:** [psa_crypto.c:8945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8945)

  Источник: [crypto_extra.h:1823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1823) · [Адаптер LMX: crypto.lm2:21153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21153) · [crypto_extra.h:1861](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1861) · [Адаптер LMX: crypto.lm2:21153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_c2e0d0a12fa5c4b3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L21121)

  Настройте пользователя ID для key exchange с аутентификацией по паролю.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED Значение `user_id` не поддерживается реализацией.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L21121):**

  ```lm2
  crypto\mbedtls\psa_pake_set_user(input_operation input_user_id input_user_id_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Вызовите эту function, чтобы установить пользователя ID. Для алгоритмов PAKE, которые связывают идентификатор пользователя с каждой стороной сеанса, вам также необходимо вызвать psa_pake_set_peer(). Для алгоритмов PAKE, которые связывают с сеансом один идентификатор пользователя, вызывайте только psa_pake_set_user().

  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  user_id недействителен для алгоритма и набора шифров `operation`.

  Примечание. При использовании встроенной реализации #PSA_ALG_JPAKE пользователь ID должен иметь string `"client"` (6-byte) или string `"server"` (6-byte).
  Сторонние драйверы могут иметь или не иметь это ограничение.

  </details>

  **Реализация C:** [psa_crypto.c:8857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8857)

  Источник: [crypto_extra.h:1732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1732) · [Адаптер LMX: crypto.lm2:21103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21103) · [crypto_extra.h:1773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1773) · [Адаптер LMX: crypto.lm2:21103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_07474e6eaa736fb0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21248)

  Установите информацию о сеансе для key exchange с аутентификацией по паролю.

  **Результат:** #PSA_SUCCESS Успех.
  #PSA_ERROR_INVALID_ARGUMENT Алгоритм в `cipher_suite` не является алгоритмом PAKE, или примитив PAKE в `cipher_suite` несовместим с алгоритмом PAKE, или алгоритм хеширования в `cipher_suite` недействителен или несовместим с Алгоритм PAKE и примитив.
  #PSA_ERROR_NOT_SUPPORTED Алгоритм в `cipher_suite` не поддерживается алгоритмом PAKE, или примитив PAKE в `cipher_suite` не поддерживается или несовместим с алгоритмом PAKE или алгоритмом хэширования в
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE Недопустимое состояние операции, или библиотека не была ранее инициализирована с помощью psa_crypto_init().
  Наличие этого кода при ошибке инициализации зависит от реализации.

  **Форма вызова [`psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L21248):**

  ```lm2
  crypto\mbedtls\psa_pake_setup(input_operation input_cipher_suite)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Последовательность операций по настройке key exchange с аутентификацией по паролю следующая:
  -# Выделить object операции, который будет передан всем перечисленным здесь function.
  -# Инициализируйте object операции одним из method, описанных в документации для #psa_pake_operation_t, например.
  #PSA_PAKE_OPERATION_INIT.
  -# Вызовите psa_pake_setup(), чтобы указать набор шифров.
  -# Вызовите function `psa_pake_set_xxx`() для операции, чтобы завершить настройку. Точная последовательность function `psa_pake_set_xxx`(), которую необходимо вызвать, зависит от используемого алгоритма.

  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  Типичная последовательность вызовов для выполнения ключа, проверенного паролем.
  обмен:
  -# Вызовите psa_pake_output(operation, #PSA_PAKE_STEP_KEY_SHARE, ...), чтобы получить общий ключ, который необходимо отправить партнеру.
  -# Вызовите psa_pake_input(operation, #PSA_PAKE_STEP_KEY_SHARE, ...), чтобы предоставить общий ключ, полученный от узла.
  -# В зависимости от алгоритма могут потребоваться дополнительные вызовы psa_pake_output() и psa_pake_input().
  -# Вызовите psa_pake_get_implicit_key() для доступа к общему секрету.

  Дополнительные сведения см. в документации по отдельным type алгоритмов PAKE (значения `PSA_ALG_XXX` type ::psa_algorithm_t, такие, что #PSA_ALG_IS_PAKE(`alg`)  является истинным).

  Если ошибка возникает на любом этапе после вызова psa_pake_setup(), операцию необходимо будет сбросить вызовом psa_pake_abort(). Приложение может вызвать psa_pake_abort() в любое время после инициализации операции.

  После успешного вызова psa_pake_setup() приложение должно в конечном итоге завершить операцию. Следующие события прекращают
  операция:
  - Вызов psa_pake_abort().
  — Успешный вызов psa_pake_get_implicit_key().

  cipher_suite  не поддерживается или несовместим с алгоритмом и примитивом PAKE.

  </details>

  **Реализация C:** [psa_crypto.c:8760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=ru#line-8760)

  Источник: [crypto_extra.h:1611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1611) · [Адаптер LMX: crypto.lm2:21230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21230) · [crypto_extra.h:1681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=ru#line-1681) · [Адаптер LMX: crypto.lm2:21230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21230)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_40c870e34674e78a).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### PKCS и PBKDF2

Эти семейства получают ключевой материал по параметрам соответствующего формата и функции получения ключа.

| Аргументы | Назначение и применение |
| --- | --- |
| `password`, `plen`, `pwd`, `pwdlen`, `salt`, `saltlen`, `slen` | Пароль и `salt` с длинами в байтах используются PBKDF2 или PKCS derivation. |
| `iterations`, `iteration_count`, `key_length`, `id` | `iterations` задаёт число повторов, `key_length` — длину результата в байтах; PKCS#12 `id` выбирает derivation key, IV или MAC. |
| `ctx`, `mbedtls_md`, `md_type`, `md_alg`, `cipher_alg`, `cipher_type`, `mode` | Описание hash/cipher и `mode` выбирает алгоритмы PKCS/PBKDF; `ctx` хранит HMAC context там, где его требует функция. |
| `oid`, `pbe_params`, `data`, `datalen`, `len`, `output`, `output_size`, `output_len` | PBE получает параметры алгоритма и входные байты; `output` имеет заданную ёмкость, `output_len` принимает записанную длину. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13600)

  Перевести PKCS#12 PBE алгоритм OID в md_type и cipher_type

  **Результат:** 0 в случае успеха или MBEDTLS_ERR_OID_NOT_FOUND.

  **Форма вызова [`mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13600):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pkcs12_pbe_alg(input_oid input_md_alg input_cipher_alg)
  ```

  **Реализация через макрос:** [oid.c:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-912) · [тело макроса: oid.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=ru#line-95)

  Источник: [oid.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-708) · [Адаптер LMX: crypto.lm2:13589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13589) · [oid.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=ru#line-718) · [Адаптер LMX: crypto.lm2:13589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_5ae643aac34f909e).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L22019)

  function деривации PKCS#12 использует пароль и соль для создания псевдослучайных bit для конкретного "purpose".

  **Результат:** 0 в случае успеха или ошибка type MD, BIGNUM .

  **Форма вызова [`mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L22019):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_derivation(input_data input_datalen input_pwd input_pwdlen input_salt input_saltlen input_mbedtls_md input_id input_iterations)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В зависимости от заданного идентификатора эта function может создать ключ шифрования/дешифрования, вектор инициализации или ключ целостности.

  сольлен — 0.

  </details>

  **Реализация C:** [pkcs12.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs12.c&lang=ru#line-326)

  Источник: [pkcs12.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs12.h&lang=ru#line-150) · [Адаптер LMX: crypto.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21993) · [pkcs12.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs12.h&lang=ru#line-177) · [Адаптер LMX: crypto.lm2:21993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-21993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ac5eef8187b9d5a4).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L15395)

  PKCS12 function на основе пароля (шифрование/дешифрование) для PBE на основе шифрования и mbedtls_md.

  **Результат:** 0 в случае успеха или код MBEDTLS_ERR_XXX.

  **Форма вызова [`mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L15395):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_pbe(input_pbe_params input_mode input_cipher_type input_md_type input_pwd input_pwdlen input_data input_len input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pwdlen — 0. Не следует использовать нулевой терминатор.
  len + 1 byte, округленный до размера блока блочного шифра, идентифицируемого `pbe_params.`.

  Примечание. При шифровании #MBEDTLS_CIPHER_PADDING_PKCS7 должен быть включен во время компиляции.

  устарела: эта function устарела и будет удалена в будущей версии библиотеки.
  Вместо этого используйте mbedtls_pkcs12_pbe_ext().

  предупреждение: При расшифровке:
  - если #MBEDTLS_CIPHER_PADDING_PKCS7 включен во время компиляции, эта function проверяет заполнение CBC и возвращает результат.
  #MBEDTLS_ERR_PKCS12_PASSWORD_MISMATCH, если заполнение неверно. Обратите внимание, что это может помочь активным злоумышленникам, пытающимся подобрать пароль. Также обратите внимание, что нет никакой гарантии, что неверный пароль будет обнаружен (вероятность правильного заполнения случайным паролем составляет около 1/255).
  - , если #MBEDTLS_CIPHER_PADDING_PKCS7 отключен во время компиляции, эта function не проверяет заполнение CBC.

  </details>

  **Реализация C:** [pkcs12.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs12.c&lang=ru#line-132)

  Источник: [pkcs12.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs12.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:15370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15370) · [pkcs12.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs12.h&lang=ru#line-89) · [Адаптер LMX: crypto.lm2:15370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_056a5db5b155f26b).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15365)

  PKCS12 function на основе пароля (шифрование/дешифрование) для PBE на основе шифрования и mbedtls_md.

  **Результат:** 0 в случае успеха или код MBEDTLS_ERR_XXX.

  **Форма вызова [`mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15365):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_pbe_ext(input_pbe_params input_mode input_cipher_type input_md_type input_pwd input_pwdlen input_data input_len input_output input_output_size input_output_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pwdlen — 0. Не следует использовать нулевой терминатор.
  len + 1 byte, округленный до размера блока блочного шифра, идентифицируемого `pbe_params.`.

  предупреждение: При расшифровке:
  - Эта function проверяет заполнение CBC и возвращает
  #MBEDTLS_ERR_PKCS12_PASSWORD_MISMATCH, если заполнение неверно. Обратите внимание, что это может помочь активным злоумышленникам, пытающимся подобрать пароль. Также обратите внимание, что нет никакой гарантии, что неверный пароль будет обнаружен (вероятность правильного заполнения случайным паролем составляет около 1/255).).

  </details>

  **Реализация C:** [pkcs12.c:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs12.c&lang=ru#line-150)

  Источник: [pkcs12.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs12.h&lang=ru#line-99) · [Адаптер LMX: crypto.lm2:15335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15335) · [pkcs12.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs12.h&lang=ru#line-139) · [Адаптер LMX: crypto.lm2:15335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-15335)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_97cea0fe14aa1a62).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L13475)

  PKCS#5 PBES2 function

  **Результат:** 0 в случае успеха или код MBEDTLS_ERR_XXX в случае неудачной проверки.

  **Форма вызова [`mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L13475):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbes2(input_pbe_params input_mode input_pwd input_pwdlen input_data input_datalen input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datalen + 1 byte, округленный до размера блока блочного шифра, идентифицируемого `pbe_params.`.

  Примечание. При шифровании #MBEDTLS_CIPHER_PADDING_PKCS7 должен быть включен во время компиляции.

  устарела: эта function устарела и будет удалена в будущей версии библиотеки.
  Вместо этого используйте mbedtls_pkcs5_pbes2_ext().

  предупреждение: При расшифровке:
  - если #MBEDTLS_CIPHER_PADDING_PKCS7 включен во время компиляции, эта function проверяет заполнение CBC и возвращает результат.
  #MBEDTLS_ERR_PKCS5_PASSWORD_MISMATCH, если заполнение неверно. Обратите внимание, что это может помочь активным злоумышленникам, пытающимся подобрать пароль. Также обратите внимание, что нет никакой гарантии, что неверный пароль будет обнаружен (вероятность правильного заполнения случайным паролем составляет около 1/255).
  - , если #MBEDTLS_CIPHER_PADDING_PKCS7 отключен во время компиляции, эта function не проверяет заполнение CBC.

  </details>

  **Реализация C:** [pkcs5.c:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=ru#line-113)

  Источник: [pkcs5.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-44) · [Адаптер LMX: crypto.lm2:13454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13454) · [pkcs5.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-84) · [Адаптер LMX: crypto.lm2:13454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_bd2377128106d3ce).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13506)

  PKCS#5 PBES2 function

  **Результат:** 0 в случае успеха или код MBEDTLS_ERR_XXX в случае сбоя анализа или расшифровки.

  **Форма вызова [`mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13506):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbes2_ext(input_pbe_params input_mode input_pwd input_pwdlen input_data input_datalen input_output input_output_size input_output_len)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  datalen + 1 byte, округленный до размера блока блочного шифра, идентифицируемого `pbe_params.`.

  предупреждение: При расшифровке:
  - Эта function проверяет заполнение CBC и возвращает
  #MBEDTLS_ERR_PKCS5_PASSWORD_MISMATCH, если заполнение неверно. Обратите внимание, что это может помочь активным злоумышленникам, пытающимся подобрать пароль. Также обратите внимание, что нет никакой гарантии, что неверный пароль будет обнаружен (вероятность правильного заполнения случайным паролем составляет около 1/255).).

  </details>

  **Реализация C:** [pkcs5.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=ru#line-129)

  Источник: [pkcs5.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-92) · [Адаптер LMX: crypto.lm2:13480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13480) · [pkcs5.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-125) · [Адаптер LMX: crypto.lm2:13480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-13480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_cfa6c3900830c5d0).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L18255)

  PKCS#5 PBKDF2 с использованием HMAC

  **Результат:** 0 в случае успеха или код MBEDTLS_ERR_XXX в случае неудачной проверки.

  **Форма вызова [`mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L18255):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbkdf2_hmac(input_ctx input_password input_plen input_salt input_slen input_iteration_count input_key_length input_output)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  устарел: заменен на mbedtls_pkcs5_pbkdf2_hmac_ext().

  </details>

  **Реализация C:** [pkcs5.c:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=ru#line-358)

  Источник: [pkcs5.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-157) · [Адаптер LMX: crypto.lm2:18234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18234) · [pkcs5.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-173) · [Адаптер LMX: crypto.lm2:18234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-18234)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_836d1228004f2c9f).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PBKDF2](https://ru.wikipedia.org/wiki/PBKDF2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12353)

  PKCS#5 PBKDF2 с использованием HMAC без использования context HMAC

  **Результат:** 0 в случае успеха или код MBEDTLS_ERR_XXX в случае неудачной проверки.

  **Форма вызова [`mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12353):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbkdf2_hmac_ext(input_md_type input_password input_plen input_salt input_slen input_iteration_count input_key_length input_output)
  ```

  **Реализация C:** [pkcs5.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=ru#line-369)

  Источник: [pkcs5.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-135) · [Адаптер LMX: crypto.lm2:12332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12332) · [pkcs5.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-149) · [Адаптер LMX: crypto.lm2:12332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-12332)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_ec42a76d411adce3).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: PBKDF2](https://ru.wikipedia.org/wiki/PBKDF2) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10389)

  План осмотра

  **Результат:** 0 в случае успеха или 1, если тест не пройден.

  **Форма вызова [`mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10389):**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_self_test(input_verbose)
  ```

  <a id="worked-capi_b472d17fc095f685"></a>
  **Пример на LMX · `mbedtls_pkcs5_self_test`**

  Проверим `PKCS5` без промежуточного вывода.

  ```lm2
  int:
      verbose := 0
      status := crypto\mbedtls\mbedtls_pkcs5_self_test(verbose)
      passed := status = 0
  ```

  Нулевой код даёт `passed = 1`. Сам код остаётся в `status` для диагностики.

  **Реализация C — варианты исходников:** [pkcs5.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=ru#line-399) · [pkcs5.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpkcs5.c&lang=ru#line-460)

  Источник: [pkcs5.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-185) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263) · [pkcs5.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpkcs5.h&lang=ru#line-190) · [Адаптер LMX: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=ru#line-10263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.ru.md#method-capi_b472d17fc095f685).

  **По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: TLS](https://ru.wikipedia.org/wiki/TLS) · [Википедия: MbedTLS](https://ru.wikipedia.org/wiki/MbedTLS) · [Репозиторий: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
