# Пароли и получение ключей

Пароли и получение ключей — библиотеки Apache APR-util, libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

Пароль обрабатывают функцией получения ключа с солью и явно выбранными затратами памяти и времени. Сохранённое представление хеша проверяют соответствующей функцией verify. KDF от готового ключа решает отдельную задачу: получает ключи для разных контекстов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Apache APR-util | [Справка](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L7) | Дополнительные службы APR: кодирование, контейнеры, XML и доступ к данным. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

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

- [`crypto\crypto_passphrase`](../../docs/core_catalog/bindings/crypto.lm2#L275)

  Create a key from the given passphrase. By default, the PBKDF2 algorithm is used to generate the key from the passphrase. It is expected that the same pass phrase will generate the same key, regardless of the backend crypto platform used. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

  **Результат:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
  error occurred while generating the key. APR_ENOCIPHER if the type or mode
  is not supported by the particular backend. APR_EKEYTYPE if the key type is
  not known. APR_EPADDING if padding was requested but is not supported.
  APR_ENOTIMPL if not implemented.

  **Форма вызова:**

  ```lm2
  crypto\apr_util\crypto_passphrase(key := input_key; ivSize := input_ivSize; pass := input_pass; passLen := input_passLen; salt := input_salt; saltLen := input_saltLen; type := input_type; mode := input_mode; doPad := input_doPad; iterations := input_iterations; f := input_f; p := input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [apr_crypto.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L316) · [apr_crypto.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L345)

  [Полная справка](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_67da53c606587b9c).

- [`crypto\crypto_pwhash`](../../docs/core_catalog/bindings/crypto.lm2#L4667)

  With this function, do not forget to store all parameters, including the algorithm identifier in order to produce deterministic output. The crypto_pwhash_* definitions, including crypto_pwhash_ALG_DEFAULT, may change.

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L97) · [crypto_pwhash.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e0d22a24ca60e8b).

- [`crypto\crypto_pwhash_alg_default`](../../docs/core_catalog/bindings/crypto.lm2#L6211)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_default()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_462ebf0d292edb79).

- [`crypto\crypto_pwhash_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7285)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_641ab7449bbc48b6).

- [`crypto\crypto_pwhash_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7290)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e47bc0e0fd235559).

- [`crypto\crypto_pwhash_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7295)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L79)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b47549ead5916342).

- [`crypto\crypto_pwhash_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7300)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L71)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3edc9818b711d4cb).

- [`crypto\crypto_pwhash_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7305)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6b3683bb6ef66d78).

- [`crypto\crypto_pwhash_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7310)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_moderate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L87)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_01ab61afd90aaba5).

- [`crypto\crypto_pwhash_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7315)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_memlimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8aa12e6db681b50).

- [`crypto\crypto_pwhash_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7320)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_488a42e56b223b3c).

- [`crypto\crypto_pwhash_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7325)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7fdbd2235227aa1c).

- [`crypto\crypto_pwhash_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7330)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_54aad7121a08a62f).

- [`crypto\crypto_pwhash_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7335)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_moderate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L83)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_48238ae2fec5fc08).

- [`crypto\crypto_pwhash_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7340)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_opslimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a71ed2656325badf).

- [`crypto\crypto_pwhash_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7345)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_passwd_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b7f91844ec94b70).

- [`crypto\crypto_pwhash_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7350)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_passwd_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed350b5cba3a1a2a).

- [`crypto\crypto_pwhash_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6110)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L140)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_71608ed385645ed9).

- [`crypto\crypto_pwhash_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7355)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_saltbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3b0f4f2b473dc68f).

- [`crypto\crypto_pwhash_str`](../../docs/core_catalog/bindings/crypto.lm2#L2258)

  The output string already includes all the required parameters, including the algorithm identifier. The string is all that has to be stored in order to verify a password.

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L110) · [crypto_pwhash.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_fa4a2d7eb34af807).

- [`crypto\crypto_pwhash_str_alg`](../../docs/core_catalog/bindings/crypto.lm2#L2238)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_alg(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L122)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c3d97821a6b58b39).

- [`crypto\crypto_pwhash_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2347)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L134)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5450c06c674d3172).

- [`crypto\crypto_pwhash_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2382)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6ecd6e766b26d4b4).

- [`crypto\crypto_pwhash_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7430)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_strbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_efefb980a5ccbc1a).

- [`crypto\crypto_pwhash_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6120)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_strprefix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dafc0c6063816ab1).

### Argon2

Вход включает пароль, соль и параметры памяти и вычислений выбранного варианта Argon2.

| Аргументы | Назначение и применение |
| --- | --- |
| Monocypher: `inputs`, `extras` | `inputs` содержит pass/`salt` и их размеры; `extras` — необязательный ключ и дополнительные аутентифицируемые данные с размерами. `crypto_argon2_no_extras` задаёт пустые `extras`. |
| `config`, `work_area` | `config` выбирает Argon2d/i/id, nb_blocks, nb_passes и nb_lanes. Nb_blocks ≥ 8 × nb_lanes, nb_passes ≥ 1; `work_area` вмещает nb_blocks блоков по 1024 байта. |
| Libsodium: `passwd`, `passwdlen`, `salt`, `opslimit`, `memlimit`, `alg` | Пароль передаётся с длиной в байтах; `opslimit` и `memlimit` задают вычислительную стоимость и память в байтах. `alg` выбирает вариант Argon2. |
| `hash`, `hash_size`, `out`, `outlen`, `str` | `hash`/`out` принимает двоичный результат заданной длины; `str` используется для кодированного хеш пароля и его проверки. |

- [`crypto\crypto_argon2`](../../docs/core_catalog/bindings/crypto.lm2#L24146)

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_argon2(hash := input_hash; hash_size := input_hash_size; work_area := input_work_area; config := input_config; inputs := input_inputs; extras := input_extras)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.h:181](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L181)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_008a874a61beec3d).

- [`crypto\crypto_pwhash_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L6201)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_argon2i13()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dcc24781dac94f5d).

- [`crypto\crypto_pwhash_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L6206)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_alg_argon2id13()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c60a76e3863a31bc).

- [`crypto\crypto_pwhash_argon2i`](../../docs/core_catalog/bindings/crypto.lm2#L4679)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2i.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1b3b04342955c580).

- [`crypto\crypto_pwhash_argon2i_alg_argon2i13`](../../docs/core_catalog/bindings/crypto.lm2#L6216)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_alg_argon2i13()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_395acf7fa0fb036a).

- [`crypto\crypto_pwhash_argon2i_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7125)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8598a375b1ee9722).

