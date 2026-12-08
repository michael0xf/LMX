# Cryptography

Cryptography — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Cryptographic operations are grouped by task: protect contents, authenticate data, agree on a key or derive a key from a password. In each group, select an algorithm and its sizes before preparing keys and working state; clear sensitive buffers after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |

## Related groups

- [Certificates](crypto-certificate.en.md) — `crypto\certificate`.

## Operations by purpose

| Section | Operations |
| --- | ---: |
| [Passwords and key derivation](crypto--passwords.en.md) | 191 |
| [Key agreement](crypto--key-exchange.en.md) | 93 |
| [Asymmetric encryption and keys](crypto--public-key.en.md) | 101 |
| [Symmetric ciphers](crypto--symmetric.en.md) | 223 |
| [Authenticated encryption](crypto--aead.en.md) | 166 |
| [Message authentication](crypto--mac.en.md) | 99 |
| [Cryptographic hashes](crypto--hashing.en.md) | 195 |
| [Digital signatures](crypto--signatures.en.md) | 143 |
| [Elliptic curves](crypto--elliptic-curves.en.md) | 74 |
| [Encoding and parsing](crypto--encoding.en.md) | 67 |
| [Memory and secret clearing](crypto--memory.en.md) | 47 |
| [Configuration and diagnostics](crypto--configuration.en.md) | 56 |

## Contents

- [Entropy and randomness](#purpose-randomness)
- [Key storage and attributes](#purpose-keys)
- [Key encapsulation](#purpose-encapsulation)
- [Key wrapping](#purpose-key-wrap)
- [Multiple-precision arithmetic](#purpose-big-integers)
- [Secure session identifiers](#purpose-session-identity)

<a id="purpose-randomness"></a>
## Entropy and randomness

An entropy source prepares a generator that produces random bytes or values in a requested range.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`ctx` is the CTR-DRBG context that free clears and releases.

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L24608)

  This function resets CTR_DRBG context to the state immediately after initial call of mbedtls_ctr_drbg_init().

  **Upstream usage excerpt:**

  ```c

  cleanup:
      mbedtls_printf("\n");

      fclose(f);
      mbedtls_ctr_drbg_free(&ctr_drbg);
      mbedtls_entropy_free(&entropy);

      mbedtls_exit(exit_code);
  }
  #endif /* MBEDTLS_CTR_DRBG_C && MBEDTLS_ENTROPY_C */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L24608):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-93)

  Source: [ctr_drbg.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L352) · [ctr_drbg.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_455beb97ea308731).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`ctx` is storage for a CTR-DRBG context; init prepares it for a subsequent seed call.

- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L24615)

  This function initializes the CTR_DRBG context, and prepares it for mbedtls_ctr_drbg_seed() or mbedtls_ctr_drbg_free().

  **Upstream usage excerpt:**

  ```c
  int exit_code = MBEDTLS_EXIT_FAILURE;
  mbedtls_ctr_drbg_context ctr_drbg;
  mbedtls_entropy_context entropy;
  unsigned char buf[1024];

  mbedtls_ctr_drbg_init(&ctr_drbg);

  if (argc < 2) {
      mbedtls_fprintf(stderr, "usage: %s <output filename>\n", argv[0]);
      mbedtls_exit(exit_code);
  }

  if ((f = fopen(argv[1], "wb+")) == NULL) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L24615):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-73)

  Source: [ctr_drbg.c:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L70) · [ctr_drbg.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L233)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b8598684b6849903).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `p_rng`, `f_entropy`, `p_entropy` | CTR-DRBG stores state in ctx; the entropy callback receives p_entropy. Random uses this context as p_rng. |
| `output`, `output_len`, `output_size`, `olen` | The output buffer receives random bytes. Length/capacity is in bytes; olen receives the amount actually obtained. |
| `additional`, `add_len`, `custom`, `len`, `seed`, `seed_size`, `perso`, `perso_size`, `data` | Additional input, seed and personalization use separate buffers and byte lengths. |
| `path`, `verbose` | Path selects the seed file; verbose enables detailed self-test output. |

- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L14236)

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED or
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG on failure.

  **Upstream usage excerpt:**

  ```c
          goto cleanup;
      }
  #endif

      for (i = 0, k = 768; i < k; i++) {
          ret = mbedtls_ctr_drbg_random(&ctr_drbg, buf, sizeof(buf));
          if (ret != 0) {
              mbedtls_printf("failed!\n");
              goto cleanup;
          }

          fwrite(buf, 1, sizeof(buf), f);

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L14236):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_random(input_p_rng input_output input_output_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-696)

  Source: [ctr_drbg.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L536) · [ctr_drbg.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb40f2de2dc3a458).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L14279)

  This function updates a CTR_DRBG instance with additional data and uses it to generate random data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED or
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG on failure.

  **Call shape [`mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L14279):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-609)

  Source: [ctr_drbg.c:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L590) · [ctr_drbg.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L487)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_67b65cc06449db03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17372)

  This function reseeds the CTR_DRBG context, that is extracts data from the entropy source.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on failure.

  **Call shape [`mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L17372):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_reseed(input_ctx input_additional input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-504)

  Source: [ctr_drbg.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L440) · [ctr_drbg.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9a2dc150e1dbf82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L17421)

  - The `custom` string.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on failure.

  **Upstream usage excerpt:**

  ```c
      mbedtls_printf("failed to open '%s' for writing.\n", argv[1]);
      mbedtls_exit(exit_code);
  }

  mbedtls_entropy_init(&entropy);
  ret = mbedtls_ctr_drbg_seed(&ctr_drbg,
                              mbedtls_entropy_func,
                              &entropy,
                              (const unsigned char *) "RANDOM_GEN",
                              10);
  if (ret != 0) {
      mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
      goto cleanup;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L17421):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_seed(input_ctx input_f_entropy input_p_entropy input_custom input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-535)

  Source: [ctr_drbg.c:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L524) · [ctr_drbg.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc8321f9037746a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11555)

  The CTR_DRBG checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11555):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-949)

  Source: [ctr_drbg.c:946](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L946) · [ctr_drbg.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_663ce0def68a6e3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17356)

  This function updates the state of the CTR_DRBG context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if
  An error from the underlying AES cipher on failure.

  **Call shape [`mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L17356):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_update(input_ctx input_additional input_add_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-411)

  Source: [ctr_drbg.c:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ctr_drbg.c#L399) · [ctr_drbg.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e8fd8b71cf39b6f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17330)

  This function reads and updates a seed file. The seed is added to this instance.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on
  reseed failure.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if the existing
  seed file is too large.

  **Upstream usage excerpt:**

  ```c
          goto cleanup;
      }
      mbedtls_ctr_drbg_set_prediction_resistance(&ctr_drbg, MBEDTLS_CTR_DRBG_PR_OFF);

  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
          if (ret != 0) {
              mbedtls_printf("failed in mbedtls_ctr_drbg_write_seed_file: %d\n", ret);
              goto cleanup;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17330):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_update_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-753)

  Source: [ctr_drbg.h:563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L563) · [ctr_drbg.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L577)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fbb736e56d7f8197).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17339)

  This function writes a seed file.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR on file error.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on reseed
  failure.

  **Upstream usage excerpt:**

  ```c
  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
          if (ret != 0) {
              mbedtls_printf("failed in mbedtls_ctr_drbg_write_seed_file: %d\n", ret);
              goto cleanup;
          }
      } else if (ret != 0) {
          mbedtls_printf("failed in mbedtls_ctr_drbg_update_seed_file: %d\n", ret);
          goto cleanup;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L17339):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_write_seed_file(input_ctx input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-720)

  Source: [ctr_drbg.h:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L550) · [ctr_drbg.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e0a1a9b275276649).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L14309)

  Platform-specific entropy poll callback

  **Call shape [`mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L14309):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_entropy_poll(input_data input_output input_len input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [entropy_poll.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy_poll.c&lang=en#line-45) · [entropy_poll.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy_poll.c&lang=en#line-152)

  Source: [entropy.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L123) · [entropy.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/entropy.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9cfbd6f0266d0cf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L13122)

  Inject an initial entropy seed for the random generator into secure storage.

  **Result:** #PSA_SUCCESS
  The seed value was injected successfully. The random generator
  of the PSA Crypto implementation is now ready for use.
  You may now call psa_crypto_init() and use the PSA Crypto
  implementation.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_STORAGE_FAILURE
  There was a failure reading or writing from storage.
  #PSA_ERROR_NOT_PERMITTED
  The library has already been initialized. It is no longer
  possible to call this function.

  **Call shape [`mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L13122):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_inject_entropy(input_seed input_seed_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8116)

  Source: [crypto_extra.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L283) · [crypto_extra.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97fc0a479c49ae6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L23088)

  Generate random bytes.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L23088):**

  ```lm2
  crypto\mbedtls\psa_generate_random(input_output input_output_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8098)

  Source: [crypto.h:4172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4172) · [crypto.h:4196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1c3ad50ee95cf3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L23308)

  Force a reseed of the PSA random generator the next time it is used.

  **Result:** #PSA_SUCCESS
  The reseed succeeded.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled. This
  configuration does not support explicit reseeding.

  **Call shape [`psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L23308):**

  ```lm2
  crypto\mbedtls\psa_random_deplete()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [psa_crypto.c:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8043)

  Source: [crypto_extra.h:577](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L577) · [crypto_extra.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L607)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0aa06343d132812b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L13103)

  Force an immediate reseed of the PSA random generator.

  **Result:** #PSA_SUCCESS
  The reseed succeeded.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled. This
  configuration does not support explicit reseeding.
  #PSA_ERROR_INSUFFICIENT_ENTROPY
  The entropy source failed.

  **Call shape [`psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L13103):**

  ```lm2
  crypto\mbedtls\psa_random_reseed(input_perso input_perso_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8021)

  Source: [crypto_extra.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L505) · [crypto_extra.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_86feaa9e93d6bd2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `len` | Context selects CTR-DRBG; len sets entropy or nonce length in bytes for the corresponding setter. |
| `resistance`, `enabled`, `interval` | Prediction resistance enables reseeding before generation; interval specifies requests between automatic reseeds. |

- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L17451)

  This function sets the amount of entropy grabbed on each seed or reseed.

  **Call shape [`mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L17451):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_entropy_len(input_ctx input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-121)

  Source: [ctr_drbg.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L376) · [ctr_drbg.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a342b96698870ca3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L17439)

  This function sets the amount of entropy grabbed as a nonce for the initial seeding.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if `len` is
  more than #MBEDTLS_CTR_DRBG_MAX_SEED_INPUT.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED
  if the initial seeding has already taken place.

  **Call shape [`mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L17439):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_nonce_len(input_ctx input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-127)

  Source: [ctr_drbg.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L403) · [ctr_drbg.h:422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L422)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_949a89670e975fe7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17395)

  This function turns prediction resistance on or off. The default value is off.

  **Upstream usage excerpt:**

  ```c
                                  10);
      if (ret != 0) {
          mbedtls_printf("failed in mbedtls_ctr_drbg_seed: %d\n", ret);
          goto cleanup;
      }
      mbedtls_ctr_drbg_set_prediction_resistance(&ctr_drbg, MBEDTLS_CTR_DRBG_PR_OFF);

  #if defined(MBEDTLS_FS_IO)
      ret = mbedtls_ctr_drbg_update_seed_file(&ctr_drbg, "seedfile");

      if (ret == MBEDTLS_ERR_CTR_DRBG_FILE_IO_ERROR) {
          mbedtls_printf("Failed to open seedfile. Generating one.\n");
          ret = mbedtls_ctr_drbg_write_seed_file(&ctr_drbg, "seedfile");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN. Source prerequisites: Путь выходного файла первым аргументом; файл будет создан или перезаписан.

  **Call shape [`mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L17395):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-115)

  Source: [ctr_drbg.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L360) · [ctr_drbg.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746ac519950cc840).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17384)

  This function sets the reseed interval.

  **Call shape [`mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L17384):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ctr_drbg.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-155)

  Source: [ctr_drbg.h:425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L425) · [ctr_drbg.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ctr_drbg.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_308279c8d539fe6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L25537)

  Enable or disable prediction resistance in the PSA random generator.

  **Result:** #PSA_SUCCESS
  The PSA random generator is active, and prediction resistance
  has been changed to the desired option.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled.
  Or, the random generator only has a nonvolatile seed but no entropy
  source, and prediction resistance has been requested.

  **Call shape [`psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L25537):**

  ```lm2
  crypto\mbedtls\psa_random_set_prediction_resistance(input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8062)

  Source: [crypto_extra.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L609) · [crypto_extra.h:652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07f3fe407b0b91ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context`, `p_rng` | Random-source state required by the corresponding PSA/Mbed TLS callback interface. |
