# Проверка подлинности сообщений

Проверка подлинности сообщений — библиотеки libsodium, Mbed TLS и Monocypher.

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `crypto`.

MAC — проверяемый код подлинности сообщения, вычисленный с секретным ключом. Одна сторона получает код, другая проверяет его для тех же данных. Для большого сообщения используют последовательность init, update и final; verify выполняет проверку готового кода.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| libsodium | [Справка](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L1744) | Аутентифицированное шифрование, хеширование и защищённая память. |
| Mbed TLS | [Справка](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L8992) | TLS, X.509 и криптографические операции с явным временем жизни контекстов и выбором возможностей при сборке. |
| Monocypher | [Справка](../../docs/core_catalog/bindings/systems_monocypher.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/crypto.lm2#L23393) | Шифрование, хеширование, обмен ключами и цифровые подписи. |

<a id="purpose-mac"></a>
## Проверка подлинности сообщений

### Общий MAC-контекст

Контекст удерживает алгоритм и ключ между последовательными частями сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `ctx`, `operation`, `cipher_info`, `alg` | Context/`operation` хранит вычисление `mac`; `cipher_info` или PSA `alg` выбирает схему. |
| `k`, `key`, `key_len`, `keylen`, `keybits` | `key` задаёт секрет `mac`; длины в байтах относятся к байтам ключа, `keybits` — к числу битов. В PSA `key` является ID ключа. |
| `in`, `inlen`, `input`, `in_len`, `ilen`, `input_length` | Входные байты сообщения и их длина; update добавляет очередную часть. |
| `out`, `h`, `output`, `output_len`, `mac`, `mac_size`, `mac_length` | Compute/final пишет `mac`; verify читает ожидаемый `mac`. `mac_size` — ёмкость, `mac_length` — фактическая либо проверяемая длина по форме вызова. |
| `iv`, `iv_len`, `ad`, `ad_len`, `olen`, `tag_len` | Cipher_auth encrypt/decrypt получает `iv` и дополнительные аутентифицируемые данные; `output` принимает преобразованные байты вместе с tag выбранной длины. |
| `verbose` | Ненулевое значение включает вывод результатов самопроверки. |

- [`crypto\crypto_auth`](../../docs/core_catalog/bindings/crypto.lm2#L3666)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L29)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c0ba52ce84984f2c).

- [`crypto\crypto_auth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6391)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_26e022e0ce201d66).

- [`crypto\crypto_auth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6441)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f957b926af37c02a).

- [`crypto\crypto_auth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1938)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e85cab647dfbc680).

- [`crypto\crypto_auth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6060)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4bb59685766adba9).

- [`crypto\crypto_auth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2475)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7f6a07b9818f271c).

- [`crypto\mbedtls_aes_cmac_prf_128`](../../docs/core_catalog/bindings/crypto.lm2#L12103)

  This function implements the AES-CMAC-PRF-128 pseudorandom function, as defined in RFC-4615: The Advanced Encryption Standard-Cipher-based Message Authentication Code-Pseudo-Random Function-128 (AES-CMAC-PRF-128) Algorithm for the Internet Key Exchange Protocol (IKE).

  **Результат:** `0` on success.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_aes_cmac_prf_128(key := input_key; key_len := input_key_len; input := input_input; in_len := input_in_len; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.c:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cmac.c#L384) · [cmac.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L203)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ac0e16b86dc86be).

- [`crypto\mbedtls_cipher_auth_decrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15159)

  The authenticated encryption (AEAD/NIST_KW) function.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  #MBEDTLS_ERR_CIPHER_AUTH_FAILED if data is not authentic.
  A cipher-specific error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_decrypt_ext(ctx := input_ctx; iv := input_iv; iv_len := input_iv_len; ad := input_ad; ad_len := input_ad_len; input := input_input; ilen := input_ilen; output := input_output; output_len := input_output_len; olen := input_olen; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.c:1662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1662) · [cipher.h:1190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b2f92cea7a075354).