- [`crypto\crypto_pwhash_argon2i_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7130)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7227bc505a5cf7ad).

- [`crypto\crypto_pwhash_argon2i_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7135)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_583a4c9aae5d55e5).

- [`crypto\crypto_pwhash_argon2i_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7140)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_07be4f3a23c0f9c4).

- [`crypto\crypto_pwhash_argon2i_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7145)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4a746d5b651c5a43).

- [`crypto\crypto_pwhash_argon2i_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7150)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_moderate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f155883aac27aa83).

- [`crypto\crypto_pwhash_argon2i_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7155)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_memlimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_911838eb5a2a225c).

- [`crypto\crypto_pwhash_argon2i_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7160)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ad31b8bd742c2dd).

- [`crypto\crypto_pwhash_argon2i_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7165)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_697526603beb562f).

- [`crypto\crypto_pwhash_argon2i_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7170)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3150234ac34f0b9e).

- [`crypto\crypto_pwhash_argon2i_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7175)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_moderate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8745c2ce5ff3be4c).

- [`crypto\crypto_pwhash_argon2i_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7180)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_opslimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_da3e16fdd06cc600).

- [`crypto\crypto_pwhash_argon2i_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7185)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_passwd_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3253e273c3409d40).

- [`crypto\crypto_pwhash_argon2i_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7190)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_passwd_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9defaa42f57fe75b).

- [`crypto\crypto_pwhash_argon2i_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7195)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_saltbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_21ea4b56c1dff81d).

- [`crypto\crypto_pwhash_argon2i_str`](../../docs/core_catalog/bindings/crypto.lm2#L2276)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2i.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e45c94511910ca69).

- [`crypto\crypto_pwhash_argon2i_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2326)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2i.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_554bb3b02d59ee3e).

- [`crypto\crypto_pwhash_argon2i_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2361)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2i.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_da1133c3298e42ef).

- [`crypto\crypto_pwhash_argon2i_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7200)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_strbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_df799ca12c52ef72).

- [`crypto\crypto_pwhash_argon2i_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6100)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2i_strprefix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2i.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2i.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9767667f50beb2e5).

- [`crypto\crypto_pwhash_argon2id`](../../docs/core_catalog/bindings/crypto.lm2#L4691)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2id.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5fee9e0711941ec0).

- [`crypto\crypto_pwhash_argon2id_alg_argon2id13`](../../docs/core_catalog/bindings/crypto.lm2#L6221)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_alg_argon2id13()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0c22c1891d171433).

- [`crypto\crypto_pwhash_argon2id_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7205)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_13bb9553631dec1c).

- [`crypto\crypto_pwhash_argon2id_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7210)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_16c40e0591b4c8f0).

- [`crypto\crypto_pwhash_argon2id_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7215)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8fead4cac59e58d0).

- [`crypto\crypto_pwhash_argon2id_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7220)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L64)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d4704c7f96beb590).

- [`crypto\crypto_pwhash_argon2id_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7225)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d973cb2baad79e98).

- [`crypto\crypto_pwhash_argon2id_memlimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7230)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_moderate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ae8031a172111465).

- [`crypto\crypto_pwhash_argon2id_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7235)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_memlimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L88)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8de48d923bf20e18).

- [`crypto\crypto_pwhash_argon2id_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7240)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2f87dd5bab364025).

- [`crypto\crypto_pwhash_argon2id_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7245)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e338a175c96c300).

- [`crypto\crypto_pwhash_argon2id_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7250)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d57359cd2e9417ec).

- [`crypto\crypto_pwhash_argon2id_opslimit_moderate`](../../docs/core_catalog/bindings/crypto.lm2#L7255)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_moderate()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_803061d855ed43a2).

- [`crypto\crypto_pwhash_argon2id_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7260)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_opslimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5152039162c9f07d).

- [`crypto\crypto_pwhash_argon2id_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7265)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_passwd_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dce9e92f2fa3e92a).

- [`crypto\crypto_pwhash_argon2id_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7270)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_passwd_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_dc958171ca833fb1).

- [`crypto\crypto_pwhash_argon2id_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7275)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_saltbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_01e7a85deb6823f6).

- [`crypto\crypto_pwhash_argon2id_str`](../../docs/core_catalog/bindings/crypto.lm2#L2294)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2id.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_092e8b9e2219a0a2).

- [`crypto\crypto_pwhash_argon2id_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2333)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2id.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_823c81712694244a).

- [`crypto\crypto_pwhash_argon2id_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2368)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_argon2id.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L108)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e429f4ff4397af81).

- [`crypto\crypto_pwhash_argon2id_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7280)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_strbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38876971f833cb8a).

- [`crypto\crypto_pwhash_argon2id_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6105)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_argon2id_strprefix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_argon2id.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_argon2id.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_230ffc520549a12a).

### Ключи из готового ключевого материала

Получение дочерних ключей связывает исходный ключ с контекстом, идентификатором или дополнительными данными выбранной KDF.

| Аргументы | Назначение и применение |
| --- | --- |
| `key`, `k`, `subkey`, `subkey_len`, `subkey_id`, `ctx` | Libsodium KDF получает основной ключ, числовой `subkey` ID и фиксированный context; `subkey` принимает `subkey_len` байтов. Keygen заполняет основной ключ. |
| PSA: `operation`, `alg`, `capacity`, `step` | `operation` хранит derivation; `alg` выбирает алгоритм, `step` — роль следующего входа. `capacity` ограничивает число выводимых байтов. |
| `data`, `data_length`, `value`, `private_key`, `peer_key`, `peer_key_length` | Входом выбранного `step` служат байты, целое значение либо материал `key` agreement. Private `key` задаётся ID, peer `key` — буфером. |
| `output`, `output_length`, `attributes`, `expected`, `expected_length` | `output` получает производные байты; output_key создаёт `key` по `attributes`. Verify сравнивает derivation с `expected` заданной длины. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Дополнительные параметры создания производного ключа. Форма custom читает описание `custom` и отдельные байты `custom_data`; форма ext читает `params`, а `params_data_length` задаёт длину `params->data` в байтах. |

- [`crypto\crypto_kdf_blake2b_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6920)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_blake2b.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1619d7b83e6d8931).

- [`crypto\crypto_kdf_blake2b_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6925)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_blake2b.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d3fd4687f2599436).

- [`crypto\crypto_kdf_blake2b_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6930)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_contextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_blake2b.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2c071fd297575f50).

- [`crypto\crypto_kdf_blake2b_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L4619)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_derive_from_key(subkey := input_subkey; subkey_len := input_subkey_len; subkey_id := input_subkey_id; ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_blake2b.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d7718089b83fb59d).

- [`crypto\crypto_kdf_blake2b_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6935)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_blake2b_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_blake2b.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_blake2b.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c029dd1a84038832).

- [`crypto\crypto_kdf_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6940)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c9e7d3cc37df892f).