| `output`, `output_size`, `output_length` | The random-byte output buffer, its capacity and an output pointer for actual written length. |

- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L20320)

  External random generator function, implemented by the platform.

  **Result:** #PSA_SUCCESS
  Success. The output buffer contains `output_size` bytes of
  cryptographic-quality random data, and `*output_length` is
  set to `output_size.`
  #PSA_ERROR_INSUFFICIENT_ENTROPY
  The random generator requires extra entropy and there is no
  way to obtain entropy under current environment conditions.
  This error should not happen under normal circumstances since
  this function is responsible for obtaining as much entropy as
  it needs. However implementations of this function may return
  #PSA_ERROR_INSUFFICIENT_ENTROPY if there is no way to obtain
  entropy without blocking indefinitely.
  #PSA_ERROR_HARDWARE_FAILURE
  A failure of the random generator hardware that isn't covered
  by #PSA_ERROR_INSUFFICIENT_ENTROPY.

  **Call shape [`mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L20320):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_external_get_random(input_context input_output input_output_size input_output_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_extra.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L461) · [crypto_extra.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L500)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da1c18af70c51ad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L14255)

  The random generator function for the PSA subsystem.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ENTROPY_xxx`,
  `MBEDTLS_ERR_PLATFORM_xxx,
  `MBEDTLS_ERR_CTR_DRBG_xxx` or
  `MBEDTLS_ERR_HMAC_DRBG_xxx` on error.

  **Call shape [`mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L14255):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_get_random(input_p_rng input_output input_output_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_util.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-348)

  Source: [psa_util.c:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_util.c#L342) · [psa_util.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/psa_util.h#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc98c576d164b73a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-keys"></a>
## Key storage and attributes

Key attributes specify algorithm, size, permitted uses and lifetime; import and export use its representation.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `key_id`, `handle` | Attributes holds key metadata; a key ID/handle selects the key whose properties are queried. |
| `data`, `data_size`, `data_length`, `lifetime`, `slot_number` | Outputs receive domain parameters or key-storage details. Data_size is byte capacity, and data_length is the written length. |
| `f`, `modes`, `types`, `oid`, `desc`, `stats` | APR crypto context f determines available modes/types; an OID is converted to desc. Stats receives PSA statistics. |

- [`crypto\crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L334)

  Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.

  **Result:** APR_SUCCESS for success

  **Call shape [`apr_crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L334):**

  ```lm2
  crypto\apr_util\crypto_get_block_key_modes(input_modes input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_crypto.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-421)

  Source: [apr_crypto.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L285) · [apr_crypto.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1287284031c59b07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L348)

  Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.

  **Result:** APR_SUCCESS for success

  **Call shape [`apr_crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L348):**

  ```lm2
  crypto\apr_util\crypto_get_block_key_types(input_types input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_crypto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-406)

  Source: [apr_crypto.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L273) · [apr_crypto.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L282)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34fe1c2bd4bccf18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L14390)

  Translate Extended Key Usage OID into description

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L14390):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_extended_key_usage(input_oid input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-350) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L664) · [oid.h:672](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L672)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50c33fcb7711d644).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L25123)

  Get statistics about resource consumption related to the PSA keystore.

  **Call shape [`mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L25123):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_get_stats(input_stats)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto_slot_management.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-1097)

  Source: [crypto_extra.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L274) · [crypto_extra.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b396f17e8d85c3cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L13989)

  Platform function to obtain the location and slot number of a built-in key.

  **Result:** #PSA_SUCCESS
  The requested key identifier designates a built-in key.
  In a multi-application configuration, the requested owner
  is allowed to access it.
  #PSA_ERROR_DOES_NOT_EXIST
  The requested key identifier is not a built-in key which is known
  to this function. If a key exists in the key storage with this
  identifier, the data from the storage will be used.
  (any other error)
  Any other error is propagated to the function that requested the key.
  Common errors include:
  - #PSA_ERROR_NOT_PERMITTED: the key exists but the requested owner
  is not allowed to access it.

  **Call shape [`mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L13989):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_platform_get_builtin_key(input_key_id input_lifetime input_slot_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [crypto_extra.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L702) · [crypto_extra.h:746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L746)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_360db81ae8f258fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L12802)

  Check whether a key identifier is null.

  **Result:** Non-zero if the key identifier is null, zero otherwise.

  **Call shape [`mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L12802):**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_is_null(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [crypto_values.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2473) · [crypto_values.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2516)

  Source: [crypto_values.h:2467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2467) · [crypto_values.h:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a0af4db5208e93b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L24251)

  Retrieve the algorithm policy from key attributes.

  **Result:** The algorithm stored in the attribute structure.

  **Call shape [`psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L24251):**

  ```lm2
  crypto\mbedtls\psa_get_key_algorithm(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-413)

  Source: [crypto.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L293) · [crypto.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0008358dd250b106).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L13940)

  Retrieve the attributes of a key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
   * function demonstrates how each piece can be recovered from (key, alg).
   */
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L13940):**

  ```lm2
  crypto\mbedtls\psa_get_key_attributes(input_key input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1430)

  Source: [psa_crypto.c:1428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/psa_crypto.c#L1428) · [crypto.h:365](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_114826106d358049).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L24326)

  Retrieve the key size from key attributes.

  **Result:** The key size stored in the attribute structure, in bits.

  **Upstream usage excerpt:**

  ```c
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
                           : "???";
      const char *base_str = base_alg == PSA_ALG_GCM ? "GCM"
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L24326):**

  ```lm2
  crypto\mbedtls\psa_get_key_bits(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-441)

  Source: [crypto.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L353) · [crypto.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3415b31f41f77440).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L15881)

  Get domain parameters for a key.

  **Result:** #PSA_SUCCESS \emptydescription

  **Call shape [`psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L15881):**

  ```lm2
  crypto\mbedtls\psa_get_key_domain_parameters(input_attributes input_data input_data_size input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_compat.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-206)

  Source: [crypto_compat.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L192) · [crypto_compat.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L206)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e2aff8b879fbd621).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L24258)

  Retrieve the enrollment algorithm policy from key attributes.

  **Result:** The enrollment algorithm stored in the attribute structure.

  **Call shape [`psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L24258):**

  ```lm2
  crypto\mbedtls\psa_get_key_enrollment_algorithm(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_extra.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-100)

  Source: [crypto_extra.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L94) · [crypto_extra.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L100)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_48abba759adff268).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L24240)

  Retrieve the key identifier from key attributes.

  **Result:** The persistent identifier stored in the attribute structure.
  This value is unspecified if the attribute structure declares
  the key as volatile.

  **Call shape [`psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L24240):**

  ```lm2
  crypto\mbedtls\psa_get_key_id(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-350)

  Source: [crypto.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L199) · [crypto.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ed98d8deed84af08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L24269)

  Retrieve the lifetime from key attributes.

  **Result:** The lifetime value stored in the attribute structure.

  **Call shape [`psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L24269):**

  ```lm2
  crypto\mbedtls\psa_get_key_lifetime(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-377)

  Source: [crypto.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L214) · [crypto.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_380511cdc0eb3f2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L15863)

  Retrieve the slot number where a key is stored.

  **Result:** #PSA_SUCCESS
  The key is located in a secure element, and `*slot_number`
  indicates the slot number that contains it.
  #PSA_ERROR_NOT_PERMITTED
  The caller is not permitted to query the slot number.
  Mbed TLS currently does not return this error.
  #PSA_ERROR_INVALID_ARGUMENT
  The key is not located in a secure element.

  **Call shape [`psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L15863):**

  ```lm2
  crypto\mbedtls\psa_get_key_slot_number(input_attributes input_slot_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1456)

  Source: [crypto_extra.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L108) · [crypto_extra.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97b8b9f83e47237b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L24280)

  Retrieve the key type from key attributes.

  **Result:** The key type stored in the attribute structure.

  **Upstream usage excerpt:**

  ```c
   */
  static void aead_info(psa_key_id_t key, psa_algorithm_t alg)
  {
      psa_key_attributes_t attr = PSA_KEY_ATTRIBUTES_INIT;
      (void) psa_get_key_attributes(key, &attr);
      psa_key_type_t key_type = psa_get_key_type(&attr);
      size_t key_bits = psa_get_key_bits(&attr);
      psa_algorithm_t base_alg = PSA_ALG_AEAD_WITH_DEFAULT_LENGTH_TAG(alg);
      size_t tag_len = PSA_AEAD_TAG_LENGTH(key_type, key_bits, alg);

      const char *type_str = key_type == PSA_KEY_TYPE_AES ? "AES"
                           : key_type == PSA_KEY_TYPE_CHACHA20 ? "Chacha"
                           : "???";
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L24280):**

  ```lm2
  crypto\mbedtls\psa_get_key_type(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-425)

  Source: [crypto.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L341) · [crypto.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L351)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e05df7dde1aac9a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L24291)

  Retrieve the usage flags from key attributes.

  **Result:** The usage flags stored in the attribute structure.

  **Call shape [`psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L24291):**

  ```lm2
  crypto\mbedtls\psa_get_key_usage_flags(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-401)

  Source: [crypto.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L246) · [crypto.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L256)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0809f35f1fac463b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L23544)

  Check whether a handle is null.

  **Result:** Non-zero if the handle is null, zero otherwise.

  **Call shape [`psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L23544):**

  ```lm2
  crypto\mbedtls\psa_key_handle_is_null(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_compat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-41)

  Source: [crypto_compat.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L35) · [crypto_compat.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_72f6dfe1f4d67421).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L23580)

  Test whether a key identifier belongs to the builtin key range.

  **Result:** 1
  The key identifier is a builtin key identifier.
  0
  The key identifier is not a builtin key identifier.

  **Call shape [`psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L23580):**

  ```lm2
  crypto\mbedtls\psa_key_id_is_builtin(input_key_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_extra.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-696)

  Source: [crypto_extra.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L687) · [crypto_extra.h:696](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L696)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d432b0170e1b2c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `key_id`, `source_key`, `target_key`, `handle` | Attributes specifies a new or imported key. Source_key is the source ID; target_key/key/handle receives a created ID where declared as an output pointer. |
| `data`, `data_size`, `data_length` | Import reads key bytes; export fills a data_size-byte buffer and reports data_length. |
| `custom`, `custom_data`, `custom_data_length`, `params`, `params_data_length` | Additional generation parameters use the selected algorithm’s format and a separate byte length. |
| `id1`, `id2`, `unused`, `usage_flags` | IDs are compared as key/owner identifiers; usage_flags specifies permitted operations. |
| APR: `key`, `rec`, `f`, `p` | Rec describes the key to create, f selects a crypto context and p a pool; key receives the APR key object. |

- [`crypto\crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L297)

  Create a key from the provided secret or passphrase. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

  **Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
  error occurred while generating the key. APR_ENOCIPHER if the type or mode
  is not supported by the particular backend. APR_EKEYTYPE if the key type is
  not known. APR_EPADDING if padding was requested but is not supported.
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L297):**

  ```lm2
  crypto\apr_util\crypto_key(input_key input_rec input_f input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_crypto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-443)

  Source: [apr_crypto.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L297) · [apr_crypto.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L313)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e6b57c375184449b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L12181)

  Compare two key owner identifiers.

  **Result:** Non-zero if the two key owner identifiers are equal, zero otherwise.

  **Call shape [`mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L12181):**

  ```lm2
  crypto\mbedtls\mbedtls_key_owner_id_equal(input_id1 input_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_platform.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=en#line-57)

  Source: [crypto_platform.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_platform.h#L50) · [crypto_platform.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_platform.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2856c5b742064b40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L24315)

  Register a key that is already present in a secure element.

  **Result:** #PSA_SUCCESS
  The key was successfully registered.
  Note that depending on the design of the driver, this may or may
  not guarantee that a key actually exists in the designated slot
  and is compatible with the specified attributes.
  #PSA_ERROR_ALREADY_EXISTS
  There is already a key with the identifier specified in
  #PSA_ERROR_NOT_SUPPORTED
  The secure element driver for the specified lifetime does not
  support registering a key.
  #PSA_ERROR_INVALID_ARGUMENT
  The identifier in `attributes` is invalid, namely the identifier is
  not in the user range, or
  #PSA_ERROR_NOT_PERMITTED
  The caller is not authorized to register the specified key slot.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L24315):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_register_se_key(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2168)

  Source: [crypto_extra.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L177) · [crypto_extra.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_17204c5a05764cda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L12791)

  Compare two key identifiers.

  **Result:** Non-zero if the two key identifier are equal, zero otherwise.

  **Call shape [`mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L12791):**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_equal(input_id1 input_id2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [crypto_values.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2461) · [crypto_values.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2503)

  Source: [crypto_values.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2454) · [crypto_values.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d8d2f0ed911306f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L23166)

  Utility to initialize a key identifier at runtime.

  **Call shape [`mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L23166):**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_make(input_unused input_key_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [crypto_values.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2446) · [crypto_values.h:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2489)

  Source: [crypto_values.h:2441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2441) · [crypto_values.h:2446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_values.h#L2446)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d339486c2b186c34).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L25312)

  Remove the slot number attribute from a key attribute structure.

  **Call shape [`psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L25312):**

  ```lm2
  crypto\mbedtls\psa_clear_key_slot_number(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_extra.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-171)

  Source: [crypto_extra.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L165) · [crypto_extra.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ba8dea76774ea30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L13897)

  Make a copy of a key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_INVALID_ARGUMENT
  The lifetime or identifier in `attributes` are invalid, or
  the policy constraints on the source and specified in
  #PSA_ERROR_NOT_PERMITTED
  The source key does not have the #PSA_KEY_USAGE_COPY usage flag, or
  the source key is not exportable and its lifetime does not
  allow copying it to the target's lifetime.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L13897):**

  ```lm2
  crypto\mbedtls\psa_copy_key(input_source_key input_attributes input_target_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2214)

  Source: [crypto.h:439](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L439) · [crypto.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56379ca82025008b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L14016)

  Export a key in binary format.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_NOT_PERMITTED
  The key does not have the #PSA_KEY_USAGE_EXPORT flag.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `data` buffer is too small. You can determine a
  sufficient buffer size by calling
  #PSA_EXPORT_KEY_OUTPUT_SIZE(`type`, `bits`)
  where `type` is the key type
  and `bits` is the key size in bits.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L14016):**

  ```lm2
  crypto\mbedtls\psa_export_key(input_key input_data input_data_size input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1507)

  Source: [crypto.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L668) · [crypto.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_36428e07a814dc8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14034)

  Export a public key or the public part of a key pair in binary format.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_INVALID_HANDLE \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT
  The key is neither a public key nor a key pair.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_BUFFER_TOO_SMALL
  The size of the `data` buffer is too small. You can determine a
  sufficient buffer size by calling
  #PSA_EXPORT_KEY_OUTPUT_SIZE(#PSA_KEY_TYPE_PUBLIC_KEY_OF_KEY_PAIR(`type`), `bits`)
  where `type` is the key type
  and `bits` is the key size in bits.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L14034):**

  ```lm2
  crypto\mbedtls\psa_export_public_key(input_key input_data input_data_size input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1622)

  Source: [crypto.h:761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L761) · [crypto.h:831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L831)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f32d77fd54bfc62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L25342)

  **Call shape [`psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L25342):**

  ```lm2
  crypto\mbedtls\psa_extend_key_usage_flags(input_usage_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-383)

  Source: [crypto_struct.h:383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L383)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c6d82173d48f20e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L15733)

  Generate a key or key pair.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L15733):**

  ```lm2
  crypto\mbedtls\psa_generate_key(input_attributes input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8361)

  Source: [crypto.h:4199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4199) · [crypto.h:4247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4247)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5eab350cca19aac6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L15679)

  Generate a key or key pair using custom production parameters.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L15679):**

  ```lm2
  crypto\mbedtls\psa_generate_key_custom(input_attributes input_custom input_custom_data input_custom_data_length input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8258)

  Source: [crypto.h:4250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4250) · [crypto.h:4300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d3d09de78b4b7f7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15709)

  Generate a key or key pair using custom production parameters.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED \emptydescription
  #PSA_ERROR_INVALID_ARGUMENT \emptydescription
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_ENTROPY \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15709):**

  ```lm2
  crypto\mbedtls\psa_generate_key_ext(input_attributes input_params input_params_data_length input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:8349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8349)

  Source: [crypto.h:4312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4312) · [crypto.h:4357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L4357)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6ddab44e2b96875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L15647)

  Import a key in binary format.

  **Result:** #PSA_SUCCESS
  Success.
  If the key is persistent, the key material and the key's metadata
  have been saved to persistent storage.
  #PSA_ERROR_ALREADY_EXISTS
  This is an attempt to create a persistent key, and there is
  already a persistent key with the given identifier.
  #PSA_ERROR_NOT_SUPPORTED
  The key type or key size is not supported, either by the
  implementation in general or in this particular persistent location.
  #PSA_ERROR_INVALID_ARGUMENT
  The key attributes, as a whole, are invalid, or
  the key data is not correctly formatted, or
  the size in `attributes` is nonzero and does not match the size
  of the key data.
  #PSA_ERROR_INSUFFICIENT_MEMORY \emptydescription
  #PSA_ERROR_INSUFFICIENT_STORAGE \emptydescription
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_HARDWARE_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }

  /* prepare operation */
  psa_mac_operation_t op = PSA_MAC_OPERATION_INIT;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L15647):**

  ```lm2
  crypto\mbedtls\psa_import_key(input_attributes input_data input_data_length input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2077)

  Source: [crypto.h:590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L590) · [crypto.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a9a7e5029f3f69e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L13964)

  Open a handle to an existing persistent key.

  **Result:** #PSA_SUCCESS
  Success. The application can now use the value of `*handle`
  to access the key.
  #PSA_ERROR_INSUFFICIENT_MEMORY
  The implementation does not have sufficient resources to open the
  key. This can be due to reaching an implementation limit on the
  number of open keys, the number of open key handles, or available
  memory.
  #PSA_ERROR_DOES_NOT_EXIST
  There is no persistent key with key identifier `key.`
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_NOT_PERMITTED
  The specified key exists, but the application does not have the
  permission to access it. Note that this specification does not
  define any way to create such a key, but it may be possible
  through implementation-specific means.
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_STORAGE_FAILURE \emptydescription
  #PSA_ERROR_DATA_INVALID \emptydescription
  #PSA_ERROR_DATA_CORRUPT \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L13964):**

  ```lm2
  crypto\mbedtls\psa_open_key(input_key input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto_slot_management.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-993)

  Source: [crypto_compat.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L46) · [crypto_compat.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_175459306a2ac958).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L12833)

  Remove non-essential copies of key material from memory.

  **Result:** #PSA_SUCCESS
  The key material will have been removed from memory if it is not
  currently required.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L12833):**

  ```lm2
  crypto\mbedtls\psa_purge_key(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto_slot_management.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-1062)

  Source: [crypto.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L416) · [crypto.h:437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L437)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b3272164aee9fc17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `owner` | The attributes object receives PSA key properties; owner sets the service-key-ID owner. |