- [`crypto\mbedtls_cipher_auth_encrypt_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15187)

  The authenticated encryption (AEAD/NIST_KW) function.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA on
  parameter-verification failure.
  A cipher-specific error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_auth_encrypt_ext(ctx := input_ctx; iv := input_iv; iv_len := input_iv_len; ad := input_ad; ad_len := input_ad_len; input := input_input; ilen := input_ilen; output := input_output; output_len := input_output_len; olen := input_olen; tag_len := input_tag_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cipher.c:1611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/cipher.c#L1611) · [cipher.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cipher.h#L1139)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2568bde1fa3abe31).

- [`crypto\mbedtls_cipher_cmac`](../../docs/core_catalog/bindings/crypto.lm2#L10649)

  This function calculates the full generic CMAC on the input buffer with the provided key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac(cipher_info := input_cipher_info; key := input_key; keylen := input_keylen; input := input_input; ilen := input_ilen; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L170) · [cmac.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L197)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d2e7a726cbf5b01).

- [`crypto\mbedtls_cipher_cmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L15355)

  This function finishes an ongoing CMAC operation, and writes the result to the output buffer.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_finish(ctx := input_ctx; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L133) · [cmac.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c189ed6174dc8454).

- [`crypto\mbedtls_cipher_cmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L21029)

  This function starts a new CMAC operation with the same key as the previous one.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_reset(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L152) · [cmac.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L168)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f06f5bab4ac9b320).

- [`crypto\mbedtls_cipher_cmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L15276)

  This function starts a new CMAC computation by setting the CMAC key, and preparing to authenticate the input data. It must be called with an initialized cipher context.

  **Результат:** `0` on success.
  A cipher-specific error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_starts(ctx := input_ctx; key := input_key; keybits := input_keybits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L75) · [cmac.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L105)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9eb517507d8b4c2a).