- [`crypto\crypto_kdf_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6945)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b1025be23f553c8a).

- [`crypto\crypto_kdf_contextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L6950)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_contextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_85567a7eda122d4e).

- [`crypto\crypto_kdf_derive_from_key`](../../docs/core_catalog/bindings/crypto.lm2#L4601)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_derive_from_key(subkey := input_subkey; subkey_len := input_subkey_len; subkey_id := input_subkey_id; ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c1263ef774ba3c78).

- [`crypto\crypto_kdf_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6995)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b66efed617127f94).

- [`crypto\crypto_kdf_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2028)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d93ab2862c3b5409).

- [`crypto\crypto_kdf_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6080)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bedff9519fb84c08).

- [`crypto\psa_key_derivation_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21788)

  Abort a key derivation operation.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_abort(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4082](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4082) · [crypto.h:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dbb04053485ce555).

- [`crypto\psa_key_derivation_get_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L11918)

  Retrieve the current capacity of a key derivation operation.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_get_capacity(operation := input_operation; capacity := input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3317) · [crypto.h:3336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3336)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bac40cc3f1cab66d).

- [`crypto\psa_key_derivation_input_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L19893)

  Provide an input for key derivation or key agreement.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this input `step`, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_bytes(operation := input_operation; step := input_step; data := input_data; data_length := input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3377) · [crypto.h:3417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a9d7d109f6208d89).

- [`crypto\psa_key_derivation_input_integer`](../../docs/core_catalog/bindings/crypto.lm2#L19940)

  Provide a numeric input for key derivation or key agreement.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this input `step`, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_integer(operation := input_operation; step := input_step; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3423) · [crypto.h:3460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_272ab15948d727d7).

- [`crypto\psa_key_derivation_input_key`](../../docs/core_catalog/bindings/crypto.lm2#L19918)

  Provide an input for key derivation in the form of a key.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key allows neither #PSA_KEY_USAGE_DERIVE nor
  #PSA_KEY_USAGE_VERIFY_DERIVATION, or it doesn't allow this
  algorithm.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this input `step`, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_input_key(operation := input_operation; step := input_step; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3465) · [crypto.h:3528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3528)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_88d03291682cb896).

- [`crypto\psa_key_derivation_key_agreement`](../../docs/core_catalog/bindings/crypto.lm2#L19869)

  Perform a key agreement and use the shared secret as input to a key derivation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid for this key agreement `step`,
  or the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_key_agreement(operation := input_operation; step := input_step; private_key := input_private_key; peer_key := input_peer_key; peer_key_length := input_peer_key_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3533) · [crypto.h:3596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bc63c1a5421d6f8d).

- [`crypto\psa_key_derivation_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20719)

  Return an initial value for a key derivation operation object.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto.h:3250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3250) · [crypto.h:3252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3252)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_df5f005509b37845).

- [`crypto\psa_key_derivation_output_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L19990)

  Read some data from a key derivation operation.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  One of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_DATA
  The operation's capacity was less than
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_bytes(operation := input_operation; output := input_output; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3603) · [crypto.h:3643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3643)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_74efe395d72e9c0b).

- [`crypto\psa_key_derivation_output_key`](../../docs/core_catalog/bindings/crypto.lm2#L11842)

  Derive a key from an ongoing key derivation operation.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INSUFFICIENT_DATA
  There was not enough data to create the desired key.
  Note that in this case, no output is written to the output buffer.
  The operation's capacity is set to 0, thus subsequent calls to
  this function will not succeed, even with a smaller output buffer.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular location.
  #PSA_ERROR_INVALID_ARGUMENT
  The provided key attributes are not valid for the operation.
  #PSA_ERROR_NOT_PERMITTED
  The #PSA_KEY_DERIVATION_INPUT_SECRET or
  #PSA_KEY_DERIVATION_INPUT_PASSWORD input was not provided through a
  key; or one of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key(attributes := input_attributes; operation := input_operation; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3648) · [crypto.h:3798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3798)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_550ea21bd2f54098).

- [`crypto\psa_key_derivation_output_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L11769)

  Derive a key from an ongoing key derivation operation with custom production parameters.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INSUFFICIENT_DATA
  There was not enough data to create the desired key.
  Note that in this case, no output is written to the output buffer.
  The operation's capacity is set to 0, thus subsequent calls to
  this function will not succeed, even with a smaller output buffer.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular location.
  #PSA_ERROR_INVALID_ARGUMENT
  The provided key attributes are not valid for the operation.
  #PSA_ERROR_NOT_PERMITTED
  The #PSA_KEY_DERIVATION_INPUT_SECRET or
  #PSA_KEY_DERIVATION_INPUT_PASSWORD input was not provided through a
  key; or one of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key_custom(attributes := input_attributes; operation := input_operation; custom := input_custom; custom_data := input_custom_data; custom_data_length := input_custom_data_length; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3803) · [crypto.h:3870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4218d945646c7309).

- [`crypto\psa_key_derivation_output_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L11809)

  Derive a key from an ongoing key derivation operation with custom production parameters.

  **Результат:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INSUFFICIENT_DATA
  There was not enough data to create the desired key.
  Note that in this case, no output is written to the output buffer.
  The operation's capacity is set to 0, thus subsequent calls to
  this function will not succeed, even with a smaller output buffer.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular location.
  #PSA_ERROR_INVALID_ARGUMENT
  The provided key attributes are not valid for the operation.
  #PSA_ERROR_NOT_PERMITTED
  The #PSA_KEY_DERIVATION_INPUT_SECRET or
  #PSA_KEY_DERIVATION_INPUT_PASSWORD input was not provided through a
  key; or one of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_DERIVE.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_output_key_ext(attributes := input_attributes; operation := input_operation; params := input_params; params_data_length := input_params_data_length; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3884](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3884) · [crypto.h:3952](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3952)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b75b215a962195f7).

- [`crypto\psa_key_derivation_set_capacity`](../../docs/core_catalog/bindings/crypto.lm2#L20009)

  Set the maximum capacity of a key derivation operation.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or the
  library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_set_capacity(operation := input_operation; capacity := input_capacity)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3340) · [crypto.h:3364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_218d14f95f1fd715).