| `alg`, `alg2`, `bits`, `type`, `usage_flags` | Algorithms, key width in bits, type and permitted operations use the corresponding PSA constants. |
| `lifetime`, `slot_number`, `data`, `data_length` | Lifetime/slot selects storage; domain parameters use a buffer with a byte length. |

- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L21599)

  Set the owner identifier of a key.

  **Call shape [`mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L21599):**

  ```lm2
  crypto\mbedtls\mbedtls_set_key_owner_id(input_attributes input_owner)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-357)

  Source: [crypto.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L152) · [crypto.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L166)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_921becc629760384).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21636)

  Declare the permitted algorithm policy for a key.

  **Upstream usage excerpt:**

  ```c
  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21636):**

  ```lm2
  crypto\mbedtls\psa_set_key_algorithm(input_attributes input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-407)

  Source: [crypto.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L259) · [crypto.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6308fe37ce21fcce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L21716)

  Declare the size of a key.

  **Upstream usage excerpt:**

  ```c

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L21716):**

  ```lm2
  crypto\mbedtls\psa_set_key_bits(input_attributes input_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-431)

  Source: [crypto.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L324) · [crypto.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1f5095376cf0030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L21691)

  Set domain parameters for a key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription

  **Call shape [`psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L21691):**

  ```lm2
  crypto\mbedtls\psa_set_key_domain_parameters(input_attributes input_type input_data input_data_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_compat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-180)

  Source: [crypto_compat.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L164) · [crypto_compat.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L180)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8ee265c43da89e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21625)

  Declare the enrollment algorithm for a key.

  **Call shape [`psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L21625):**

  ```lm2
  crypto\mbedtls\psa_set_key_enrollment_algorithm(input_attributes input_alg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_extra.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-87)

  Source: [crypto_extra.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L68) · [crypto_extra.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c721f788f7ae8d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L21612)

  Declare a key as persistent and set its key identifier.

  **Call shape [`psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L21612):**

  ```lm2
  crypto\mbedtls\psa_set_key_id(input_attributes input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-335)

  Source: [crypto.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L124) · [crypto.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L148)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ffebab96f87c574).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L21649)

  Set the location of a persistent key.

  **Call shape [`psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L21649):**

  ```lm2
  crypto\mbedtls\psa_set_key_lifetime(input_attributes input_lifetime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-364)

  Source: [crypto.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L170) · [crypto.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L196)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78a813d9f2ede865).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L21661)

  Choose the slot number where a key is stored.

  **Call shape [`psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L21661):**

  ```lm2
  crypto\mbedtls\psa_set_key_slot_number(input_attributes input_slot_number)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_extra.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-157)

  Source: [crypto_extra.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L134) · [crypto_extra.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_extra.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f3143edf734a7dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L21673)

  Declare the type of a key.

  **Upstream usage excerpt:**

  ```c
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
      return status;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L21673):**

  ```lm2
  crypto\mbedtls\psa_set_key_type(input_attributes input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-419)

  Source: [crypto.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L306) · [crypto.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L320)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2f72625e999e0a93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L21703)

  Declare usage flags for a key.

  **Upstream usage excerpt:**

  ```c

  psa_key_attributes_t attributes = PSA_KEY_ATTRIBUTES_INIT;
  psa_key_id_t key = 0;

  /* prepare key */
  psa_set_key_usage_flags(&attributes, PSA_KEY_USAGE_SIGN_MESSAGE);
  psa_set_key_algorithm(&attributes, alg);
  psa_set_key_type(&attributes, PSA_KEY_TYPE_HMAC);
  psa_set_key_bits(&attributes, 8 * sizeof(key_bytes));     // optional

  status = psa_import_key(&attributes,
                          key_bytes, sizeof(key_bytes), &key);
  if (status != PSA_SUCCESS) {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L21703):**

  ```lm2
  crypto\mbedtls\psa_set_key_usage_flags(input_attributes input_usage_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [crypto_struct.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-394)

  Source: [crypto.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L227) · [crypto.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c563c077f97f186).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`handle` is closed with psa_close_key; `key` is destroyed with psa_destroy_key. These are distinct operations on a handle and the key itself.

- [`crypto\psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L23558)

  Close a key handle.

  **Result:** #PSA_SUCCESS
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L23558):**

  ```lm2
  crypto\mbedtls\psa_close_key(input_handle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto_slot_management.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-1021)

  Source: [crypto_compat.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L109) · [crypto_compat.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_compat.h#L147)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfd2c111724eb6f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L12824)

  Destroy a key.

  **Result:** #PSA_SUCCESS
  #PSA_ERROR_NOT_PERMITTED
  The key cannot be erased because it is
  read-only, either due to a policy or due to physical restrictions.
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE
  There was a failure in communication with the cryptoprocessor.
  The key material may still be present in the cryptoprocessor.
  #PSA_ERROR_DATA_INVALID
  This error is typically a result of either storage corruption on a
  cleartext storage backend, or an attempt to read data that was
  written by an incompatible version of the library.
  #PSA_ERROR_STORAGE_FAILURE
  The storage is corrupted. Implementations shall make a best effort
  to erase key material even in this stage, however applications
  should be aware that it may be impossible to guarantee that the
  key material is not recoverable in such cases.
  #PSA_ERROR_CORRUPTION_DETECTED
  An unexpected condition which is not a storage corruption or
  a communication failure occurred. The cryptoprocessor may have
  been compromised.
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Upstream usage excerpt:**

  ```c
      PSA_CHECK(psa_mac_sign_finish(&op, out, sizeof(out), &out_len));
      print_buf("msg2", out, out_len);

  exit:
      psa_mac_abort(&op);   // needed on error, harmless on success
      psa_destroy_key(key);
      mbedtls_platform_zeroize(out, sizeof(out));

      return status;
  }

  int main(void)
  {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: Apache-2.0. Execution: NOT_RUN.

  **Call shape [`psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L12824):**

  ```lm2
  crypto\mbedtls\psa_destroy_key(input_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1280)

  Source: [crypto.h:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L532) · [crypto.h:582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L582)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d116f3a57e2e9c8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Init functions take no arguments and return an empty attributes/policy value. In reset, `attributes` is the mutable object whose properties are cleared.

- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L23249)

  Return an initial value for a key attributes structure.

  **Call shape [`psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L23249):**

  ```lm2
  crypto\mbedtls\psa_key_attributes_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [crypto_struct.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-329)

  Source: [crypto.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L120) · [crypto.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L122)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25848a56a473e3c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L23337)

  **Call shape [`psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L23337):**

  ```lm2
  crypto\mbedtls\psa_key_policy_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **Implementation in header:** [crypto_struct.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-276)

  Source: [crypto_struct.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto_struct.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_498dc6b67f4b294c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L25318)

  Reset a key attribute structure to a freshly initialized state.

  **Call shape [`psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L25318):**

  ```lm2
  crypto\mbedtls\psa_reset_key_attributes(input_attributes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [psa_crypto_client.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_client.c&lang=en#line-17)

  Source: [crypto.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L396) · [crypto.h:408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/psa/crypto.h#L408)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51fc337a8a649b25).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-encapsulation"></a>
## Key encapsulation

Encapsulation produces a shared secret and a transmitted message; decapsulation recovers the secret from that message and a private key.

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `pk`, `sk` | Keypair writes public/secret keys; encapsulate reads pk, and decapsulate reads sk. |
| `ct`, `ss` | Encapsulate writes ciphertext ct and shared secret ss; decapsulate reads ct and recovers ss. |
| `seed` | A seed selects deterministic pair creation or encapsulation; its size depends on the selected variant and operation. |
| publickeybytes / secretkeybytes / ciphertextbytes / sharedsecretbytes / seedbytes | These queries take no arguments and return byte sizes for their family. |

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7896)

  **Call shape [`crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7896):**

  ```lm2
  crypto\libsodium\crypto_kem_ciphertextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_kem.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-16)

  Source: [crypto_kem.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed5b587a38202c0c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L4494)

  **Call shape [`crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L4494):**

  ```lm2
  crypto\libsodium\crypto_kem_dec(input_ss input_ct input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_kem.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-59)

  Source: [crypto_kem.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf7dc0358fbc897f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L5367)

  **Call shape [`crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L5367):**

  ```lm2
  crypto\libsodium\crypto_kem_enc(input_ct input_ss input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_kem.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-53)

  Source: [crypto_kem.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L57)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2ce5feaa4a4b782f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9001)

  **Call shape [`crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L9001):**

  ```lm2
  crypto\libsodium\crypto_kem_keypair(input_pk input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_kem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-47)

  Source: [crypto_kem.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5de46926a51e1e7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7901)

  **Call shape [`crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7901):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_ciphertextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_mlkem768.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-17)

  Source: [crypto_kem_mlkem768.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b748aa34f98f4f3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6767)

  **Call shape [`crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6767):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_dec(input_ss input_ct input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_mlkem768.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-60)

  Source: [crypto_kem_mlkem768.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7a6c23682ed7acc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6711)

  **Call shape [`crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6711):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_enc(input_ct input_ss input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_mlkem768.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-47)

  Source: [crypto_kem_mlkem768.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_73cc8b943eab5831).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6727)

  **Call shape [`crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6727):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_enc_deterministic(input_ct input_ss input_pk input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_mlkem768.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-53)

  Source: [crypto_kem_mlkem768.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L54)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_103a5f7c66edaf53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6753)

  **Call shape [`crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6753):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_keypair(input_pk input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_mlkem768.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-41)

  Source: [crypto_kem_mlkem768.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0fdce1470adf3ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7906)

  **Call shape [`crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7906):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_mlkem768.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-5)

  Source: [crypto_kem_mlkem768.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c8c3cd9a31e69ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7911)

  **Call shape [`crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7911):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_mlkem768.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-11)

  Source: [crypto_kem_mlkem768.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8596708f69e6302).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6741)

  **Call shape [`crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6741):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_seed_keypair(input_pk input_sk input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_mlkem768.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-35)

  Source: [crypto_kem_mlkem768.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f34c612a1c149b22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7916)

  **Call shape [`crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7916):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_mlkem768.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-29)

  Source: [crypto_kem_mlkem768.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96bec7459757ed16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7921)

  **Call shape [`crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7921):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_sharedsecretbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_mlkem768.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-23)

  Source: [crypto_kem_mlkem768.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_mlkem768.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b0608a8673f2283a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7024)

  **Call shape [`crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L7024):**

  ```lm2
  crypto\libsodium\crypto_kem_primitive()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_kem.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-34)

  Source: [crypto_kem.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_60c050c7625725ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7926)

  **Call shape [`crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7926):**

  ```lm2
  crypto\libsodium\crypto_kem_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_kem.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-4)

  Source: [crypto_kem.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_26e1642efecc152f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7931)

  **Call shape [`crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7931):**

  ```lm2
  crypto\libsodium\crypto_kem_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_kem.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-10)

  Source: [crypto_kem.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4c08504ed965d12).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5410)

  **Call shape [`crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L5410):**

  ```lm2
  crypto\libsodium\crypto_kem_seed_keypair(input_pk input_sk input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [crypto_kem.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-40)

  Source: [crypto_kem.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L48)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4b8e12107d1e6f3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7936)

  **Call shape [`crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7936):**

  ```lm2
  crypto\libsodium\crypto_kem_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_kem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-28)

  Source: [crypto_kem.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_baa304d239a9b5b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7941)

  **Call shape [`crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7941):**

  ```lm2
  crypto\libsodium\crypto_kem_sharedsecretbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [crypto_kem.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-22)

  Source: [crypto_kem.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem.h#L37)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_386499b5508372e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7946)

  **Call shape [`crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7946):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_ciphertextbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_xwing.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-66)

  Source: [crypto_kem_xwing.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L25)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bf8bf6376330ead4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6837)

  **Call shape [`crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6837):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_dec(input_ss input_ct input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_xwing.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-170)

  Source: [crypto_kem_xwing.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e249b994dbd2e30a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6781)

  **Call shape [`crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6781):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_enc(input_ct input_ss input_pk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_xwing.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-155)

  Source: [crypto_kem_xwing.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c14754f4454be148).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6797)

  **Call shape [`crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6797):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_enc_deterministic(input_ct input_ss input_pk input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_xwing.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-118)

  Source: [crypto_kem_xwing.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_083a3b5cf25a3772).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6823)

  **Call shape [`crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6823):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_keypair(input_pk input_sk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_xwing.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-105)

  Source: [crypto_kem_xwing.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L42)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_955b1af980cf9e49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7951)

  **Call shape [`crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7951):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_publickeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_xwing.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-54)

  Source: [crypto_kem_xwing.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5f5bcde4486fcaab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7956)

  **Call shape [`crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7956):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_secretkeybytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_xwing.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-60)

  Source: [crypto_kem_xwing.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L21)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_384428c86de8222f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6811)

  **Call shape [`crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6811):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_seed_keypair(input_pk input_sk input_seed)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kem_xwing.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-84)

  Source: [crypto_kem_xwing.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L36)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c44e11a3866f420b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7961)

  **Call shape [`crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7961):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_seedbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_xwing.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-78)

  Source: [crypto_kem_xwing.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93c3381bc75052d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7966)

  **Call shape [`crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7966):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_sharedsecretbytes()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [kem_xwing.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-72)

  Source: [crypto_kem_xwing.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/crypto_kem_xwing.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_39ab17741e8e32c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

<a id="purpose-key-wrap"></a>
## Key wrapping

Key wrapping protects key material for storage or transfer under another key.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `cipher`, `key`, `keybits`, `is_wrap` | A NIST-KW context is prepared with the wrapping key; keybits is bits, and is_wrap selects wrap or unwrap preparation. |
| `mode`, `input`, `in_len` | Mode selects KW or KWP; input contains bytes to wrap or unwrap, and in_len counts them. |
| `output`, `out_size`, `out_len` | The output buffer has out_size bytes; out_len receives the size of the recovered key material or wrapped result. |
| `verbose` | A nonzero value enables detailed self-test output. |

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L25001)

  This function releases and clears the specified key wrapping context and underlying cipher sub-context.

  **Call shape [`mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L25001):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nist_kw.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-103)

  Source: [nist_kw.c:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L100) · [nist_kw.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fec3a4431fd517da).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L25008)

  This function initializes the specified key wrapping context to make references valid and prepare the context for mbedtls_nist_kw_setkey() or mbedtls_nist_kw_free().

  **Call shape [`mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L25008):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nist_kw.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-46)

  Source: [nist_kw.c:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L43) · [nist_kw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4348fb2694c57fc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11618)

  The key wrapping checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11618):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nist_kw.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-584)

  Source: [nist_kw.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L153) · [nist_kw.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e823aa7929f9da55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L19819)

  This function initializes the key wrapping context set in the ctx parameter and sets the encryption key.

  **Result:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for any invalid input.
  `MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE` for 128-bit block ciphers
  which are not supported.
  cipher-specific error code on failure of the underlying cipher.

  **Call shape [`mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L19819):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_setkey(input_ctx input_cipher input_key input_keybits input_is_wrap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nist_kw.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-51)

  Source: [nist_kw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L69) · [nist_kw.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_829d6f6424cb7fd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L19849)

  This function decrypts a buffer using key wrapping.

  **Result:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for invalid input length.
  `MBEDTLS_ERR_CIPHER_AUTH_FAILED` for verification failure of the ciphertext.
  cipher-specific error code on failure of the underlying cipher.

  **Call shape [`mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L19849):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_unwrap(input_ctx input_mode input_input input_in_len input_output input_out_len input_out_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nist_kw.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-323)

  Source: [nist_kw.c:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L319) · [nist_kw.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ca0270b9300e4117).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L19867)

  This function encrypts a buffer using key wrapping.

  **Result:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for invalid input length.
  cipher-specific error code on failure of the underlying cipher.

  **Call shape [`mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L19867):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_wrap(input_ctx input_mode input_input input_in_len input_output input_out_len input_out_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [nist_kw.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-129)

  Source: [nist_kw.c:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/nist_kw.c#L125) · [nist_kw.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/nist_kw.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d87a0427be11e322).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-big-integers"></a>
## Multiple-precision arithmetic

Large integers occupy several machine words; functions provide arithmetic, comparison and representation conversion.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `A`, `B`, `Y`, `b`, `z`, `G`, `min` | MPI objects and integer operands. X/G receives the relevant arithmetic result; copy uses distinct X and Y. |
| `Q`, `R`, `E`, `N`, `prec_RR` | Div writes quotient Q and remainder R; exp_mod takes exponent E, modulus N and optional cache prec_RR. |
| `buf`, `buflen`, `olen`, `s`, `radix`, `fin` | Binary representation uses bytes; string/file operations use radix 2…16. Olen receives the required/written string-result length. |
| `size`, `nblimbs`, `nbits`, `f_rng`, `p_rng`, `flags` | Size for binary/random is bytes, nbits is bits, and nblimbs counts internal limbs. Generation takes an RNG and its state. |
| `swap`, `r`, `ret`, `verbose` | Swap controls conditional swapping; r/ret receives specific check results, and verbose enables self-test output. |
| `count`, `p`, `fout` | `count` is the MPI shift distance in bits. For `write_file`, `p` is the prefix and `fout` the output stream; `fout = NULL` selects standard output. |

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L19507)

  Perform an unsigned addition of MPIs: X = |A| + |B|

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L19507):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_abs(input_X input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1005)

  Source: [bignum.c:1002](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1002) · [bignum.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L685)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fcea906db8a0f111).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L19429)

  Perform a signed addition of an MPI and an integer: X = A + b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L19429):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_int(input_X input_A input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1166)

  Source: [bignum.c:1163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1163) · [bignum.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L742)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_748c10f26a48f6fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19517)

  Perform a signed addition of MPIs: X = A + B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19517):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_mpi(input_X input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1150)

  Source: [bignum.c:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1147) · [bignum.h:714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1373396492825af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L24095)

  Return the number of bits up to and including the most significant bit of value `1.`

  **Result:** The number of bits up to and including the most
  significant bit of value `1.`

  **Call shape [`mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L24095):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_bitlen(input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-478)

  Source: [bignum.c:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L475) · [bignum.h:430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L430)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5feb1e07ff2962e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L24076)

  Compare the absolute values of two MPIs.

  **Result:** `1` if `|X|` is greater than `|Y|`.
  \c -1 if `|X|` is lesser than `|Y|`.
  `0` if `|X|` is equal to `|Y|`.

  **Call shape [`mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L24076):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_abs(input_X input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-899)

  Source: [bignum.c:896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L896) · [bignum.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_355462bba370480f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L15160)

  Compare an MPI with an integer.

  **Result:** `1` if `X` is greater than `z.`
  \c -1 if `X` is lesser than `z.`
  `0` if `X` is equal to `z.`

  **Call shape [`mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L15160):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_int(input_X input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-989)

  Source: [bignum.c:986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L986) · [bignum.h:673](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L673)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7a36eed3e5225042).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L24084)

  Compare two MPIs.

  **Result:** `1` if `X` is greater than `Y.`
  \c -1 if `X` is lesser than `Y.`
  `0` if `X` is equal to `Y.`

  **Call shape [`mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L24084):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_mpi(input_X input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-940)

  Source: [bignum.c:937](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L937) · [bignum.h:643](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L643)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11dec85cdef97aea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L19412)

  Make a copy of an MPI.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L19412):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_copy(input_X input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-307)

  Source: [bignum.c:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L299) · [bignum.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d339b68b0049f6d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L19633)

  Perform a division with remainder of an MPI by an integer: A = Q * b + R

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `b` equals zero.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L19633):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_div_int(input_Q input_R input_A input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1521)

  Source: [bignum.c:1518](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1518) · [bignum.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0aa474c5b82a2387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19654)

  Perform a division with remainder of two MPIs: A = Q * B + R

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `B` equals zero.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19654):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_div_mpi(input_Q input_R input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1398)

  Source: [bignum.c:1395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1395) · [bignum.h:802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L802)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_95c298c7455e792f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L19594)

  Perform a modular exponentiation: X = A^E mod N

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `N` is negative or
  even, or if `E` is negative.
  Another negative error code on different kinds of failures.

  **Call shape [`mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L19594):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_exp_mod(input_X input_A input_E input_N input_prec_RR)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1737)

  Source: [bignum.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L883) · [bignum.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfe2b618e3f3969d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L19762)

  Fill an MPI with a number of random bytes.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on failure.

  **Call shape [`mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L19762):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_fill_random(input_X input_size input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1881)

  Source: [bignum.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L914) · [bignum.h:931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f937120edb841216).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L19474)

  Compute the greatest common divisor: G = gcd(A, B)

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L19474):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_gcd(input_G input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1825)

  Source: [bignum.c:1821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1821) · [bignum.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L973)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0883fb0a8ea18b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L19743)

  Generate a prime number.

  **Result:** `0` if successful, in which case `X` holds a
  probably prime number.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `nbits` is not between

  **Call shape [`mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L19743):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_gen_prime(input_X input_nbits input_flags input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2278)

  Source: [bignum.h:1050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1050) · [bignum.h:1069](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1069)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_35b605587a604d9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L19711)

  Enlarge an MPI to the specified number of limbs.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L19711):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_grow(input_X input_nblimbs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-209)

  Source: [bignum.c:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L206) · [bignum.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L261)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e415d9c160193b5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L19567)

  Compute the modular inverse: X = A^-1 mod N

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `N` is less than
  or equal to one.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if `A` has no modular
  inverse with respect to `N.`

  **Call shape [`mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L19567):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_inv_mod(input_X input_A input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2042)

  Source: [bignum.c:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L2037) · [bignum.h:988](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L988)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_39abd6dfe857908b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L24102)

  Return the number of bits of value `0` before the least significant bit of value `1.`

  **Result:** The number of bits of value `0` before the least significant
  bit of value `1` in `X.`

  **Call shape [`mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L24102):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lsb(input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-462)

  Source: [bignum.c:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L459) · [bignum.h:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_402fde8346fad707).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L15179)

  Check if an MPI is less than the other in constant time.

  **Result:** 0 on success.
  MBEDTLS_ERR_MPI_BAD_INPUT_DATA if the allocated length of
  the two input MPIs is not the same.

  **Call shape [`mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L15179):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lt_mpi_ct(input_X input_Y input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-57)

  Source: [bignum.c:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L54) · [bignum.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L655)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e81ccefa0a9816b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L19797)

  Perform a modular reduction with respect to an integer. r = A mod b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `b` equals zero.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `b` is negative.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L19797):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mod_int(input_r input_A input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1565)

  Source: [bignum.c:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1562) · [bignum.h:864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L864)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e41074092fd2a68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19491)

  Perform a modular reduction. R = A mod B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `B` equals zero.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `B` is negative.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19491):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mod_mpi(input_R input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1539)

  Source: [bignum.c:1536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1536) · [bignum.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L844)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69b8f440943f256d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L19456)

  Perform a multiplication of an MPI with an unsigned integer: X = A * b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L19456):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mul_int(input_X input_A input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1258)

  Source: [bignum.c:1255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1255) · [bignum.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L786)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ea1952a7d2e5e40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19527)

  Perform a multiplication of two MPIs: X = A * B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19527):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mul_mpi(input_X input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1198)

  Source: [bignum.c:1195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1195) · [bignum.h:771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f5c3a1b797c2bb96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L19397)

  Generate a random number uniformly in a range.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `min` or `N` is invalid
  or if they are incompatible.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if the implementation was
  unable to find a suitable value within a limited number
  of attempts. This has a negligible probability if `N`
  is significantly larger than `min`, which is the case
  for all usual cryptographic applications.
  Another negative error code on failure.

  **Call shape [`mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L19397):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_random(input_X input_min input_N input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1900)

  Source: [bignum.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L935) · [bignum.h:967](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L967)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d0004d38eab3071).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L19314)

  Import an MPI from unsigned big endian binary data.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L19314):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_binary(input_X input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-825)

  Source: [bignum.c:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L819) · [bignum.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c99ded3319ba39eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L19324)

  Import X from unsigned binary data, little endian

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L19324):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_binary_le(input_X input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-798)

  Source: [bignum.c:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L792) · [bignum.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c41d10f3b4b15ba4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L19357)

  Read an MPI from a line in an opened file.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the file read buffer
  is too small.
  Another negative error code on failure.

  **Call shape [`mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L19357):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_file(input_X input_radix input_fin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-705)

  Source: [bignum.c:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L702) · [bignum.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1d0d0f622aa706d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L19340)

  Import an MPI from an ASCII string.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L19340):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_string(input_X input_radix input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-518)

  Source: [bignum.c:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L515) · [bignum.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L459)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eda49634a1978efa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L19672)

  Perform a safe conditional swap which doesn't reveal whether the condition was true or not.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L19672):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_swap(input_X input_Y input_swap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-149)

  Source: [bignum.c:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L143) · [bignum.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6df9453e93f4c975).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11611)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11611):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2412)

  Source: [bignum.c:2409](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L2409) · [bignum.h:1075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1075)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1aae2e1518969bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L19688)

  Perform a left-shift on an MPI: X <<= count

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L19688):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shift_l(input_X input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-866)

  Source: [bignum.c:863](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L863) · [bignum.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a92c77cf6ad3d8c6).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L19697)

  Perform a right-shift on an MPI: X >>= count

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L19697):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shift_r(input_X input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-888)

  Source: [bignum.c:885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L885) · [bignum.h:619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_03df24a06517df84).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L19720)

  This function resizes an MPI downwards, keeping at least the specified number of limbs.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed
  (this can only happen when resizing up).
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L19720):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shrink(input_X input_nblimbs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-240)

  Source: [bignum.c:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L236) · [bignum.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L276)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91bb33584b4ca1fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L19537)

  Perform an unsigned subtraction of MPIs: X = |A| - |B|

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `B` is greater than `A.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L19537):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_abs(input_X input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1066)

  Source: [bignum.c:1063](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1063) · [bignum.h:699](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L699)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12bf815d3a417183).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L19439)

  Perform a signed subtraction of an MPI and an integer: X = A - b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L19439):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_int(input_X input_A input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1182)

  Source: [bignum.c:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1179) · [bignum.h:756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45056d62ff61be83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19547)

  Perform a signed subtraction of MPIs: X = A - B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L19547):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_mpi(input_X input_A input_B)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1158)

  Source: [bignum.c:1155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L1155) · [bignum.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4cf3d2014a6af0f9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L24975)

  Swap the contents of two MPIs.

  **Call shape [`mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L24975):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_swap(input_X input_Y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-349)

  Source: [bignum.c:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L346) · [bignum.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_495c914916ec23a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L15197)

  Export X into unsigned binary data, big endian. Always fills the whole buffer, which will start with zeros if the number is smaller.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if `buf` isn't
  large enough to hold the value of `X.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L15197):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_binary(input_X input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-857)

  Source: [bignum.c:854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L854) · [bignum.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3eee7ac833f79937).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L15208)

  Export X into unsigned binary data, little endian. Always fills the whole buffer, which will end with zeros if the number is smaller.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if `buf` isn't
  large enough to hold the value of `X.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L15208):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_binary_le(input_X input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-848)

  Source: [bignum.c:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L845) · [bignum.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L587)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_04ff0c35135e84d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L12919)

  Export an MPI into an opened file.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L12919):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_file(input_p input_X input_radix input_fout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-750)

  Source: [bignum.c:747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L747) · [bignum.h:520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93d7c3d5d675dfa3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L15124)

  Export an MPI to an ASCII string.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the target buffer `buf`
  is too small to hold the value of `X` in the desired base.
  In this case, `*olen` is nonetheless updated to contain the
  size of `buf` required for a successful call.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L15124):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_string(input_X input_radix input_buf input_buflen input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-620)

  Source: [bignum.c:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L617) · [bignum.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f8b6b4045787fa3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`X` is the MPI object whose storage is released by mbedtls_mpi_free.

- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L24985)

  This function frees the components of an MPI context.

  **Call shape [`mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L24985):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_free(input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-191)

  Source: [bignum.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L188) · [bignum.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45da6e3acb2b9ed0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `pos` | X is the integer to inspect; get_bit returns the bit numbered pos, and size returns binary-representation size in bytes. |
| `rounds`, `f_rng`, `p_rng` | Primality testing uses the supplied round count and an RNG with its state. |

- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L15223)

  Get a specific bit from an MPI.

  **Result:** `0` or `1` on success, depending on whether bit `pos`
  of `X` is unset or set.
  A negative error code on failure.

  **Call shape [`mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L15223):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_get_bit(input_X input_pos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-395)

  Source: [bignum.c:392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L392) · [bignum.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e4d914bf8d041c59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15146)

  Miller-Rabin primality test.

  **Result:** `0` if successful, i.e. `X` is probably prime.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if `X` is not prime.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L15146):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_is_prime_ext(input_X input_rounds input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2240)

  Source: [bignum.h:1009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1009) · [bignum.h:1036](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L1036)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_59541f0c106566e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L24109)

  Return the total size of an MPI value in bytes.

  **Result:** The least number of bytes capable of storing
  the absolute value of `X.`

  **Call shape [`mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L24109):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_size(input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-486)

  Source: [bignum.c:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L483) · [bignum.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L444)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_565d48b2b8aca765).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`X` is storage for an MPI object; init prepares an empty integer.

- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L24991)

  Initialize an MPI context.

  **Call shape [`mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L24991):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_init(input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-181)

  Source: [bignum.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L178) · [bignum.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c25b4836965862f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `z` | Lset writes integer value z to MPI X. |
| `pos`, `val` | Set_bit sets the bit of X numbered pos; val is 0 or 1. |

- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L19372)

  Store integer value in MPI.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L19372):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lset(input_X input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-377)

  Source: [bignum.c:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L374) · [bignum.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9ebac3da49ab2a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L19779)

  Modify a specific bit in an MPI.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L19779):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_set_bit(input_X input_pos input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [bignum.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-407)

  Source: [bignum.c:404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/bignum.c#L404) · [bignum.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/bignum.h#L399)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2ace67c2b0a3affe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-session-identity"></a>
## Secure session identifiers

These operations associate identifiers and parameters with a particular protected exchange.

`session` is the mbedtls_ssl_session whose session-ID buffer is queried.

- [`crypto\mbedtls\mbedtls_ssl_session_get_id`](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_217fa96c0d098830)

  Get the session-id buffer.

  **Result:** The address of the session-id buffer.

  **Call form `mbedtls_ssl_session_get_id`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

  **Implementation in header:** [ssl.h:2797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2797)

  Source: [ssl.h:2790](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2790) · [ssl.h:2797](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_217fa96c0d098830).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md)