- [`crypto\mbedtls_cipher_cmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L15240)

  This function feeds an input buffer into an ongoing CMAC computation.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA
  if parameter verification fails.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cipher_cmac_update(ctx := input_ctx; input := input_input; ilen := input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L108) · [cmac.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L130)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_527e85bc2a9c7fe6).

- [`crypto\mbedtls_cmac_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10154)

  The CMAC checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_cmac_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [cmac.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L226) · [cmac.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/cmac.h#L239)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf99d7e45cabf378).

- [`crypto\psa_mac_abort`](../../docs/core_catalog/bindings/crypto.lm2#L21812)

  Abort a MAC operation.

  **Результат:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Фрагмент исходного примера:**

  ```c
      PSA_CHECK(psa_mac_update(&op, msg2_part2, sizeof(msg2_part2)));
      PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
      print_buf("msg2", out, out_len);

  exit:
      psa_mac_abort(&op);   // needed on error, harmless on success
      psa_destroy_key(key);
      mbedtls_platform_zeroize(out, sizeof(out));

      return status;
  }

  int main(void)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:1561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1561) · [crypto.h:1586](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1586)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f82cf22b2ca924a1).

- [`crypto\psa_mac_compute`](../../docs/core_catalog/bindings/crypto.lm2#L13281)

  Calculate the MAC (message authentication code) of a message.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_BUFFER_TOO_SMALL
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The key could not be retrieved from storage.
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_mac_compute(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; mac := input_mac; mac_size := input_mac_size; mac_length := input_mac_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1184) · [crypto.h:1226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1226)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d47e92e105ed2d4).

- [`crypto\psa_mac_operation_init`](../../docs/core_catalog/bindings/crypto.lm2#L20728)

  Return an initial value for a MAC operation object.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_mac_operation_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto.h:1311](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1311) · [crypto.h:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_36314240f19bb551).

- [`crypto\psa_mac_update`](../../docs/core_catalog/bindings/crypto.lm2#L20029)

  Add a message fragment to a multipart MAC operation.

  **Результат:** #PSA_SUCCESS
  Success.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be active), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Фрагмент исходного примера:**

  ```c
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
  PSA_CHECK(psa_mac_update(&op, msg2_part1, sizeof(msg2_part1)));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [crypto.h:1439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1439) · [crypto.h:1465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1593997f40b2bd65).

- [`crypto\psa_mac_verify`](../../docs/core_catalog/bindings/crypto.lm2#L13435)

  Calculate the MAC of a message and compare it with a reference value.

  **Результат:** #PSA_SUCCESS
  The expected MAC is identical to the actual MAC of the input.
  #PSA_ERROR_INVALID_SIGNATURE
  The MAC of the message was calculated successfully, but it
  differs from the expected value.
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE
  The key could not be retrieved from storage.
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_mac_verify(key := input_key; alg := input_alg; input := input_input; input_length := input_input_length; mac := input_mac; mac_length := input_mac_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1234) · [crypto.h:1267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1267)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c03a37f58005a0d3).

- [`crypto\psa_mac_verify_finish`](../../docs/core_catalog/bindings/crypto.lm2#L20050)

  Finish the calculation of the MAC of a message and compare it with an expected value.

  **Результат:** #PSA_SUCCESS
  The expected MAC is identical to the actual MAC of the message.
  #PSA_ERROR_INVALID_SIGNATURE
  The MAC of the message was calculated successfully, but it
  differs from the expected MAC.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be an active mac verify
  operation), or the library has not been previously initialized
  by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_mac_verify_finish(operation := input_operation; mac := input_mac; mac_length := input_mac_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1519) · [crypto.h:1557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1557)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_20e39c52d33234c2).

- [`crypto\psa_mac_verify_setup`](../../docs/core_catalog/bindings/crypto.lm2#L20093)

  Set up a multipart MAC verification operation.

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
  #PSA_ERROR_STORAGE_FAILURE
  The key could not be retrieved from storage.
  #PSA_ERROR_BAD_STATE
  The operation state is not valid (it must be inactive), or
  the library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\psa_mac_verify_setup(operation := input_operation; key := input_key; alg := input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto.h:1377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1377) · [crypto.h:1435](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L1435)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b0252a0d38180575).

### HMAC

HMAC связывает ключ с выбранной хеш-функцией и поддерживает однократное или потоковое вычисление.

| Аргументы | Назначение и применение |
| --- | --- |
| `state`, `ctx`, `md_info` | HMAC `state` сохраняется между init/starts, update и final/finish; `md_info` выбирает hash. HMAC-DRBG использует отдельный тип `ctx` для генерации. |
| `k`, `key`, `keylen`, `in`, `inlen`, `input`, `ilen` | HMAC получает ключ и байты сообщения с длинами; keygen заполняет ключ. |
| `out`, `h`, `output`, `out_len`, `output_len` | HMAC final пишет MAC, verify читает `h`. DRBG random пишет запрошенное число случайных байтов в `output`. |
| `f_entropy`, `p_entropy`, `p_rng`, `additional`, `add_len`, `custom`, `len`, `data`, `data_len` | DRBG получает entropy callback с состоянием, необязательные дополнительные данные, буферы персонализации и seed. |
| `resistance`, `interval`, `path`, `verbose` | Prediction `resistance` выбирает reseed перед генерацией; `interval` — число запросов до reseed. `path` выбирает файл seed, `verbose` включает вывод результатов самопроверки. |
| `oid`, `md_hmac` | `oid` — входной ASN.1 OID HMAC; `md_hmac` получает идентификатор соответствующего алгоритма хеширования. |

- [`crypto\crypto_auth_hmacsha256`](../../docs/core_catalog/bindings/crypto.lm2#L3674)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_15608a5ff450979b).

- [`crypto\crypto_auth_hmacsha256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6396)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bb479689fe7f751f).

- [`crypto\crypto_auth_hmacsha256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5152)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_final(state := input_state; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8eefc3d4e6e8e138).

- [`crypto\crypto_auth_hmacsha256_init`](../../docs/core_catalog/bindings/crypto.lm2#L5126)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_init(state := input_state; key := input_key; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha256.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c57e05a076ff78e).

- [`crypto\crypto_auth_hmacsha256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6401)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0e083b2c7e1c12b4).

- [`crypto\crypto_auth_hmacsha256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1947)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha256.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_af1b42114e9ab769).

- [`crypto\crypto_auth_hmacsha256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6406)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96b912fbd8710d7d).

- [`crypto\crypto_auth_hmacsha256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5140)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_update(state := input_state; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha256.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_af8d29ede30e8ba5).

- [`crypto\crypto_auth_hmacsha256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2451)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha256_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha256.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d46596dc5f5c23c9).

- [`crypto\crypto_auth_hmacsha512`](../../docs/core_catalog/bindings/crypto.lm2#L3682)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_194eab06bed6c0fb).

- [`crypto\crypto_auth_hmacsha512256`](../../docs/core_catalog/bindings/crypto.lm2#L3690)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512256.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_154adb4b3bae77f3).

- [`crypto\crypto_auth_hmacsha512256_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6411)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha512256.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_91dbbb81c5de9ef4).

- [`crypto\crypto_auth_hmacsha512256_final`](../../docs/core_catalog/bindings/crypto.lm2#L5192)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_final(state := input_state; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512256.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d4274a469239859c).

- [`crypto\crypto_auth_hmacsha512256_init`](../../docs/core_catalog/bindings/crypto.lm2#L5166)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_init(state := input_state; key := input_key; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512256.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_8eaaff07c0867f23).

- [`crypto\crypto_auth_hmacsha512256_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6416)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha512256.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_035a9201a5bde98b).

- [`crypto\crypto_auth_hmacsha512256_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1956)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512256.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0b8db7c5fdf895ec).

- [`crypto\crypto_auth_hmacsha512256_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6421)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha512256.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_24b60472dcd94627).

- [`crypto\crypto_auth_hmacsha512256_update`](../../docs/core_catalog/bindings/crypto.lm2#L5180)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_update(state := input_state; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512256.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6d401919d355cdf1).

- [`crypto\crypto_auth_hmacsha512256_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2459)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512256_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512256.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512256.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ec45865cab411620).

- [`crypto\crypto_auth_hmacsha512_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L6426)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha512.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L17)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a8f4657e08dbc7f9).

- [`crypto\crypto_auth_hmacsha512_final`](../../docs/core_catalog/bindings/crypto.lm2#L5232)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_final(state := input_state; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L57)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a896eb390c4b60af).

- [`crypto\crypto_auth_hmacsha512_init`](../../docs/core_catalog/bindings/crypto.lm2#L5206)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_init(state := input_state; key := input_key; keylen := input_keylen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f4e15ae7dbe53b0c).

- [`crypto\crypto_auth_hmacsha512_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L6431)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha512.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L21)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_710cae41e80c3892).