- [`crypto\psa_key_derivation_setup`](../../docs/core_catalog/bindings/crypto.lm2#L19836)

  Set up a key derivation operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_setup(operation := input_operation; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:3254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3254) · [crypto.h:3313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91404c1c50875221).

- [`crypto\psa_key_derivation_verify_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L19815)

  Compare output data from a key derivation operation to an expected value.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The output was read successfully, but it differs from the expected
  output.
  #PSA_ERROR_NOT_PERMITTED
  One of the inputs was a key whose policy didn't allow
  #PSA_KEY_USAGE_VERIFY_DERIVATION.
  #PSA_ERROR_INSUFFICIENT_DATA
  The operation's capacity was less than
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Пример из документации:**

  ```c
  psa_key_derivation_output_bytes(operation, tmp, output_length);
  if (memcmp(output, tmp, output_length) != 0)
      return PSA_ERROR_INVALID_SIGNATURE;
  ```

  Example included in the pinned source documentation; not executed here.

  Источник: [crypto.h:3960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L3960) · [crypto.h:4013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4013)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5dc65b22fecd9d95).

- [`crypto\psa_key_derivation_verify_key`](../../docs/core_catalog/bindings/crypto.lm2#L19968)

  Compare output data from a key derivation operation to an expected value stored in a key object.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_SIGNATURE
  The output was read successfully, but if differs from the expected
  output.
  #PSA_ERROR_INVALID_HANDLE
  The key passed as the expected value does not exist.
  #PSA_ERROR_INVALID_ARGUMENT
  The key passed as the expected value has an invalid type.
  #PSA_ERROR_NOT_PERMITTED
  The key passed as the expected value does not allow this usage or
  this algorithm; or one of the inputs was a key whose policy didn't
  allow #PSA_KEY_USAGE_VERIFY_DERIVATION.
  #PSA_ERROR_INSUFFICIENT_DATA
  The operation's capacity was less than
  the length of the expected value. In this case,
  the operation's capacity is set to 0, thus
  subsequent calls to this function will not
  succeed, even with a smaller expected output.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active and completed
  all required input steps), or the library has not been previously
  initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_key_derivation_verify_key(operation := input_operation; expected := input_expected)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:4018](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4018) · [crypto.h:4078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6116d8d902870251).

### HKDF: извлечение и расширение

Extract получает промежуточный ключ, expand строит выход требуемой длины с заданным info.

| Аргументы | Назначение и применение |
| --- | --- |
| `ikm`, `ikm_len`, `ikm_size`, `salt`, `salt_len`, `salt_size` | Extract получает исходный материал ключа и `salt`; размеры задаются в байтах. |
| `prk`, `prk_len`, `prk_size` | `prk` — выход extract и вход expand; его размер должен соответствовать выбранному хешу. |
| `info`, `info_len`, `info_size`, `ctx`, `ctx_len` | Context/`info` разделяет назначения производных ключей; это строка байтов с явной длиной. |
| `okm`, `okm_len`, `okm_size`, `out`, `out_len` | Выходной материал ключа и требуемая длина. Для Mbed TLS HKDF длина не превышает 255 × размер hash. |
| `md`, `state` | `md` выбирает hash в Mbed TLS; `state` хранит промежуточный extract в пошаговом API. |

- [`crypto\crypto_kdf_hkdf_sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6955)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha256.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_38d75f164add473a).

- [`crypto\crypto_kdf_hkdf_sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6960)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha256.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8397e7828a74e6b).

- [`crypto\crypto_kdf_hkdf_sha256_expand`](../../docs/core_catalog/bindings/crypto.lm2#L4522)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_expand(out := input_out; out_len := input_out_len; ctx := input_ctx; ctx_len := input_ctx_len; prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_56e834be3ed0327a).

- [`crypto\crypto_kdf_hkdf_sha256_extract`](../../docs/core_catalog/bindings/crypto.lm2#L4851)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract(prk := input_prk; salt := input_salt; salt_len := input_salt_len; ikm := input_ikm; ikm_len := input_ikm_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5b94c12038119255).

- [`crypto\crypto_kdf_hkdf_sha256_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L5498)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_final(state := input_state; prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha256.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f65557ae95be84a).

- [`crypto\crypto_kdf_hkdf_sha256_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L5486)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_init(state := input_state; salt := input_salt; salt_len := input_salt_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7b0a63c22483cabc).

- [`crypto\crypto_kdf_hkdf_sha256_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L5473)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_extract_update(state := input_state; ikm := input_ikm; ikm_len := input_ikm_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha256.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_eafab61bc37c5fac).

- [`crypto\crypto_kdf_hkdf_sha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6965)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a9c67a15c857a86).

- [`crypto\crypto_kdf_hkdf_sha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2037)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_keygen(prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha256.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_431bfc436726991f).

- [`crypto\crypto_kdf_hkdf_sha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6970)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha256.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha256.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f1ff2d5696381dc2).

- [`crypto\crypto_kdf_hkdf_sha512_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L6975)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha512.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_060e4e9b4ef52ee0).

- [`crypto\crypto_kdf_hkdf_sha512_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L6980)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha512.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L25)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5f1675d3b5b6b682).

- [`crypto\crypto_kdf_hkdf_sha512_expand`](../../docs/core_catalog/bindings/crypto.lm2#L4583)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_expand(out := input_out; out_len := input_out_len; ctx := input_ctx; ctx_len := input_ctx_len; prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha512.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_81291d6bfcce8a79).

- [`crypto\crypto_kdf_hkdf_sha512_extract`](../../docs/core_catalog/bindings/crypto.lm2#L4869)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract(prk := input_prk; salt := input_salt; salt_len := input_salt_len; ikm := input_ikm; ikm_len := input_ikm_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha512.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f291b5b86eade9f6).

- [`crypto\crypto_kdf_hkdf_sha512_extract_final`](../../docs/core_catalog/bindings/crypto.lm2#L5537)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_final(state := input_state; prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha512.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L67)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a1a650d1b46a55c).

- [`crypto\crypto_kdf_hkdf_sha512_extract_init`](../../docs/core_catalog/bindings/crypto.lm2#L5525)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_init(state := input_state; salt := input_salt; salt_len := input_salt_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_47fa46365d384b3f).

- [`crypto\crypto_kdf_hkdf_sha512_extract_update`](../../docs/core_catalog/bindings/crypto.lm2#L5512)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_extract_update(state := input_state; ikm := input_ikm; ikm_len := input_ikm_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha512.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L62)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_1c17e54670902303).

- [`crypto\crypto_kdf_hkdf_sha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6985)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e177a372776592ca).

- [`crypto\crypto_kdf_hkdf_sha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2046)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_keygen(prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_kdf_hkdf_sha512.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L38)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d44998fee53d5486).

- [`crypto\crypto_kdf_hkdf_sha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6990)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_kdf_hkdf_sha512_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_kdf_hkdf_sha512.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kdf_hkdf_sha512.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_06e37249b61f094d).

- [`crypto\crypto_sha512_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L24169)

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_sha512_hkdf(okm := input_okm; okm_size := input_okm_size; ikm := input_ikm; ikm_size := input_ikm_size; salt := input_salt; salt_size := input_salt_size; info := input_info; info_size := input_info_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher-ed25519.h:109](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L109)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_878bb623edff5862).

- [`crypto\crypto_sha512_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L24221)

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_sha512_hkdf_expand(okm := input_okm; okm_size := input_okm_size; prk := input_prk; prk_size := input_prk_size; info := input_info; info_size := input_info_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher-ed25519.h:106](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/optional/monocypher-ed25519.h#L106)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_69de428f899daf0e).

- [`crypto\mbedtls_hkdf`](../../docs/core_catalog/bindings/crypto.lm2#L11038)

  This is the HMAC-based Extract-and-Expand Key Derivation Function (HKDF).

  **Результат:** 0 on success.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA when the parameters are invalid.
  An MBEDTLS_ERR_MD_* error for errors returned from the underlying
  MD layer.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf(md := input_md; salt := input_salt; salt_len := input_salt_len; ikm := input_ikm; ikm_len := input_ikm_len; info := input_info; info_len := input_info_len; okm := input_okm; okm_len := input_okm_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hkdf.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L32) · [hkdf.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9a4c3be5bc28245e).

- [`crypto\mbedtls_hkdf_expand`](../../docs/core_catalog/bindings/crypto.lm2#L11005)

  Expand the supplied `prk` into several additional pseudorandom keys, which is the output of the HKDF.

  **Результат:** 0 on success.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA when the parameters are invalid.
  An MBEDTLS_ERR_MD_* error for errors returned from the underlying
  MD layer.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf_expand(md := input_md; prk := input_prk; prk_len := input_prk_len; info := input_info; info_len := input_info_len; okm := input_okm; okm_len := input_okm_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hkdf.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L90) · [hkdf.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_77ca5e4580fcf940).

- [`crypto\mbedtls_hkdf_extract`](../../docs/core_catalog/bindings/crypto.lm2#L11084)

  Take the input keying material `ikm` and extract from it a fixed-length pseudorandom key `prk.`

  **Результат:** 0 on success.
  #MBEDTLS_ERR_HKDF_BAD_INPUT_DATA when the parameters are invalid.
  An MBEDTLS_ERR_MD_* error for errors returned from the underlying
  MD layer.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hkdf_extract(md := input_md; salt := input_salt; salt_len := input_salt_len; ikm := input_ikm; ikm_len := input_ikm_len; prk := input_prk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hkdf.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L61) · [hkdf.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hkdf.h#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_99026d1403eeb74c).

### scrypt

Параметры памяти и числа вычислений определяют стоимость получения ключа из пароля.

| Аргументы | Назначение и применение |
| --- | --- |
| `passwd`, `passwdlen`, `salt`, `saltlen` | Пароль и `salt` передаются байтами; явные длины задаются отдельно. |
| `N`, `r`, `p`, `opslimit`, `memlimit` | В scrypt `N` задаёт вычислительную стоимость, `r` — размер блока, `p` — степень параллелизма. В высокоуровневом API `opslimit` ограничивает вычислительную работу, `memlimit` — память в байтах. |
| `out`, `outlen`, `buf`, `buflen`, `str` | `out`/`buf` принимает производные байты; `str` хранит кодированный хеш пароля для verify/needs_rehash. |

- [`crypto\crypto_pwhash_scryptsalsa208sha256`](../../docs/core_catalog/bindings/crypto.lm2#L4713)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256(out := input_out; outlen := input_outlen; passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_09add31a8de09e8d).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_max`](../../docs/core_catalog/bindings/crypto.lm2#L7360)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7139a1267eef2e0c).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_bytes_min`](../../docs/core_catalog/bindings/crypto.lm2#L7365)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_bytes_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f350bb8da6bfa8c4).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_ll`](../../docs/core_catalog/bindings/crypto.lm2#L2435)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_ll(passwd := input_passwd; passwdlen := input_passwdlen; salt := input_salt; saltlen := input_saltlen; N := input_N; r := input_r; p := input_p; buf := input_buf; buflen := input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63fb6d1ef35a9559).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7370)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L69)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ac61a7386161c6df).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7375)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c99ca2a6d79b330d).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7380)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a4343603bd190822).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7385)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_memlimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_860812f33189d01b).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive`](../../docs/core_catalog/bindings/crypto.lm2#L7390)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_interactive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c4c554f10bc4b504).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_max`](../../docs/core_catalog/bindings/crypto.lm2#L7395)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_63275bc51d8461e6).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_min`](../../docs/core_catalog/bindings/crypto.lm2#L7400)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7aaf81cc09a39f20).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive`](../../docs/core_catalog/bindings/crypto.lm2#L7405)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_opslimit_sensitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L73)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_84fa5403bda99924).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_max`](../../docs/core_catalog/bindings/crypto.lm2#L7410)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_max()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4faf2549121cccfa).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_passwd_min`](../../docs/core_catalog/bindings/crypto.lm2#L7415)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_passwd_min()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d3c090d0eafce45a).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_saltbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7420)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_saltbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L36)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f8cdd2e63dbd01d8).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str`](../../docs/core_catalog/bindings/crypto.lm2#L2312)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str(out := input_out; passwd := input_passwd; passwdlen := input_passwdlen; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_59713471c680310c).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash`](../../docs/core_catalog/bindings/crypto.lm2#L2340)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_needs_rehash(str := input_str; opslimit := input_opslimit; memlimit := input_memlimit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf0c4b208d0812ef).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_str_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2375)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_str_verify(str := input_str; passwd := input_passwd; passwdlen := input_passwdlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L98)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5563b58084b3cc2a).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_strbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7425)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L40)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d24a59b115457b86).

- [`crypto\crypto_pwhash_scryptsalsa208sha256_strprefix`](../../docs/core_catalog/bindings/crypto.lm2#L6115)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_pwhash_scryptsalsa208sha256_strprefix()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_pwhash_scryptsalsa208sha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_pwhash_scryptsalsa208sha256.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_877eed32ca1de9ef).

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

- [`crypto\mbedtls_ecjpake_check`](../../docs/core_catalog/bindings/crypto.lm2#L9319)

  Check if an ECJPAKE context is ready for use.

  **Результат:** `0` if the context is ready for use.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA otherwise.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_check(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L139) · [ecjpake.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L133)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cce65f7b5042fa27).

- [`crypto\mbedtls_ecjpake_derive_secret`](../../docs/core_catalog/bindings/crypto.lm2#L16166)

  Derive the shared secret (TLS: Pre-Master Secret).

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_derive_secret(ctx := input_ctx; buf := input_buf; len := input_len; olen := input_olen; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L226) · [ecjpake.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L244)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ad51ba928285282e).

- [`crypto\mbedtls_ecjpake_free`](../../docs/core_catalog/bindings/crypto.lm2#L21198)

  This clears an ECJPAKE context and frees any embedded data structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L67) · [ecjpake.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1315a0a4fe99f3b5).

- [`crypto\mbedtls_ecjpake_init`](../../docs/core_catalog/bindings/crypto.lm2#L21204)

  Initialize an ECJPAKE context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L47) · [ecjpake.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_40be432d910d6286).

- [`crypto\mbedtls_ecjpake_read_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L16129)

  Read and process the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_read_round_one(ctx := input_ctx; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L513) · [ecjpake.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_60f7bcf8a97a18cc).

- [`crypto\mbedtls_ecjpake_read_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L16140)

  Read and process the second round message (TLS: contents of the Client/ServerKeyExchange).

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_read_round_two(ctx := input_ctx; buf := input_buf; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L563) · [ecjpake.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L209)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1d5c1fe616842e7a).

- [`crypto\mbedtls_ecjpake_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10175)

  Checkup routine

  **Результат:** 0 if successful, or 1 if a test failed

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L1050) · [ecjpake.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2402bc260724de9b).

- [`crypto\mbedtls_ecjpake_set_point_format`](../../docs/core_catalog/bindings/crypto.lm2#L16254)

  Set the point format for future reads and writes.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_ECP_BAD_INPUT_DATA if `point_format`
  is invalid.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_set_point_format(ctx := input_ctx; point_format := input_point_format)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L118) · [ecjpake.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d94633d6a1e7ae8).

- [`crypto\mbedtls_ecjpake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L16239)

  Set up an ECJPAKE context for use.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_setup(ctx := input_ctx; role := input_role; hash := input_hash; curve := input_curve; secret := input_secret; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.c:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ecjpake.c#L90) · [ecjpake.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L90)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_321a9859a2ea9f37).

- [`crypto\mbedtls_ecjpake_write_round_one`](../../docs/core_catalog/bindings/crypto.lm2#L16182)

  Generate and write the first round message (TLS: contents of the Client/ServerHello extension, excluding extension type and length bytes).

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_round_one(ctx := input_ctx; buf := input_buf; len := input_len; olen := input_olen; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L144) · [ecjpake.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L163)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56be17fd6a70e102).

- [`crypto\mbedtls_ecjpake_write_round_two`](../../docs/core_catalog/bindings/crypto.lm2#L16198)

  Generate and write the second round message (TLS: contents of the Client/ServerKeyExchange).

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_round_two(ctx := input_ctx; buf := input_buf; len := input_len; olen := input_olen; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L186) · [ecjpake.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e2122ea8d9dcd5b).

- [`crypto\mbedtls_ecjpake_write_shared_key`](../../docs/core_catalog/bindings/crypto.lm2#L16214)

  Write the shared key material to be passed to a Key Derivation Function as described in RFC8236.

  **Результат:** `0` if successful.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_ecjpake_write_shared_key(ctx := input_ctx; buf := input_buf; len := input_len; olen := input_olen; f_rng := input_f_rng; p_rng := input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [ecjpake.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L249) · [ecjpake.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ecjpake.h#L267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cdbea3bce1c7cafb).

- [`crypto\psa_crypto_driver_pake_get_cipher_suite`](../../docs/core_catalog/bindings/crypto.lm2#L11611)

  Get the cipher suite from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Cipher_suite hasn't been set yet.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_cipher_suite(inputs := input_inputs; cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1597) · [crypto_extra.h:1607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_250e4a16cb3a61cd).

- [`crypto\psa_crypto_driver_pake_get_password`](../../docs/core_catalog/bindings/crypto.lm2#L11561)

  Get the password from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Password hasn't been set yet.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_password(inputs := input_inputs; buffer := input_buffer; buffer_size := input_buffer_size; buffer_length := input_buffer_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1517) · [crypto_extra.h:1529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1529)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6c5bccd53e95bf1e).

- [`crypto\psa_crypto_driver_pake_get_password_len`](../../docs/core_catalog/bindings/crypto.lm2#L11517)

  Get the length of the password in bytes from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Password hasn't been set yet.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_password_len(inputs := input_inputs; password_len := input_password_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1503) · [crypto_extra.h:1513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1513)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b02202dc32d0e513).

- [`crypto\psa_crypto_driver_pake_get_peer`](../../docs/core_catalog/bindings/crypto.lm2#L11579)

  Get the peer id from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Peer id hasn't been set yet.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `peer_id` is too small.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_peer(inputs := input_inputs; peer_id := input_peer_id; peer_id_size := input_peer_id_size; peer_id_length := input_peer_id_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1579) · [crypto_extra.h:1593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2ce6bf81a75b545a).

- [`crypto\psa_crypto_driver_pake_get_peer_len`](../../docs/core_catalog/bindings/crypto.lm2#L11530)

  Get the length of the peer id in bytes from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  Peer id hasn't been set yet.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_peer_len(inputs := input_inputs; peer_len := input_peer_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1547) · [crypto_extra.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5a1d0cfd383b2367).

- [`crypto\psa_crypto_driver_pake_get_user`](../../docs/core_catalog/bindings/crypto.lm2#L11597)

  Get the user id from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  User id hasn't been set yet.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `user_id` is too small.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_user(inputs := input_inputs; user_id := input_user_id; user_id_size := input_user_id_size; user_id_len := input_user_id_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1561) · [crypto_extra.h:1575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1575)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8a6c1e5f38f601b).

- [`crypto\psa_crypto_driver_pake_get_user_len`](../../docs/core_catalog/bindings/crypto.lm2#L11543)

  Get the length of the user id in bytes from given inputs.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BAD_STATE
  User id hasn't been set yet.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_crypto_driver_pake_get_user_len(inputs := input_inputs; user_len := input_user_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1533) · [crypto_extra.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1543)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_913a88eb8a229daf).

- [`crypto\psa_pake_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21826)

  Abort a PAKE operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_abort(operation := input_operation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:2040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2040) · [crypto_extra.h:2064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2064)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5e4129c2824ff0fd).

- [`crypto\psa_pake_cipher_suite_init`](../../docs/core_catalog/bindings/crypto.lm2#L20737)

  Return an initial value for a PAKE cipher suite object.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cipher_suite_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_extra.h:1360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1360) · [crypto_extra.h:1362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1362)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_970423fe5d685bb7).

- [`crypto\psa_pake_cs_get_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L9715)

  Retrieve the PAKE algorithm from a PAKE cipher suite.

  **Результат:** The PAKE algorithm stored in the cipher suite structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_algorithm(cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1364) · [crypto_extra.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e5e8537444b41d8a).

- [`crypto\psa_pake_cs_get_bits`](../../docs/core_catalog/bindings/crypto.lm2#L9756)

  Retrieve the PAKE primitive bit-size from a PAKE cipher suite.

  **Результат:** The PAKE primitive bit-size stored in the cipher suite structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_bits(cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1424) · [crypto_extra.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46dffea4aaef01ae).

- [`crypto\psa_pake_cs_get_family`](../../docs/core_catalog/bindings/crypto.lm2#L9734)

  Retrieve the PAKE family from a PAKE cipher suite.

  **Результат:** The PAKE family stored in the cipher suite structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_family(cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1415) · [crypto_extra.h:1421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5364548c3e6cf9b2).

- [`crypto\psa_pake_cs_get_hash`](../../docs/core_catalog/bindings/crypto.lm2#L9723)

  Retrieve the hash algorithm from a PAKE cipher suite.

  **Результат:** The hash algorithm stored in the cipher suite structure. The return
  value is 0 if the PAKE is not parametrised by a hash algorithm or if
  the hash algorithm is not set.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_hash(cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1433) · [crypto_extra.h:1441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a81fdd8ed59c55ff).

- [`crypto\psa_pake_cs_get_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L9745)

  Retrieve the primitive from a PAKE cipher suite.

  **Результат:** The primitive stored in the cipher suite structure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_get_primitive(cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1390) · [crypto_extra.h:1396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1396)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_79f6013f45111d2a).

- [`crypto\psa_pake_cs_set_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L20132)

  Declare the PAKE algorithm for the cipher suite.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_algorithm(cipher_suite := input_cipher_suite; algorithm := input_algorithm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1373) · [crypto_extra.h:1387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e1f00fb039c7264).

- [`crypto\psa_pake_cs_set_hash`](../../docs/core_catalog/bindings/crypto.lm2#L20144)

  Declare the hash algorithm for a PAKE cipher suite.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_hash(cipher_suite := input_cipher_suite; hash := input_hash)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1444) · [crypto_extra.h:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1460)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_53064cbcb9371cc3).

- [`crypto\psa_pake_cs_set_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L20157)

  Declare the primitive for a PAKE cipher suite.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_cs_set_primitive(cipher_suite := input_cipher_suite; primitive := input_primitive)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1399) · [crypto_extra.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1412)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0a2fe01464bafbb).

- [`crypto\psa_pake_get_implicit_key`](../../docs/core_catalog/bindings/crypto.lm2#L20354)

  Get implicitly confirmed shared secret from a PAKE.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_KEY_DERIVATION_INPUT_SECRET is not compatible with the
  algorithm in the `output` key derivation operation.
  #PSA_ERROR_NOT_SUPPORTED
  Input from a PAKE is not supported by the algorithm in the `output`
  key derivation operation.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The PAKE operation state is not valid (it must be active, but beyond
  that validity is specific to the algorithm), or
  the library has not been previously initialized by psa_crypto_init(),
  or the state of `output` is not valid for
  the #PSA_KEY_DERIVATION_INPUT_SECRET step. This can happen if the
  step is out of order or the application has done this step already
  and it may not be repeated.
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_get_implicit_key(operation := input_operation; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1979) · [crypto_extra.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L2037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_159d563db859670a).

- [`crypto\psa_pake_input`](../../docs/core_catalog/bindings/crypto.lm2#L20301)

  Provide input for a step of a password-authenticated key exchange.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_SIGNATURE
  The verification fails for a #PSA_PAKE_STEP_ZK_PROOF input step.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, and fully set
  up, and this call must conform to the algorithm's requirements
  for ordering of input and output steps), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_input(operation := input_operation; step := input_step; input := input_input; input_length := input_input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1925) · [crypto_extra.h:1974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1974)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55489862d4d2ab4b).

- [`crypto\psa_pake_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20746)

  Return an initial value for a PAKE operation object.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_extra.h:1499](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1499) · [crypto_extra.h:1501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1501)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e09e97178e52f6a).

- [`crypto\psa_pake_output`](../../docs/core_catalog/bindings/crypto.lm2#L20330)

  Get output for a step of a password-authenticated key exchange.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `output` buffer is too small.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active, and fully set
  up, and this call must conform to the algorithm's requirements
  for ordering of input and output steps), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_output(operation := input_operation; step := input_step; output := input_output; output_size := input_output_size; output_length := input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1864) · [crypto_extra.h:1919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1919)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02507c020488d140).

- [`crypto\psa_pake_set_password_key`](../../docs/core_catalog/bindings/crypto.lm2#L20253)

  Set the password for a password-authenticated key exchange from key ID.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_DERIVE flag, or it does not
  permit the `operation`'s algorithm.
  #PSA_ERROR_INVALID_ARGUMENT
  The key type for `password` is not #PSA_KEY_TYPE_PASSWORD or
  #PSA_KEY_TYPE_PASSWORD_HASH, or `password` is not compatible with
  the `operation`'s cipher suite.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size of `password` is not supported with the
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must have been set up.), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_set_password_key(operation := input_operation; password := input_password)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1684) · [crypto_extra.h:1729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4b3f07897239a1ac).

- [`crypto\psa_pake_set_peer`](../../docs/core_catalog/bindings/crypto.lm2#L20204)

  Set the peer ID for a password-authenticated key exchange.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  The algorithm doesn't associate a second identity with the session.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  Calling psa_pake_set_peer() is invalid with the `operation`'s
  algorithm, the operation state is not valid, or the library has not
  been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_set_peer(operation := input_operation; peer_id := input_peer_id; peer_id_len := input_peer_id_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1777) · [crypto_extra.h:1819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1819)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12daeb2ce6ccc148).

- [`crypto\psa_pake_set_role`](../../docs/core_catalog/bindings/crypto.lm2#L20275)

  Set the application role for a password-authenticated key exchange.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The `role` is not a valid PAKE role in the `operation`’s algorithm.
  #PSA_ERROR_NOT_SUPPORTED
  The `role` for this algorithm is not supported or is not valid.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_set_role(operation := input_operation; role := input_role)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1823) · [crypto_extra.h:1861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1861)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c2e0d0a12fa5c4b3).

- [`crypto\psa_pake_set_user`](../../docs/core_catalog/bindings/crypto.lm2#L20226)

  Set the user ID for a password-authenticated key exchange.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  The value of `user_id` is not supported by the implementation.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_set_user(operation := input_operation; user_id := input_user_id; user_id_len := input_user_id_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1732) · [crypto_extra.h:1773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07474e6eaa736fb0).

- [`crypto\psa_pake_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20180)

  Set the session information for a password-authenticated key exchange.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_ARGUMENT
  The algorithm in `cipher_suite` is not a PAKE algorithm, or the
  PAKE primitive in `cipher_suite` is not compatible with the
  PAKE algorithm, or the hash algorithm in `cipher_suite` is invalid
  or not compatible with the PAKE algorithm and primitive.
  #PSA_ERROR_NOT_SUPPORTED
  The algorithm in `cipher_suite` is not a supported PAKE algorithm,
  or the PAKE primitive in `cipher_suite` is not supported or not
  compatible with the PAKE algorithm, or the hash algorithm in
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid, or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_pake_setup(operation := input_operation; cipher_suite := input_cipher_suite)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_extra.h:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1611) · [crypto_extra.h:1681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L1681)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_40c870e34674e78a).

### PKCS и PBKDF2

Эти семейства получают ключевой материал по параметрам соответствующего формата и функции получения ключа.

| Аргументы | Назначение и применение |
| --- | --- |
| `password`, `plen`, `pwd`, `pwdlen`, `salt`, `saltlen`, `slen` | Пароль и `salt` с длинами в байтах используются PBKDF2 или PKCS derivation. |
| `iterations`, `iteration_count`, `key_length`, `id` | `iterations` задаёт число повторов, `key_length` — длину результата в байтах; PKCS#12 `id` выбирает derivation key, IV или MAC. |
| `ctx`, `mbedtls_md`, `md_type`, `md_alg`, `cipher_alg`, `cipher_type`, `mode` | Описание hash/cipher и `mode` выбирает алгоритмы PKCS/PBKDF; `ctx` хранит HMAC context там, где его требует функция. |
| `oid`, `pbe_params`, `data`, `datalen`, `len`, `output`, `output_size`, `output_len` | PBE получает параметры алгоритма и входные байты; `output` имеет заданную ёмкость, `output_len` принимает записанную длину. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\mbedtls_oid_get_pkcs12_pbe_alg`](../../docs/core_catalog/bindings/crypto.lm2#L10499)

  Translate PKCS#12 PBE algorithm OID into md_type and cipher_type

  **Результат:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pkcs12_pbe_alg(oid := input_oid; md_alg := input_md_alg; cipher_alg := input_cipher_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [oid.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L708) · [oid.h:718](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L718)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ae643aac34f909e).

- [`crypto\mbedtls_pkcs12_derivation`](../../docs/core_catalog/bindings/crypto.lm2#L12210)

  The PKCS#12 derivation function uses a password and a salt to produce pseudo-random bits for a particular "purpose".

  **Результат:** 0 if successful, or a MD, BIGNUM type error.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_derivation(data := input_data; datalen := input_datalen; pwd := input_pwd; pwdlen := input_pwdlen; salt := input_salt; saltlen := input_saltlen; mbedtls_md := input_mbedtls_md; id := input_id; iterations := input_iterations)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs12.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L150) · [pkcs12.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L177)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac5eef8187b9d5a4).

- [`crypto\mbedtls_pkcs12_pbe`](../../docs/core_catalog/bindings/crypto.lm2#L14409)

  PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls_md-based PBE's

  **Результат:** 0 if successful, or a MBEDTLS_ERR_XXX code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_pbe(pbe_params := input_pbe_params; mode := input_mode; cipher_type := input_cipher_type; md_type := input_md_type; pwd := input_pwd; pwdlen := input_pwdlen; data := input_data; len := input_len; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs12.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L44) · [pkcs12.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L89)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_056a5db5b155f26b).

- [`crypto\mbedtls_pkcs12_pbe_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14444)

  PKCS12 Password Based function (encryption / decryption) for cipher-based and mbedtls_md-based PBE's

  **Результат:** 0 if successful, or a MBEDTLS_ERR_XXX code

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs12_pbe_ext(pbe_params := input_pbe_params; mode := input_mode; cipher_type := input_cipher_type; md_type := input_md_type; pwd := input_pwd; pwdlen := input_pwdlen; data := input_data; len := input_len; output := input_output; output_size := input_output_size; output_len := input_output_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs12.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L99) · [pkcs12.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs12.h#L139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97cea0fe14aa1a62).

- [`crypto\mbedtls_pkcs5_pbes2`](../../docs/core_catalog/bindings/crypto.lm2#L10469)

  PKCS#5 PBES2 function

  **Результат:** 0 on success, or a MBEDTLS_ERR_XXX code if verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbes2(pbe_params := input_pbe_params; mode := input_mode; pwd := input_pwd; pwdlen := input_pwdlen; data := input_data; datalen := input_datalen; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs5.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L44) · [pkcs5.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd2377128106d3ce).

- [`crypto\mbedtls_pkcs5_pbes2_ext`](../../docs/core_catalog/bindings/crypto.lm2#L10443)

  PKCS#5 PBES2 function

  **Результат:** 0 on success, or a MBEDTLS_ERR_XXX code if parsing or decryption fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbes2_ext(pbe_params := input_pbe_params; mode := input_mode; pwd := input_pwd; pwdlen := input_pwdlen; data := input_data; datalen := input_datalen; output := input_output; output_size := input_output_size; output_len := input_output_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs5.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L92) · [pkcs5.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cfa6c3900830c5d0).

- [`crypto\mbedtls_pkcs5_pbkdf2_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L17351)

  PKCS#5 PBKDF2 using HMAC

  **Результат:** 0 on success, or a MBEDTLS_ERR_XXX code if verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbkdf2_hmac(ctx := input_ctx; password := input_password; plen := input_plen; salt := input_salt; slen := input_slen; iteration_count := input_iteration_count; key_length := input_key_length; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L157) · [pkcs5.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L173)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_836d1228004f2c9f).

- [`crypto\mbedtls_pkcs5_pbkdf2_hmac_ext`](../../docs/core_catalog/bindings/crypto.lm2#L12981)

  PKCS#5 PBKDF2 using HMAC without using the HMAC context

  **Результат:** 0 on success, or a MBEDTLS_ERR_XXX code if verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_pbkdf2_hmac_ext(md_type := input_md_type; password := input_password; plen := input_plen; salt := input_salt; slen := input_slen; iteration_count := input_iteration_count; key_length := input_key_length; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs5.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L135) · [pkcs5.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec42a76d411adce3).

- [`crypto\mbedtls_pkcs5_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10231)

  Checkup routine

  **Результат:** 0 if successful, or 1 if the test failed

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_pkcs5_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [pkcs5.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L185) · [pkcs5.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pkcs5.h#L190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b472d17fc095f685).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