- [`crypto\crypto_auth_hmacsha512_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L1965)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L61)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0cf75ed2c27946a2).

- [`crypto\crypto_auth_hmacsha512_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L6436)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_auth_hmacsha512.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f57a9f719c7bf6bb).

- [`crypto\crypto_auth_hmacsha512_update`](../../docs/core_catalog/bindings/crypto.lm2#L5220)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_update(state := input_state; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L52)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ccfb3e0fc234ed0f).

- [`crypto\crypto_auth_hmacsha512_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2467)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_auth_hmacsha512_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_auth_hmacsha512.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_auth_hmacsha512.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5854a33ab64cf428).

- [`crypto\mbedtls_hmac_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L21318)

  This function resets HMAC_DRBG context to the state immediately after initial call of mbedtls_hmac_drbg_init().

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.h:380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L380) · [hmac_drbg.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_642521a4a248e004).

- [`crypto\mbedtls_hmac_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L21324)

  HMAC_DRBG context initialization.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L30) · [hmac_drbg.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9acee963d3abc690).

- [`crypto\mbedtls_hmac_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L13861)

  out_len > #MBEDTLS_HMAC_DRBG_MAX_REQUEST.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy source failed.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG if

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random(p_rng := input_p_rng; output := input_output; out_len := input_out_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L379) · [hmac_drbg.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L365)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11ee9e8f76f7bb68).

- [`crypto\mbedtls_hmac_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13932)

  This function updates an HMAC_DRBG instance with additional data and uses it to generate random data.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy source failed.
  #MBEDTLS_ERR_HMAC_DRBG_REQUEST_TOO_BIG if
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG if

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_random_with_add(p_rng := input_p_rng; output := input_output; output_len := input_output_len; additional := input_additional; add_len := input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L302) · [hmac_drbg.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L315)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7b10f9e2222587a8).

- [`crypto\mbedtls_hmac_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17077)

  This function reseeds the HMAC_DRBG context, that is extracts data from the entropy source.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if a call to the entropy function failed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_reseed(ctx := input_ctx; additional := input_additional; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L207) · [hmac_drbg.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L288)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6672c5538fe5ed9a).

- [`crypto\mbedtls_hmac_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L17022)

  p_entropy context, the buffer to fill, and the length of the buffer. f_entropy is always called with a length that is less than or equal to the entropy length.

  **Результат:** `0` if successful.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` is
  invalid.
  #MBEDTLS_ERR_MD_ALLOC_FAILED if there was not enough
  memory to allocate context data.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED
  if the call to `f_entropy` failed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed(ctx := input_ctx; md_info := input_md_info; f_entropy := input_f_entropy; p_entropy := input_p_entropy; custom := input_custom; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L216) · [hmac_drbg.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L159)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52d7173a2eee6814).

- [`crypto\mbedtls_hmac_drbg_seed_buf`](../../docs/core_catalog/bindings/crypto.lm2#L17041)

  Simplified HMAC_DRBG initialisation (for use with deterministic ECDSA)

  **Результат:** `0` if successful. or
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA if `md_info` is
  invalid.
  #MBEDTLS_ERR_MD_ALLOC_FAILED if there was not enough
  memory to allocate context data.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_seed_buf(ctx := input_ctx; md_info := input_md_info; data := input_data; data_len := input_data_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L94) · [hmac_drbg.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_622c34d0b93c5147).

- [`crypto\mbedtls_hmac_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10196)

  The HMAC_DRBG Checkup routine.

  **Результат:** `0` if successful.
  `1` if the test failed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.h:421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L421) · [hmac_drbg.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L427)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3d7c399fec9194fc).

- [`crypto\mbedtls_hmac_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L17112)

  This function sets the amount of entropy grabbed on each seed or reseed.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_entropy_len(ctx := input_ctx; len := input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L286) · [hmac_drbg.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L241)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02abfda5a54db2d6).

- [`crypto\mbedtls_hmac_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17100)

  This function turns prediction resistance on or off. The default value is off.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_prediction_resistance(ctx := input_ctx; resistance := input_resistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L277) · [hmac_drbg.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf65ad5013bf240c).

- [`crypto\mbedtls_hmac_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17089)

  Set the reseed interval.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_set_reseed_interval(ctx := input_ctx; interval := input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L294) · [hmac_drbg.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c89cea180accd91d).

- [`crypto\mbedtls_hmac_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17058)

  This function updates the state of the HMAC_DRBG context.

  **Результат:** `0` on success, or an error from the underlying
  hash calculation.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update(ctx := input_ctx; additional := input_additional; add_len := input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.c:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/hmac_drbg.c#L40) · [hmac_drbg.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a3bc0eac37987444).

- [`crypto\mbedtls_hmac_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L16985)

  This function reads and updates a seed file. The seed is added to this instance.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED on
  reseed failure.
  #MBEDTLS_ERR_HMAC_DRBG_INPUT_TOO_BIG if the existing
  seed file is too large.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_update_seed_file(ctx := input_ctx; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.h:402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L402) · [hmac_drbg.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_85b8bc38cef8c5fa).

- [`crypto\mbedtls_hmac_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L16994)

  This function writes a seed file.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_HMAC_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_HMAC_DRBG_ENTROPY_SOURCE_FAILED on reseed
  failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_hmac_drbg_write_seed_file(ctx := input_ctx; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [hmac_drbg.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L389) · [hmac_drbg.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/hmac_drbg.h#L400)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f65459252632033).

- [`crypto\mbedtls_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L11060)

  This function calculates the full generic HMAC on the input buffer with the provided key.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_md_hmac(md_info := input_md_info; key := input_key; keylen := input_keylen; input := input_input; ilen := input_ilen; output := input_output)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [md.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L495) · [md.h:518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L518)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e22a7d0ca1d07b0).

- [`crypto\mbedtls_md_hmac_finish`](../../docs/core_catalog/bindings/crypto.lm2#L17373)

  This function finishes the HMAC operation, and writes the result to the output buffer.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Фрагмент исходного примера:**

  ```c
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [md.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L456) · [md.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9ee75deb1aa92996).

- [`crypto\mbedtls_md_hmac_reset`](../../docs/core_catalog/bindings/crypto.lm2#L21395)

  This function prepares to authenticate a new message with the same key as the previous HMAC operation.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Фрагмент исходного примера:**

  ```c
      CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg1", out, mbedtls_md_get_size(info));

      /* compute HMAC(key, msg2_part1 | msg2_part2) */
      CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
      CHK(mbedtls_md_hmac_update(&ctx, msg2_part2, sizeof(msg2_part2)));
      CHK(mbedtls_md_hmac_finish(&ctx, out));
      print_buf("msg2", out, mbedtls_md_get_size(info));

  exit:
      mbedtls_md_free(&ctx);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [md.h:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L477) · [md.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dd67acf25fc10d3).

- [`crypto\mbedtls_md_hmac_starts`](../../docs/core_catalog/bindings/crypto.lm2#L17325)

  This function sets the HMAC key and prepares to authenticate a new message.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Фрагмент исходного примера:**

  ```c

  /* prepare context and load key */
  // the last argument to setup is 1 to enable HMAC (not just hashing)
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [md.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L411) · [md.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f11d89508e881d6d).

- [`crypto\mbedtls_md_hmac_update`](../../docs/core_catalog/bindings/crypto.lm2#L17301)

  This function feeds an input buffer into an ongoing HMAC computation.

  **Результат:** `0` on success.
  #MBEDTLS_ERR_MD_BAD_INPUT_DATA on parameter-verification
  failure.

  **Фрагмент исходного примера:**

  ```c
  const mbedtls_md_info_t *info = mbedtls_md_info_from_type(alg);
  CHK(mbedtls_md_setup(&ctx, info, 1));
  CHK(mbedtls_md_hmac_starts(&ctx, key_bytes, sizeof(key_bytes)));

  /* compute HMAC(key, msg1_part1 | msg1_part2) */
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part1, sizeof(msg1_part1)));
  CHK(mbedtls_md_hmac_update(&ctx, msg1_part2, sizeof(msg1_part2)));
  CHK(mbedtls_md_hmac_finish(&ctx, out));
  print_buf("msg1", out, mbedtls_md_get_size(info));

  /* compute HMAC(key, msg2_part1 | msg2_part2) */
  CHK(mbedtls_md_hmac_reset(&ctx));     // prepare for new operation
  CHK(mbedtls_md_hmac_update(&ctx, msg2_part1, sizeof(msg2_part1)));
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  Источник: [md.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L433) · [md.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/md.h#L453)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_38720656d901e7d3).

- [`crypto\mbedtls_oid_get_md_hmac`](../../docs/core_catalog/bindings/crypto.lm2#L10565)

  Translate hmac algorithm OID into md_type

  **Результат:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_hmac(oid := input_oid; md_hmac := input_md_hmac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [oid.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L643) · [oid.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L651)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c070e91e68a2af3b).

### Poly1305 и одноразовые коды

Создание кода и его проверка используют ключ и точную последовательность байтов сообщения.

| Аргументы | Назначение и применение |
| --- | --- |
| `k`, `key` | Poly1305 получает 32-байтовый одноразовый ключ; один такой ключ относится к одному сообщению. |
| `in`, `inlen`, `message`, `message_size`, `input`, `ilen` | Байты сообщения и их длина; update добавляет очередную часть того же сообщения. |
| `out`, `h`, `mac` | Результат Poly1305 — 16 байтов. Final/finish пишет `mac`, verify читает ожидаемый `h`. |
| `state`, `ctx`, `verbose` | Состояние хранит обработанные части до завершения; `verbose` включает вывод результатов самопроверки. |

- [`crypto\crypto_onetimeauth`](../../docs/core_catalog/bindings/crypto.lm2#L3698)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3e0a08d902c238b9).

- [`crypto\crypto_onetimeauth_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7095)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0a742400fb68cc48).

- [`crypto\crypto_onetimeauth_final`](../../docs/core_catalog/bindings/crypto.lm2#L5613)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_final(state := input_state; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_32d7ceed00ce6a7d).

- [`crypto\crypto_onetimeauth_init`](../../docs/core_catalog/bindings/crypto.lm2#L5587)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_init(state := input_state; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L44)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_d6461aa8bc98b8aa).

- [`crypto\crypto_onetimeauth_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7100)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L27)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_31b504a35716f19b).

- [`crypto\crypto_onetimeauth_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2055)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L58)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_70e827b411095391).

- [`crypto\crypto_onetimeauth_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L3706)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305(out := input_out; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth_poly1305.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_6fba656353272e5c).

- [`crypto\crypto_onetimeauth_poly1305_bytes`](../../docs/core_catalog/bindings/crypto.lm2#L7105)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_bytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth_poly1305.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L28)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_3ac714b5a1391fe1).

- [`crypto\crypto_onetimeauth_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L5575)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_final(state := input_state; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth_poly1305.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L60)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5a32bbdb92e5f34a).

- [`crypto\crypto_onetimeauth_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L5549)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_init(state := input_state; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth_poly1305.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_33704822936188a7).

- [`crypto\crypto_onetimeauth_poly1305_keybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7110)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth_poly1305.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_46921b4e2afd74a5).

- [`crypto\crypto_onetimeauth_poly1305_keygen`](../../docs/core_catalog/bindings/crypto.lm2#L2064)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_keygen(k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth_poly1305.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L65)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_25cf44e617415305).

- [`crypto\crypto_onetimeauth_poly1305_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7115)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth_poly1305.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L24)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_9a10a8278da76c41).

- [`crypto\crypto_onetimeauth_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L5563)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_update(state := input_state; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth_poly1305.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L54)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_a68eb2f1f134d535).

- [`crypto\crypto_onetimeauth_poly1305_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2483)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_poly1305_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth_poly1305.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth_poly1305.h#L42)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_55b5aa61e2facc05).

- [`crypto\crypto_onetimeauth_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6095)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L31)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96d99ddd863829df).

- [`crypto\crypto_onetimeauth_statebytes`](../../docs/core_catalog/bindings/crypto.lm2#L7120)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_statebytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [crypto_onetimeauth.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L19)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7552414123145dd1).

- [`crypto\crypto_onetimeauth_update`](../../docs/core_catalog/bindings/crypto.lm2#L5601)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_update(state := input_state; in := input_in; inlen := input_inlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L48)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_19ad26f4909f76bb).

- [`crypto\crypto_onetimeauth_verify`](../../docs/core_catalog/bindings/crypto.lm2#L2491)

  **Форма вызова:**

  ```lm2
  crypto\libsodium\crypto_onetimeauth_verify(h := input_h; in := input_in; inlen := input_inlen; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [crypto_onetimeauth.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_onetimeauth.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0d7a4634071b7538).

- [`crypto\crypto_poly1305`](../../docs/core_catalog/bindings/crypto.lm2#L23509)

  Poly 1305 ---------

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_poly1305(mac := input_mac; message := input_message; message_size := input_message_size; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.h:276](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L276) · [monocypher.h:284](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L284)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_e42d998e7a39d1a6).

- [`crypto\crypto_poly1305_final`](../../docs/core_catalog/bindings/crypto.lm2#L23939)

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_poly1305_final(ctx := input_ctx; mac := input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.h:302](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L302)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_3d051ae3f26dc6ff).

- [`crypto\crypto_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L23928)

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_poly1305_init(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.h:299](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L299)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_b62de33bdd3f09f5).

- [`crypto\crypto_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L23917)

  **Форма вызова:**

  ```lm2
  crypto\monocypher\crypto_poly1305_update(ctx := input_ctx; message := input_message; message_size := input_message_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [monocypher.h:300](https://github.com/LoupVaillant/Monocypher/blob/ab2b16dd619ad5f6979a4fbe69cfa324a6fcc35f/src/monocypher.h#L300)

  [Полная справка](../../docs/core_catalog/bindings/help/systems_monocypher.md#method-capi_1d5b01688ef6eb2c).

- [`crypto\mbedtls_poly1305_finish`](../../docs/core_catalog/bindings/crypto.lm2#L18370)

  This function generates the Poly1305 Message Authentication Code (MAC).

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_finish(ctx := input_ctx; mac := input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L116) · [poly1305.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eef6f051b9d161c1).

- [`crypto\mbedtls_poly1305_free`](../../docs/core_catalog/bindings/crypto.lm2#L21562)

  This function releases and clears the specified Poly1305 context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_free(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L68) · [poly1305.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L76)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c40006b117257cf).

- [`crypto\mbedtls_poly1305_init`](../../docs/core_catalog/bindings/crypto.lm2#L21568)

  This function initializes the specified Poly1305 context.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_init(ctx := input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L51) · [poly1305.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16f372a2e768825b).

- [`crypto\mbedtls_poly1305_mac`](../../docs/core_catalog/bindings/crypto.lm2#L12000)

  This function calculates the Poly1305 MAC of the input buffer with the provided key.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_mac(key := input_key; input := input_input; ilen := input_ilen; mac := input_mac)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L131) · [poly1305.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L149)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d2b29457685d772b).

- [`crypto\mbedtls_poly1305_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10238)

  The Poly1305 checkup routine.

  **Результат:** `0` on success.
  `1` on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_self_test(verbose := input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L155) · [poly1305.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L161)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0595337b25e050f6).

- [`crypto\mbedtls_poly1305_starts`](../../docs/core_catalog/bindings/crypto.lm2#L18337)

  This function sets the one-time authentication key.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_starts(ctx := input_ctx; key := input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L78) · [poly1305.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L91)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ebfd5a517c50cc22).

- [`crypto\mbedtls_poly1305_update`](../../docs/core_catalog/bindings/crypto.lm2#L18354)

  This functions feeds an input buffer into an ongoing Poly1305 computation.

  **Результат:** `0` on success.
  A negative error code on failure.

  **Форма вызова:**

  ```lm2
  crypto\mbedtls\mbedtls_poly1305_update(ctx := input_ctx; input := input_input; ilen := input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [poly1305.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L94) · [poly1305.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/poly1305.h#L112)

  [Полная справка](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90682d3302d605bb).

[Все группы операторов](../operators.ru.md) · [Криптография](crypto.ru.md)
