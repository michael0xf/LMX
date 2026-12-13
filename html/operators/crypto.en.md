# Cryptography

Cryptography — the Apache APR-util, libsodium, Mbed TLS and Monocypher libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

Cryptographic operations are grouped by task: protect contents, authenticate data, agree on a key or derive a key from a password. In each group, select an algorithm and its sizes before preparing keys and working state; clear sensitive buffers after use.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2136) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L9986) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L7) | Additional APR services: encoding, containers, XML and data access. |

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

- [`crypto\mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L23374)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_free`](../../docs/core_catalog/bindings/crypto.lm2#L23374):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_free(input_ctx)
  ```

  <a id="worked-capi_455beb97ea308731"></a>
  **LMX example · `mbedtls_ctr_drbg_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      crypto\mbedtls\mbedtls_ctr_drbg_free(ctx)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mbedtls_ctr_drbg_free`.

  **C implementation:** [ctr_drbg.c:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-93)

  Source: [ctr_drbg.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-352) · [LMX adapter: crypto.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23369) · [ctr_drbg.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-358) · [LMX adapter: crypto.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_455beb97ea308731).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`ctx` is storage for a CTR-DRBG context; init prepares it for a subsequent seed call.

- [`crypto\mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L23381)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_init`](../../docs/core_catalog/bindings/crypto.lm2#L23381):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_init(input_ctx)
  ```

  <a id="worked-capi_b8598684b6849903"></a>
  **LMX example · `mbedtls_ctr_drbg_init`**

  Call `mbedtls_ctr_drbg_init` only after a settings change.

  ```lm2
  if: settingsChanged
      crypto\mbedtls\mbedtls_ctr_drbg_init(ctx)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  CTR_DRBG context initialization

  note: The reseed interval is
  #MBEDTLS_CTR_DRBG_RESEED_INTERVAL by default.
  You can override it by calling
  mbedtls_ctr_drbg_set_reseed_interval().

  </details>

  **C implementation:** [ctr_drbg.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-73)

  Source: [ctr_drbg.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-70) · [ctr_drbg.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-233) · [LMX adapter: crypto.lm2:23369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23369)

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

- [`crypto\mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L12961)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_random`](../../docs/core_catalog/bindings/crypto.lm2#L12961):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_random(input_p_rng input_output input_output_len)
  ```

  **C implementation:** [ctr_drbg.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-696)

  Source: [ctr_drbg.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-536) · [LMX adapter: crypto.lm2:12950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12950) · [ctr_drbg.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-546) · [LMX adapter: crypto.lm2:12950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12950)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb40f2de2dc3a458).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13004)

  This function updates a CTR_DRBG instance with additional data and uses it to generate random data.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED or
  #MBEDTLS_ERR_CTR_DRBG_REQUEST_TOO_BIG on failure.

  **Call shape [`mbedtls_ctr_drbg_random_with_add`](../../docs/core_catalog/bindings/crypto.lm2#L13004):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_random_with_add(input_p_rng input_output input_output_len input_additional input_add_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function automatically reseeds if the reseed counter is exceeded
  or prediction resistance is enabled.

  CTR_DRBG_Generate with derivation function (SP 800-90A §10.2.1.5.2)
  mbedtls_ctr_drbg_random_with_add(ctx, output, output_len, additional, add_len)
  implements
  CTR_DRBG_Reseed(working_state, entropy_input, additional[:add_len])
  -> working_state_after_reseed
  if required, then
  CTR_DRBG_Generate(working_state_after_reseed,
  requested_number_of_bits, additional_input)
  -> status, returned_bits, new_working_state
  with inputs
  ctx contains working_state
  requested_number_of_bits = 8 * output_len
  additional[:add_len] = additional_input
  and entropy_input comes from calling ctx->f_entropy
  and with outputs
  status = SUCCESS (this function does the reseed internally)
  returned_bits = output[:output_len]
  ctx contains new_working_state

  note: This function is not thread-safe. It is not safe
  to call this function if another thread might be
  concurrently obtaining random numbers from the same
  context or updating or reseeding the same context.

  </details>

  **C implementation:** [ctr_drbg.c:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-609)

  Source: [ctr_drbg.c:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-590) · [ctr_drbg.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-487) · [LMX adapter: crypto.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12985)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_67b65cc06449db03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L16098)

  This function reseeds the CTR_DRBG context, that is extracts data from the entropy source.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED on failure.

  **Call shape [`mbedtls_ctr_drbg_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L16098):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_reseed(input_ctx input_additional input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function is not thread-safe. It is not safe
  to call this function if another thread might be
  concurrently obtaining random numbers from the same
  context or updating or reseeding the same context.

  </details>

  **C implementation:** [ctr_drbg.c:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-504)

  Source: [ctr_drbg.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-440) · [LMX adapter: crypto.lm2:16086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16086) · [ctr_drbg.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-460) · [LMX adapter: crypto.lm2:16086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16086)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9a2dc150e1dbf82).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L16147)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_seed`](../../docs/core_catalog/bindings/crypto.lm2#L16147):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_seed(input_ctx input_f_entropy input_p_entropy input_custom input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  p_entropy context, the buffer to fill, and the
  length of the buffer.
  f_entropy is always called with a buffer size
  less than or equal to the entropy length.

  CTR_DRBG_Instantiate with derivation function (SP 800-90A §10.2.1.3.2)
  mbedtls_ctr_drbg_seed(ctx, f_entropy, p_entropy, custom, len)
  implements
  CTR_DRBG_Instantiate(entropy_input, nonce, personalization_string,
  security_strength) -> initial_working_state
  with inputs
  custom[:len] = nonce || personalization_string
  where entropy_input comes from f_entropy for ctx->entropy_len bytes
  and with outputs
  ctx = initial_working_state

  note: To achieve the nominal security strength permitted
  by CTR_DRBG, the entropy length must be:
  - at least 16 bytes for a 128-bit strength
  (maximum achievable strength when using AES-128);
  - at least 32 bytes for a 256-bit strength
  (maximum achievable strength when using AES-256).

  In addition, if you do not pass a nonce in `custom`,
  the sum of the entropy length
  and the entropy nonce length must be:
  - at least 24 bytes for a 128-bit strength
  (maximum achievable strength when using AES-128);
  - at least 48 bytes for a 256-bit strength
  (maximum achievable strength when using AES-256).

  </details>

  **C implementation:** [ctr_drbg.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-535)

  Source: [ctr_drbg.c:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-524) · [ctr_drbg.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-301) · [LMX adapter: crypto.lm2:16126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc8321f9037746a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10200)

  The CTR_DRBG checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_ctr_drbg_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10200):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_self_test(input_verbose)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Checkup routine

  </details>

  **C implementation:** [ctr_drbg.c:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-949)

  Source: [ctr_drbg.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-946) · [ctr_drbg.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-582) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_663ce0def68a6e3f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L16082)

  This function updates the state of the CTR_DRBG context.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if
  An error from the underlying AES cipher on failure.

  **Call shape [`mbedtls_ctr_drbg_update`](../../docs/core_catalog/bindings/crypto.lm2#L16082):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_update(input_ctx input_additional input_add_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL unless `add_len` is `0.`
  add_len is more than
  #MBEDTLS_CTR_DRBG_MAX_SEED_INPUT.

  CTR_DRBG_Instantiate with derivation function (SP 800-90A §10.2.1.3.2)
  mbedtls_ctr_drbg_update(ctx, additional, add_len)
  implements
  CTR_DRBG_Instantiate(entropy_input, nonce, personalization_string,
  security_strength) -> initial_working_state
  with inputs
  ctx->counter = all-bits-0
  ctx->aes_ctx = context from all-bits-0 key
  additional[:add_len] = entropy_input || nonce || personalization_string
  and with outputs
  ctx = initial_working_state

  note: This function is not thread-safe. It is not safe
  to call this function if another thread might be
  concurrently obtaining random numbers from the same
  context or updating or reseeding the same context.

  </details>

  **C implementation:** [ctr_drbg.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-411)

  Source: [ctr_drbg.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-399) · [ctr_drbg.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-463) · [LMX adapter: crypto.lm2:16070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16070)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e8fd8b71cf39b6f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L16056)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_update_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L16056):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_update_seed_file(input_ctx input_path)
  ```

  **C implementation:** [ctr_drbg.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-753)

  Source: [ctr_drbg.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-563) · [LMX adapter: crypto.lm2:16045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16045) · [ctr_drbg.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-577) · [LMX adapter: crypto.lm2:16045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16045)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fbb736e56d7f8197).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L16065)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_write_seed_file`](../../docs/core_catalog/bindings/crypto.lm2#L16065):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_write_seed_file(input_ctx input_path)
  ```

  **C implementation:** [ctr_drbg.c:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-720)

  Source: [ctr_drbg.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-550) · [LMX adapter: crypto.lm2:16045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16045) · [ctr_drbg.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-561) · [LMX adapter: crypto.lm2:16045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16045)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e0a1a9b275276649).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L13035)

  Platform-specific entropy poll callback

  **Call shape [`mbedtls_platform_entropy_poll`](../../docs/core_catalog/bindings/crypto.lm2#L13035):**

  ```lm2
  crypto\mbedtls\mbedtls_platform_entropy_poll(input_data input_output input_len input_olen)
  ```

  **C implementation — source variants:** [entropy_poll.c:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy_poll.c&lang=en#line-45) · [entropy_poll.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fentropy_poll.c&lang=en#line-152)

  Source: [entropy.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-123) · [LMX adapter: crypto.lm2:13022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13022) · [entropy.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fentropy.h&lang=en#line-126) · [LMX adapter: crypto.lm2:13022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13022)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9cfbd6f0266d0cf5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L11847)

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

  **Call shape [`mbedtls_psa_inject_entropy`](../../docs/core_catalog/bindings/crypto.lm2#L11847):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_inject_entropy(input_seed input_seed_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function injects data to be used as a seed for the random generator
  used by the PSA Crypto implementation. On devices that lack a trusted
  entropy source (preferably a hardware random number generator),
  the Mbed PSA Crypto implementation uses this value to seed its
  random generator.

  On devices without a trusted entropy source, this function must be
  called exactly once in the lifetime of the device. On devices with
  a trusted entropy source, calling this function is optional.
  In all cases, this function may only be called before calling any
  other function in the PSA Crypto API, including psa_crypto_init().

  When this function returns successfully, it populates a file in
  persistent storage. Once the file has been created, this function
  can no longer succeed.

  If any error occurs, this function does not change the system state.
  You can call this function again after correcting the reason for the
  error if possible.

  seed_size is out of range.

  warning: This function **can** fail! Callers MUST check the return status.

  warning: If you use this function, you should use it as part of a
  factory provisioning process. The value of the injected seed
  is critical to the security of the device. It must be
  *secret*, *unpredictable* and (statistically) *unique per device*.
  You should be generate it randomly using a cryptographically
  secure random generator seeded from trusted entropy sources.
  You should transmit it securely to the device and ensure
  that its value is not leaked or stored anywhere beyond the
  needs of transmitting it from the point of generation to
  the call of this function, and erase all copies of the value
  once this function returns.

  This is an Mbed TLS extension.

  note: This function is only available on the following platforms:
  * If the compile-time option MBEDTLS_PSA_INJECT_ENTROPY is enabled.
  Note that you must provide compatible implementations of
  mbedtls_nv_seed_read and mbedtls_nv_seed_write.
  * In a client-server integration of PSA Cryptography, on the client side,
  if the server supports this feature.

  </details>

  **C implementation:** [psa_crypto.c:8116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8116)

  Source: [crypto_extra.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-283) · [LMX adapter: crypto.lm2:11832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11832) · [crypto_extra.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-352) · [LMX adapter: crypto.lm2:11832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11832)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97fc0a479c49ae6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L21814)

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

  **Call shape [`psa_generate_random`](../../docs/core_catalog/bindings/crypto.lm2#L21814):**

  ```lm2
  crypto\mbedtls\psa_generate_random(input_output input_output_size)
  ```

  <a id="worked-capi_f1c3ad50ee95cf3c"></a>
  **LMX example · `psa_generate_random`**

  Call `psa_generate_random` once and compare the status with the one expected for this case.

  ```lm2
  crypto\mbedtls\psa_status_t: observed := crypto\mbedtls\psa_generate_random(output output_size)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function **can** fail! Callers MUST check the return status
  and MUST NOT use the content of the output buffer if the return
  status is not #PSA_SUCCESS.

  note: To generate a key, use psa_generate_key() instead.

  </details>

  **C implementation:** [psa_crypto.c:8098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8098)

  Source: [crypto.h:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4172) · [LMX adapter: crypto.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21800) · [crypto.h:4196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4196) · [LMX adapter: crypto.lm2:21800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21800)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1c3ad50ee95cf3c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L22034)

  Force a reseed of the PSA random generator the next time it is used.

  **Result:** #PSA_SUCCESS
  The reseed succeeded.
  #PSA_ERROR_BAD_STATE
  The PSA random generator is not active.
  #PSA_ERROR_NOT_SUPPORTED
  PSA uses an external random generator because the compilation
  option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled. This
  configuration does not support explicit reseeding.

  **Call shape [`psa_random_deplete`](../../docs/core_catalog/bindings/crypto.lm2#L22034):**

  ```lm2
  crypto\mbedtls\psa_random_deplete()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The entropy source(s) are the ones configured at compile time.

  The random generator is always seeded automatically before use, and
  it is reseeded as needed based on the configured policy, so most
  applications do not need to call this function.

  This function has a similar purpose as psa_random_reseed(),
  but the reseed will happen the next time the random generator is used.
  The advantage of this function is that it does not fail unless the
  system is in an unintended state, so it can be used in contexts where
  propagating errors is difficult.

  note: This function has no effect when #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG
  is enabled.

  note: If prediction resistance is enabled (either explicitly, or because
  the reseed interval is set to 1), calling this function is
  unnecessary since the random generator will always reseed anyway.

  </details>

  **C implementation:** [psa_crypto.c:8043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8043)

  Source: [crypto_extra.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-577) · [LMX adapter: crypto.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22014) · [crypto_extra.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-607) · [LMX adapter: crypto.lm2:22014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22014)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0aa06343d132812b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L11828)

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

  **Call shape [`psa_random_reseed`](../../docs/core_catalog/bindings/crypto.lm2#L11828):**

  ```lm2
  crypto\mbedtls\psa_random_reseed(input_perso input_perso_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The entropy source(s) are the ones configured at compile time.

  The random generator is always seeded automatically before use, and
  it is reseeded as needed based on the configured policy, so most
  applications do not need to call this function.

  The main reason to call this function is in scenarios where the process
  state is cloned (i.e. duplicated) while the random generator is active.
  In such scenarios, you must call this function in every clone of
  the original process before performing any cryptographic operation
  that uses randomness. (Note that any operation that uses a private or
  secret key may use randomness internally even if the result is not
  randomized, but hashing and signature verification are ok.) For example:

  - If the process is part of a live virtual machine that is cloned,
  call this function after cloning so that the new instance has a
  distinct random generator state.
  - If the process is part of a hibernated image that may be resumed
  multiple times, call this function after resuming so that each
  resumed instance has a distinct random generator state.
  - If the process is cloned through the fork() system call, the
  child process should call this function before using the random
  generator.

  An additional consideration applies in configurations where there is no
  actual entropy source, only a nonvolatile seed (i.e.
  #MBEDTLS_ENTROPY_NV_SEED is enabled, #MBEDTLS_NO_PLATFORM_ENTROPY is
  enabled and #MBEDTLS_ENTROPY_HARDWARE_ALT is disabled).
  In such configurations, simply calling psa_random_reseed() in multiple
  cloned processes would result in the same random generator state in
  all the clones. To avoid this, in such configurations, you must pass
  a unique `perso` string in every clone.

  note: This function has no effect when the compilation option
  #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled.

  note: In client-server builds, this function may not be available
  from clients, since the decision to reseed is generally based
  on the server state.

  note: If the entropy source fails, the random generator remains usable:
  subsequent calls to generate random data will succeed until
  the random generator itself decides to reseed. If you want to
  force a reseed, either treat the failure as a fatal error,
  or call psa_random_deplete() instead of this function (or in
  addition).

  </details>

  **C implementation:** [psa_crypto.c:8021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8021)

  Source: [crypto_extra.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-505) · [LMX adapter: crypto.lm2:11813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11813) · [crypto_extra.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-575) · [LMX adapter: crypto.lm2:11813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11813)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_86feaa9e93d6bd2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ctx`, `len` | Context selects CTR-DRBG; len sets entropy or nonce length in bytes for the corresponding setter. |
| `resistance`, `enabled`, `interval` | Prediction resistance enables reseeding before generation; interval specifies requests between automatic reseeds. |

- [`crypto\mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L16177)

  This function sets the amount of entropy grabbed on each seed or reseed.

  **Call shape [`mbedtls_ctr_drbg_set_entropy_len`](../../docs/core_catalog/bindings/crypto.lm2#L16177):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_entropy_len(input_ctx input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The default value is #MBEDTLS_CTR_DRBG_ENTROPY_LEN.

  len must be at least 32 (in bytes)
  to achieve a 256-bit strength.
  - When using AES-128
  (`MBEDTLS_CTR_DRBG_USE_128_BIT_KEY` is enabled)
  len must be at least 16 (in bytes)
  to achieve a 128-bit strength.

  note: The security strength of CTR_DRBG is bounded by the
  entropy length. Thus:
  - When using AES-256
  (`MBEDTLS_CTR_DRBG_USE_128_BIT_KEY` is disabled,
  which is the default),

  </details>

  **C implementation:** [ctr_drbg.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-121)

  Source: [ctr_drbg.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-376) · [LMX adapter: crypto.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16169) · [ctr_drbg.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-400) · [LMX adapter: crypto.lm2:16169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16169)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a342b96698870ca3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L16165)

  This function sets the amount of entropy grabbed as a nonce for the initial seeding.

  **Result:** `0` on success.
  #MBEDTLS_ERR_CTR_DRBG_INPUT_TOO_BIG if `len` is
  more than #MBEDTLS_CTR_DRBG_MAX_SEED_INPUT.
  #MBEDTLS_ERR_CTR_DRBG_ENTROPY_SOURCE_FAILED
  if the initial seeding has already taken place.

  **Call shape [`mbedtls_ctr_drbg_set_nonce_len`](../../docs/core_catalog/bindings/crypto.lm2#L16165):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_nonce_len(input_ctx input_len)
  ```

  <a id="worked-capi_949a89670e975fe7"></a>
  **LMX example · `mbedtls_ctr_drbg_set_nonce_len`**

  Check whether `mbedtls_ctr_drbg_set_nonce_len` succeeded.

  ```lm2
  int: status := crypto\mbedtls\mbedtls_ctr_drbg_set_nonce_len(ctx len)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Call this function before calling mbedtls_ctr_drbg_seed() to read
  a nonce from the entropy source during the initial seeding.

  </details>

  **C implementation:** [ctr_drbg.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-127)

  Source: [ctr_drbg.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-403) · [LMX adapter: crypto.lm2:16152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16152) · [ctr_drbg.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-422) · [LMX adapter: crypto.lm2:16152](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_949a89670e975fe7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L16121)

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

  The first argument gives the output path. An existing file will be overwritten. Example license — Apache-2.0.

  **Call shape [`mbedtls_ctr_drbg_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L16121):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_prediction_resistance(input_ctx input_resistance)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If enabled, entropy is gathered at the beginning of
  every call to mbedtls_ctr_drbg_random_with_add()
  or mbedtls_ctr_drbg_random().
  Only use this if your entropy source has sufficient
  throughput.

  </details>

  **C implementation:** [ctr_drbg.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-115)

  Source: [ctr_drbg.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-360) · [LMX adapter: crypto.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16114) · [ctr_drbg.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-373) · [LMX adapter: crypto.lm2:16114](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746ac519950cc840).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L16110)

  This function sets the reseed interval.

  **Call shape [`mbedtls_ctr_drbg_set_reseed_interval`](../../docs/core_catalog/bindings/crypto.lm2#L16110):**

  ```lm2
  crypto\mbedtls\mbedtls_ctr_drbg_set_reseed_interval(input_ctx input_interval)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The reseed interval is the number of calls to mbedtls_ctr_drbg_random()
  or mbedtls_ctr_drbg_random_with_add() after which the entropy function
  is called again.

  The default value is #MBEDTLS_CTR_DRBG_RESEED_INTERVAL.

  </details>

  **C implementation:** [ctr_drbg.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fctr_drbg.c&lang=en#line-155)

  Source: [ctr_drbg.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-425) · [LMX adapter: crypto.lm2:16103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16103) · [ctr_drbg.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fctr_drbg.h&lang=en#line-437) · [LMX adapter: crypto.lm2:16103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-16103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_308279c8d539fe6b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L24307)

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

  **Call shape [`psa_random_set_prediction_resistance`](../../docs/core_catalog/bindings/crypto.lm2#L24307):**

  ```lm2
  crypto\mbedtls\psa_random_set_prediction_resistance(input_enabled)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When prediction resistance is enabled, the random generator
  injects extra entropy before each request regardless of its size.
  As a consequence, a temporary compromise of the random generator
  state does not, by itself, compromise future steps.
  Furthermore, duplicating the random generator state (because the
  running application instance is cloned) is safe since it will
  not lead to identical random generator outputs in the clones.

  When prediction resistance is disabled, the random generator injects
  extra entropy periodically only as determined by
  #MBEDTLS_CTR_DRBG_RESEED_INTERVAL if #MBEDTLS_CTR_DRBG_C
  is enabled, or #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL otherwise.

  Prediction resistance is disabled by default, although setting
  #MBEDTLS_CTR_DRBG_RESEED_INTERVAL or #MBEDTLS_HMAC_DRBG_RESEED_INTERVAL
  to `1` satisfies the prediction resistance property even when the
  option is disabled.

  0 to disable prediction resistance.

  enabled is not valid.

  note: This function has no effect when #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG
  is enabled.

  note: Prediction resistance cannot be enabled when the only entropy source
  is a nonvolatile seed, since prediction resistance is effectively
  impossible to achieve without actual entropy.

  </details>

  **C implementation:** [psa_crypto.c:8062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8062)

  Source: [crypto_extra.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-609) · [LMX adapter: crypto.lm2:24296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24296) · [crypto_extra.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-652) · [LMX adapter: crypto.lm2:24296](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07f3fe407b0b91ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Cryptographically secure pseudorandom number generator](https://en.wikipedia.org/wiki/Cryptographically_secure_pseudorandom_number_generator) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `context`, `p_rng` | Random-source state required by the corresponding PSA/Mbed TLS callback interface. |
| `output`, `output_size`, `output_length` | The random-byte output buffer, its capacity and an output pointer for actual written length. |

- [`crypto\mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L19046)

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

  **Call shape [`mbedtls_psa_external_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L19046):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_external_get_random(input_context input_output input_output_size input_output_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When the compile-time option #MBEDTLS_PSA_CRYPTO_EXTERNAL_RNG is enabled,
  this function replaces Mbed TLS's entropy and DRBG modules for all
  random generation triggered via PSA crypto interfaces.

  note: This random generator must deliver random numbers with cryptographic
  quality and high performance. It must supply unpredictable numbers
  with a uniform distribution. The implementation of this function
  is responsible for ensuring that the random generator is seeded
  with sufficient entropy. If you have a hardware TRNG which is slow
  or delivers non-uniform output, declare it as an entropy source
  with mbedtls_entropy_add_source() instead of enabling this option.

  </details>

  Source: [crypto_extra.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-461) · [LMX adapter: crypto.lm2:19025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19025) · [crypto_extra.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-500) · [LMX adapter: crypto.lm2:19025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-19025)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da1c18af70c51ad9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L12980)

  The random generator function for the PSA subsystem.

  **Result:** `0` on success.
  An `MBEDTLS_ERR_ENTROPY_xxx`,
  `MBEDTLS_ERR_PLATFORM_xxx,
  `MBEDTLS_ERR_CTR_DRBG_xxx` or
  `MBEDTLS_ERR_HMAC_DRBG_xxx` on error.

  **Call shape [`mbedtls_psa_get_random`](../../docs/core_catalog/bindings/crypto.lm2#L12980):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_get_random(input_p_rng input_output input_output_size)
  ```

  <a id="worked-capi_dc98c576d164b73a"></a>
  **LMX example · `mbedtls_psa_get_random`**

  Check whether `mbedtls_psa_get_random` succeeded.

  ```lm2
  int: status := crypto\mbedtls\mbedtls_psa_get_random(p_rng output output_size)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  This function is suitable as the `f_rng` random generator function
  parameter of many `mbedtls_xxx` functions.

  The implementation of this function depends on the configuration of the
  library.

  output_size bytes.

  Wrapper function allowing the classic API to use the PSA RNG.

  `mbedtls_psa_get_random(MBEDTLS_PSA_RANDOM_STATE, ...)` calls
  `psa_generate_random(...)`. The state parameter is ignored since the
  PSA API doesn't support passing an explicit state.

  note: This function may only be used if the PSA crypto subsystem is active.
  This means that you must call psa_crypto_init() before any call to
  this function, and you must not call this function after calling
  mbedtls_psa_crypto_free().

  </details>

  **C implementation:** [psa_util.c:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-348)

  Source: [psa_util.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_util.c&lang=en#line-342) · [psa_util.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpsa_util.h&lang=en#line-26) · [LMX adapter: crypto.lm2:12965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12965)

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

- [`crypto\crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L314)

  Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.

  **Result:** APR_SUCCESS for success

  **Call shape [`apr_crypto_get_block_key_modes`](../../docs/core_catalog/bindings/crypto.lm2#L314):**

  ```lm2
  crypto\apr_util\crypto_get_block_key_modes(input_modes input_f)
  ```

  **C implementation:** [apr_crypto.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-421)

  Source: [apr_crypto.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-285) · [LMX adapter: crypto.lm2:304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-304) · [apr_crypto.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-294) · [LMX adapter: crypto.lm2:304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1287284031c59b07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L328)

  Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.

  **Result:** APR_SUCCESS for success

  **Call shape [`apr_crypto_get_block_key_types`](../../docs/core_catalog/bindings/crypto.lm2#L328):**

  ```lm2
  crypto\apr_util\crypto_get_block_key_types(input_types input_f)
  ```

  **C implementation:** [apr_crypto.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-406)

  Source: [apr_crypto.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-273) · [LMX adapter: crypto.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-318) · [apr_crypto.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-282) · [LMX adapter: crypto.lm2:318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-318)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34fe1c2bd4bccf18).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L13116)

  Translate Extended Key Usage OID into description

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L13116):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_extended_key_usage(input_oid input_desc)
  ```

  **Macro-generated implementation:** [oid.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-350) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-664) · [LMX adapter: crypto.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13099) · [oid.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-672) · [LMX adapter: crypto.lm2:13099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13099)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50c33fcb7711d644).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L23892)

  Get statistics about resource consumption related to the PSA keystore.

  **Call shape [`mbedtls_psa_get_stats`](../../docs/core_catalog/bindings/crypto.lm2#L23892):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_get_stats(input_stats)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: When Mbed TLS is built as part of a service, with isolation
  between the application and the keystore, the service may or
  may not expose this function.

  </details>

  **C implementation:** [psa_crypto_slot_management.c:1097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-1097)

  Source: [crypto_extra.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-274) · [LMX adapter: crypto.lm2:23886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23886) · [crypto_extra.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-281) · [LMX adapter: crypto.lm2:23886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23886)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b396f17e8d85c3cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L12714)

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

  **Call shape [`mbedtls_psa_platform_get_builtin_key`](../../docs/core_catalog/bindings/crypto.lm2#L12714):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_platform_get_builtin_key(input_key_id input_lifetime input_slot_number)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An application-specific implementation of this function must be provided if
  #MBEDTLS_PSA_CRYPTO_BUILTIN_KEYS is enabled. This would typically be provided
  as part of a platform's system image.

  #MBEDTLS_SVC_KEY_ID_GET_KEY_ID(`key_id`) needs to be in the range from
  #MBEDTLS_PSA_KEY_ID_BUILTIN_MIN to #MBEDTLS_PSA_KEY_ID_BUILTIN_MAX.

  In a multi-application configuration
  (`MBEDTLS_PSA_CRYPTO_KEY_ID_ENCODES_OWNER` is defined),
  this function should check that #MBEDTLS_SVC_KEY_ID_GET_OWNER_ID(`key_id`)
  is allowed to use the given key.

  </details>

  Source: [crypto_extra.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-702) · [LMX adapter: crypto.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12694) · [crypto_extra.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-746) · [LMX adapter: crypto.lm2:12694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12694)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_360db81ae8f258fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L11497)

  Check whether a key identifier is null.

  **Result:** Non-zero if the key identifier is null, zero otherwise.

  **Call shape [`mbedtls_svc_key_id_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L11497):**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_is_null(input_key)
  ```

  **Implementation in header — source variants:** [crypto_values.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2473) · [LMX adapter: crypto.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11490) · [crypto_values.h:2516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2516) · [LMX adapter: crypto.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11490)

  Source: [crypto_values.h:2467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2467) · [LMX adapter: crypto.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11490) · [crypto_values.h:2473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2473) · [LMX adapter: crypto.lm2:11490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11490)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3a0af4db5208e93b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L23017)

  Retrieve the algorithm policy from key attributes.

  **Result:** The algorithm stored in the attribute structure.

  **Call shape [`psa_get_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L23017):**

  ```lm2
  crypto\mbedtls\psa_get_key_algorithm(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate its argument exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-413) · [LMX adapter: crypto.lm2:23010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23010)

  Source: [crypto.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-293) · [LMX adapter: crypto.lm2:23010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23010) · [crypto.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-303) · [LMX adapter: crypto.lm2:23010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23010)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0008358dd250b106).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L12665)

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

  Example license — Apache-2.0.

  **Call shape [`psa_get_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L12665):**

  ```lm2
  crypto\mbedtls\psa_get_key_attributes(input_key input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function first resets the attribute structure as with
  psa_reset_key_attributes(). It then copies the attributes of
  the given key into the given attribute structure.

  Retrieve all the publicly-accessible attributes of a key.

  note: This function may allocate memory or other resources.
  Once you have called this function on an attribute structure,
  you must call psa_reset_key_attributes() to free these resources.

  </details>

  **C implementation:** [psa_crypto.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1430)

  Source: [psa_crypto.c:1428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1428) · [crypto.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-365) · [LMX adapter: crypto.lm2:12650](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12650)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_114826106d358049).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L23092)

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

  Example license — Apache-2.0.

  **Call shape [`psa_get_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L23092):**

  ```lm2
  crypto\mbedtls\psa_get_key_bits(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate its argument exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-441) · [LMX adapter: crypto.lm2:23085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23085)

  Source: [crypto.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-353) · [LMX adapter: crypto.lm2:23085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23085) · [crypto.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-363) · [LMX adapter: crypto.lm2:23085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23085)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3415b31f41f77440).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L14607)

  Get domain parameters for a key.

  **Result:** #PSA_SUCCESS \emptydescription

  **Call shape [`psa_get_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L14607):**

  ```lm2
  crypto\mbedtls\psa_get_key_domain_parameters(input_attributes input_data input_data_size input_data_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Mbed TLS no longer supports any domain parameters.
  This function alwaya has an empty output and will be
  removed in a future version of the library.

  </details>

  **Implementation in header:** [crypto_compat.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-206) · [LMX adapter: crypto.lm2:14594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14594)

  Source: [crypto_compat.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-192) · [LMX adapter: crypto.lm2:14594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14594) · [crypto_compat.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-206) · [LMX adapter: crypto.lm2:14594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e2aff8b879fbd621).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L23024)

  Retrieve the enrollment algorithm policy from key attributes.

  **Result:** The enrollment algorithm stored in the attribute structure.

  **Call shape [`psa_get_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L23024):**

  ```lm2
  crypto\mbedtls\psa_get_key_enrollment_algorithm(input_attributes)
  ```

  **Implementation in header:** [crypto_extra.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-100) · [LMX adapter: crypto.lm2:23010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23010)

  Source: [crypto_extra.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-94) · [LMX adapter: crypto.lm2:23010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23010) · [crypto_extra.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-100) · [LMX adapter: crypto.lm2:23010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23010)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_48abba759adff268).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L23006)

  Retrieve the key identifier from key attributes.

  **Result:** The persistent identifier stored in the attribute structure.
  This value is unspecified if the attribute structure declares
  the key as volatile.

  **Call shape [`psa_get_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L23006):**

  ```lm2
  crypto\mbedtls\psa_get_key_id(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate its argument exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-350) · [LMX adapter: crypto.lm2:22998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22998)

  Source: [crypto.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-199) · [LMX adapter: crypto.lm2:22998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22998) · [crypto.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-211) · [LMX adapter: crypto.lm2:22998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ed98d8deed84af08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L23035)

  Retrieve the lifetime from key attributes.

  **Result:** The lifetime value stored in the attribute structure.

  **Call shape [`psa_get_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L23035):**

  ```lm2
  crypto\mbedtls\psa_get_key_lifetime(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate its argument exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-377) · [LMX adapter: crypto.lm2:23028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23028)

  Source: [crypto.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-214) · [LMX adapter: crypto.lm2:23028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23028) · [crypto.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-224) · [LMX adapter: crypto.lm2:23028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_380511cdc0eb3f2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L14589)

  Retrieve the slot number where a key is stored.

  **Result:** #PSA_SUCCESS
  The key is located in a secure element, and `*slot_number`
  indicates the slot number that contains it.
  #PSA_ERROR_NOT_PERMITTED
  The caller is not permitted to query the slot number.
  Mbed TLS currently does not return this error.
  #PSA_ERROR_INVALID_ARGUMENT
  The key is not located in a secure element.

  **Call shape [`psa_get_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L14589):**

  ```lm2
  crypto\mbedtls\psa_get_key_slot_number(input_attributes input_slot_number)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A slot number is only defined for keys that are stored in a secure
  element.

  This information is only useful if the secure element is not entirely
  managed through the PSA Cryptography API. It is up to the secure
  element driver to decide how PSA slot numbers map to any other interface
  that the secure element may have.

  </details>

  **C implementation:** [psa_crypto.c:1456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1456)

  Source: [crypto_extra.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-108) · [LMX adapter: crypto.lm2:14578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14578) · [crypto_extra.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-130) · [LMX adapter: crypto.lm2:14578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97b8b9f83e47237b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L23046)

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

  Example license — Apache-2.0.

  **Call shape [`psa_get_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L23046):**

  ```lm2
  crypto\mbedtls\psa_get_key_type(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate its argument exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-425) · [LMX adapter: crypto.lm2:23039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23039)

  Source: [crypto.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-341) · [LMX adapter: crypto.lm2:23039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23039) · [crypto.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-351) · [LMX adapter: crypto.lm2:23039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23039)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e05df7dde1aac9a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L23057)

  Retrieve the usage flags from key attributes.

  **Result:** The usage flags stored in the attribute structure.

  **Call shape [`psa_get_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L23057):**

  ```lm2
  crypto\mbedtls\psa_get_key_usage_flags(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate its argument exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-401) · [LMX adapter: crypto.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23050)

  Source: [crypto.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-246) · [LMX adapter: crypto.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23050) · [crypto.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-256) · [LMX adapter: crypto.lm2:23050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23050)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0809f35f1fac463b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L22300)

  Check whether a handle is null.

  **Result:** Non-zero if the handle is null, zero otherwise.

  **Call shape [`psa_key_handle_is_null`](../../docs/core_catalog/bindings/crypto.lm2#L22300):**

  ```lm2
  crypto\mbedtls\psa_key_handle_is_null(input_handle)
  ```

  **Implementation in header:** [crypto_compat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-41) · [LMX adapter: crypto.lm2:22293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22293)

  Source: [crypto_compat.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-35) · [LMX adapter: crypto.lm2:22293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22293) · [crypto_compat.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-41) · [LMX adapter: crypto.lm2:22293](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22293)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_72f6dfe1f4d67421).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L22336)

  Test whether a key identifier belongs to the builtin key range.

  **Result:** 1
  The key identifier is a builtin key identifier.
  0
  The key identifier is not a builtin key identifier.

  **Call shape [`psa_key_id_is_builtin`](../../docs/core_catalog/bindings/crypto.lm2#L22336):**

  ```lm2
  crypto\mbedtls\psa_key_id_is_builtin(input_key_id)
  ```

  <a id="worked-capi_6d432b0170e1b2c7"></a>
  **LMX example · `psa_key_id_is_builtin`**

  Record the answer from `psa_key_id_is_builtin` and count true results.

  ```lm2
  int: matches := 0
  int: flag := crypto\mbedtls\psa_key_id_is_builtin(key_id)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [crypto_extra.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-696) · [LMX adapter: crypto.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22329)

  Source: [crypto_extra.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-687) · [LMX adapter: crypto.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22329) · [crypto_extra.h:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-696) · [LMX adapter: crypto.lm2:22329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22329)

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

- [`crypto\crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L277)

  Create a key from the provided secret or passphrase. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

  **Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
  error occurred while generating the key. APR_ENOCIPHER if the type or mode
  is not supported by the particular backend. APR_EKEYTYPE if the key type is
  not known. APR_EPADDING if padding was requested but is not supported.
  APR_ENOTIMPL if not implemented.

  **Call shape [`apr_crypto_key`](../../docs/core_catalog/bindings/crypto.lm2#L277):**

  ```lm2
  crypto\apr_util\crypto_key(input_key input_rec input_f input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If *key is NULL, a apr_crypto_key_t will be created from a pool. If
  *key is not NULL, *key must point at a previously created structure.

  </details>

  **C implementation:** [apr_crypto.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-443)

  Source: [apr_crypto.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-297) · [LMX adapter: crypto.lm2:260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-260) · [apr_crypto.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-313) · [LMX adapter: crypto.lm2:260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-260)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e6b57c375184449b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`crypto\mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L10846)

  Compare two key owner identifiers.

  **Result:** Non-zero if the two key owner identifiers are equal, zero otherwise.

  **Call shape [`mbedtls_key_owner_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L10846):**

  ```lm2
  crypto\mbedtls\mbedtls_key_owner_id_equal(input_id1 input_id2)
  ```

  **Implementation in header:** [crypto_platform.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=en#line-57) · [LMX adapter: crypto.lm2:10837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10837)

  Source: [crypto_platform.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=en#line-50) · [LMX adapter: crypto.lm2:10837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10837) · [crypto_platform.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_platform.h&lang=en#line-57) · [LMX adapter: crypto.lm2:10837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10837)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2856c5b742064b40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L23081)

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

  **Call shape [`mbedtls_psa_register_se_key`](../../docs/core_catalog/bindings/crypto.lm2#L23081):**

  ```lm2
  crypto\mbedtls\mbedtls_psa_register_se_key(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The key must be located in a secure element designated by the
  lifetime field in `attributes`, in the slot set with
  psa_set_key_slot_number() in the attribute structure.
  This function makes the key available through the key identifier
  specified in `attributes.`

  attributes.
  attributes specifies a lifetime which is not located
  in a secure element, or no slot number is specified in `attributes`,
  or the specified slot number is not valid.

  </details>

  **C implementation:** [psa_crypto.c:2168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2168)

  Source: [crypto_extra.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-177) · [LMX adapter: crypto.lm2:23061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23061) · [crypto_extra.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-225) · [LMX adapter: crypto.lm2:23061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23061)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_17204c5a05764cda).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L11486)

  Compare two key identifiers.

  **Result:** Non-zero if the two key identifier are equal, zero otherwise.

  **Call shape [`mbedtls_svc_key_id_equal`](../../docs/core_catalog/bindings/crypto.lm2#L11486):**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_equal(input_id1 input_id2)
  ```

  **Implementation in header — source variants:** [crypto_values.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2461) · [LMX adapter: crypto.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11477) · [crypto_values.h:2503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2503) · [LMX adapter: crypto.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11477)

  Source: [crypto_values.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2454) · [LMX adapter: crypto.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11477) · [crypto_values.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2461) · [LMX adapter: crypto.lm2:11477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d8d2f0ed911306f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L21892)

  Utility to initialize a key identifier at runtime.

  **Call shape [`mbedtls_svc_key_id_make`](../../docs/core_catalog/bindings/crypto.lm2#L21892):**

  ```lm2
  crypto\mbedtls\mbedtls_svc_key_id_make(input_unused input_key_id)
  ```

  **Implementation in header — source variants:** [crypto_values.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2446) · [LMX adapter: crypto.lm2:21884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21884) · [crypto_values.h:2489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2489) · [LMX adapter: crypto.lm2:21884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21884)

  Source: [crypto_values.h:2441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2441) · [LMX adapter: crypto.lm2:21884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21884) · [crypto_values.h:2446](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_values.h&lang=en#line-2446) · [LMX adapter: crypto.lm2:21884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21884)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d339486c2b186c34).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L24081)

  Remove the slot number attribute from a key attribute structure.

  **Call shape [`psa_clear_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L24081):**

  ```lm2
  crypto\mbedtls\psa_clear_key_slot_number(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function undoes the action of psa_set_key_slot_number().

  </details>

  **Implementation in header:** [crypto_extra.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-171) · [LMX adapter: crypto.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24076)

  Source: [crypto_extra.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-165) · [LMX adapter: crypto.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24076) · [crypto_extra.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-171) · [LMX adapter: crypto.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ba8dea76774ea30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L12622)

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

  **Call shape [`psa_copy_key`](../../docs/core_catalog/bindings/crypto.lm2#L12622):**

  ```lm2
  crypto\mbedtls\psa_copy_key(input_source_key input_attributes input_target_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy key material from one location to another.

  This function is primarily useful to copy a key from one location
  to another, since it populates a key using the material from
  another key which may have a different lifetime.

  This function may be used to share a key with a different party,
  subject to implementation-defined restrictions on key sharing.

  The policy on the source key must have the usage flag
  #PSA_KEY_USAGE_COPY set.
  This flag is sufficient to permit the copy if the key has the lifetime
  #PSA_KEY_LIFETIME_VOLATILE or #PSA_KEY_LIFETIME_PERSISTENT.
  Some secure elements do not provide a way to copy a key without
  making it extractable from the secure element. If a key is located
  in such a secure element, then the key must have both usage flags
  #PSA_KEY_USAGE_COPY and #PSA_KEY_USAGE_EXPORT in order to make
  a copy of the key outside the secure element.

  The resulting key may only be used in a way that conforms to
  both the policy of the original key and the policy specified in
  the `attributes` parameter:
  - The usage flags on the resulting key are the bitwise-and of the
  usage flags on the source policy and the usage flags in `attributes.`
  - If both allow the same algorithm or wildcard-based
  algorithm policy, the resulting key has the same algorithm policy.
  - If either of the policies allows an algorithm and the other policy
  allows a wildcard-based algorithm policy that includes this algorithm,
  the resulting key allows the same algorithm.
  - If the policies do not allow any algorithm in common, this function
  fails with the status #PSA_ERROR_INVALID_ARGUMENT.

  The effect of this function on implementation-defined attributes is
  implementation-defined.

  0 on failure.

  source_key is invalid.
  attributes are incompatible, or
  attributes specifies a key type or key size
  which does not match the attributes of the source key.

  </details>

  **C implementation:** [psa_crypto.c:2214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2214)

  Source: [crypto.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-439) · [LMX adapter: crypto.lm2:12595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12595) · [crypto.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-527) · [LMX adapter: crypto.lm2:12595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12595)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56379ca82025008b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L12741)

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

  **Call shape [`psa_export_key`](../../docs/core_catalog/bindings/crypto.lm2#L12741):**

  ```lm2
  crypto\mbedtls\psa_export_key(input_key input_data input_data_size input_data_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The output of this function can be passed to psa_import_key() to
  create an equivalent object.

  If the implementation of psa_import_key() supports other formats
  beyond the format specified here, the output from psa_export_key()
  must use the representation specified here, not the original
  representation.

  For standard key types, the output format is as follows:

  - For symmetric keys (including MAC keys), the format is the
  raw bytes of the key.
  - For DES, the key data consists of 8 bytes. The parity bits must be
  correct.
  - For Triple-DES, the format is the concatenation of the
  two or three DES keys.
  - For RSA key pairs (#PSA_KEY_TYPE_RSA_KEY_PAIR), the format
  is the non-encrypted DER encoding of the representation defined by
  PKCS\#1 (RFC 8017) as `RSAPrivateKey`, version 0.
  ```
  RSAPrivateKey ::= SEQUENCE {
  version             INTEGER,  -- must be 0
  modulus             INTEGER,  -- n
  publicExponent      INTEGER,  -- e
  privateExponent     INTEGER,  -- d
  prime1              INTEGER,  -- p
  prime2              INTEGER,  -- q
  exponent1           INTEGER,  -- d mod (p-1)
  exponent2           INTEGER,  -- d mod (q-1)
  coefficient         INTEGER,  -- (inverse of q) mod p
  }
  ```
  - For elliptic curve key pairs (key types for which
  #PSA_KEY_TYPE_IS_ECC_KEY_PAIR is true), the format is
  a representation of the private value as a `ceiling(m/8)`-byte string
  where `m` is the bit size associated with the curve, i.e. the bit size
  of the order of the curve's coordinate field. This byte string is
  in little-endian order for Montgomery curves (curve types
  `PSA_ECC_FAMILY_CURVEXXX`), and in big-endian order for Weierstrass
  curves (curve types `PSA_ECC_FAMILY_SECTXXX`, `PSA_ECC_FAMILY_SECPXXX`
  and `PSA_ECC_FAMILY_BRAINPOOL_PXXX`).
  For Weierstrass curves, this is the content of the `privateKey` field of
  the `ECPrivateKey` format defined by RFC 5915.  For Montgomery curves,
  the format is defined by RFC 7748, and output is masked according to §5.
  For twisted Edwards curves, the private key is as defined by RFC 8032
  (a 32-byte string for Edwards25519, a 57-byte string for Edwards448).
  - For Diffie-Hellman key exchange key pairs (key types for which
  #PSA_KEY_TYPE_IS_DH_KEY_PAIR is true), the
  format is the representation of the private key `x` as a big-endian byte
  string. The length of the byte string is the private key size in bytes
  (leading zeroes are not stripped).
  - For public keys (key types for which #PSA_KEY_TYPE_IS_PUBLIC_KEY is
  true), the format is the same as for psa_export_public_key().

  The policy on the key must have the usage flag #PSA_KEY_USAGE_EXPORT set.

  </details>

  **C implementation:** [psa_crypto.c:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1507)

  Source: [crypto.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-668) · [LMX adapter: crypto.lm2:12719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12719) · [crypto.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-756) · [LMX adapter: crypto.lm2:12719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12719)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_36428e07a814dc8a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L12759)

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

  **Call shape [`psa_export_public_key`](../../docs/core_catalog/bindings/crypto.lm2#L12759):**

  ```lm2
  crypto\mbedtls\psa_export_public_key(input_key input_data input_data_size input_data_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The output of this function can be passed to psa_import_key() to
  create an object that is equivalent to the public key.

  This specification supports a single format for each key type.
  Implementations may support other formats as long as the standard
  format is supported. Implementations that support other formats
  should ensure that the formats are clearly unambiguous so as to
  minimize the risk that an invalid input is accidentally interpreted
  according to a different format.

  For standard key types, the output format is as follows:
  - For RSA public keys (#PSA_KEY_TYPE_RSA_PUBLIC_KEY), the DER encoding of
  the representation defined by RFC 3279 §2.3.1 as `RSAPublicKey`.
  ```
  RSAPublicKey ::= SEQUENCE {
  modulus            INTEGER,    -- n
  publicExponent     INTEGER  }  -- e
  ```
  - For elliptic curve keys on a twisted Edwards curve (key types for which
  #PSA_KEY_TYPE_IS_ECC_PUBLIC_KEY is true and #PSA_KEY_TYPE_ECC_GET_FAMILY
  returns #PSA_ECC_FAMILY_TWISTED_EDWARDS), the public key is as defined
  by RFC 8032
  (a 32-byte string for Edwards25519, a 57-byte string for Edwards448).
  - For other elliptic curve public keys (key types for which
  #PSA_KEY_TYPE_IS_ECC_PUBLIC_KEY is true), the format is the uncompressed
  representation defined by SEC1 §2.3.3 as the content of an ECPoint.
  Let `m` be the bit size associated with the curve, i.e. the bit size of
  `q` for a curve over `F_q`. The representation consists of:
  - The byte 0x04;
  - `x_P` as a `ceiling(m/8)`-byte string, big-endian;
  - `y_P` as a `ceiling(m/8)`-byte string, big-endian.
  - For Diffie-Hellman key exchange public keys (key types for which
  #PSA_KEY_TYPE_IS_DH_PUBLIC_KEY is true),
  the format is the representation of the public key `y = g^x mod p` as a
  big-endian byte string. The length of the byte string is the length of the
  base prime `p` in bytes.

  Exporting a public key object or the public part of a key pair is
  always permitted, regardless of the key's usage flags.

  </details>

  **C implementation:** [psa_crypto.c:1622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1622)

  Source: [crypto.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-761) · [LMX adapter: crypto.lm2:12719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12719) · [crypto.h:831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-831) · [LMX adapter: crypto.lm2:12719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12719)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3f32d77fd54bfc62).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L24112)

  **Call shape [`psa_extend_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L24112):**

  ```lm2
  crypto\mbedtls\psa_extend_key_usage_flags(input_usage_flags)
  ```

  **Implementation in header:** [crypto_struct.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-383) · [LMX adapter: crypto.lm2:24107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24107)

  Source: [crypto_struct.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-383) · [LMX adapter: crypto.lm2:24107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c6d82173d48f20e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L14459)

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

  **Call shape [`psa_generate_key`](../../docs/core_catalog/bindings/crypto.lm2#L14459):**

  ```lm2
  crypto\mbedtls\psa_generate_key(input_attributes input_key)
  ```

  <a id="worked-capi_5eab350cca19aac6"></a>
  **LMX example · `psa_generate_key`**

  Call `psa_generate_key` once and compare the status with the one expected for this case.

  ```lm2
  crypto\mbedtls\psa_status_t: observed := crypto\mbedtls\psa_generate_key(attributes key)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  The key is generated randomly.
  Its location, usage policy, type and size are taken from `attributes.`

  Implementations must reject an attempt to generate a key of size 0.

  The following type-specific considerations apply:
  - For RSA keys (#PSA_KEY_TYPE_RSA_KEY_PAIR),
  the public exponent is 65537.
  The modulus is a product of two probabilistic primes
  between 2^{n-1} and 2^n where n is the bit size specified in the
  attributes.

  0 on failure.

  note: This function is equivalent to calling psa_generate_key_custom()
  with the custom production parameters #PSA_CUSTOM_KEY_PARAMETERS_INIT
  and `custom_data_length == 0` (i.e. `custom_data` is empty).

  </details>

  **C implementation:** [psa_crypto.c:8361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8361)

  Source: [crypto.h:4199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4199) · [LMX adapter: crypto.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14440) · [crypto.h:4247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4247) · [LMX adapter: crypto.lm2:14440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14440)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5eab350cca19aac6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L14405)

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

  **Call shape [`psa_generate_key_custom`](../../docs/core_catalog/bindings/crypto.lm2#L14405):**

  ```lm2
  crypto\mbedtls\psa_generate_key_custom(input_attributes input_custom input_custom_data input_custom_data_length input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See the description of psa_generate_key() for the operation of this
  function with the default production parameters. In addition, this function
  supports the following production customizations, described in more detail
  in the documentation of ::psa_custom_key_parameters_t:

  - RSA keys: generation with a custom public exponent.

  0 on failure.

  note: This function is experimental and may change in future minor
  versions of Mbed TLS.

  </details>

  **C implementation:** [psa_crypto.c:8258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8258)

  Source: [crypto.h:4250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4250) · [LMX adapter: crypto.lm2:14378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14378) · [crypto.h:4300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4300) · [LMX adapter: crypto.lm2:14378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d3d09de78b4b7f7a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14435)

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

  **Call shape [`psa_generate_key_ext`](../../docs/core_catalog/bindings/crypto.lm2#L14435):**

  ```lm2
  crypto\mbedtls\psa_generate_key_ext(input_attributes input_params input_params_data_length input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  0 on failure.

  note:
  This is a deprecated variant of psa_key_derivation_output_key_custom().
  It is equivalent except that the associated variable-length data
  is passed in `params->data` instead of a separate parameter.
  This function will be removed in a future version of Mbed TLS.

  </details>

  **C implementation:** [psa_crypto.c:8349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-8349)

  Source: [crypto.h:4312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4312) · [LMX adapter: crypto.lm2:14410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14410) · [crypto.h:4357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-4357) · [LMX adapter: crypto.lm2:14410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6ddab44e2b96875).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L14373)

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

  Example license — Apache-2.0.

  **Call shape [`psa_import_key`](../../docs/core_catalog/bindings/crypto.lm2#L14373):**

  ```lm2
  crypto\mbedtls\psa_import_key(input_attributes input_data input_data_length input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function supports any output from psa_export_key(). Refer to the
  documentation of psa_export_public_key() for the format of public keys
  and to the documentation of psa_export_key() for the format for
  other key types.

  The key data determines the key size. The attributes may optionally
  specify a key size; in this case it must match the size determined
  from the key data. A key size of 0 in `attributes` indicates that
  the key size is solely determined by the key data.

  Implementations must reject an attempt to import a key of size 0.

  This specification supports a single format for each key type.
  Implementations may support other formats as long as the standard
  format is supported. Implementations that support other formats
  should ensure that the formats are clearly unambiguous so as to
  minimize the risk that an invalid input is accidentally interpreted
  according to a different format.

  data buffer.
  If the key size in `attributes` is nonzero,
  it must be equal to the size from `data.`
  0 on failure.

  </details>

  **C implementation:** [psa_crypto.c:2077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-2077)

  Source: [crypto.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-590) · [LMX adapter: crypto.lm2:14343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14343) · [crypto.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-661) · [LMX adapter: crypto.lm2:14343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-14343)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a9a7e5029f3f69e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L12689)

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

  **Call shape [`psa_open_key`](../../docs/core_catalog/bindings/crypto.lm2#L12689):**

  ```lm2
  crypto\mbedtls\psa_open_key(input_key input_handle)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open a handle to a persistent key. A key is persistent if it was created
  with a lifetime other than #PSA_KEY_LIFETIME_VOLATILE. A persistent key
  always has a nonzero key identifier, set with psa_set_key_id() when
  creating the key. Implementations may provide additional pre-provisioned
  keys that can be opened with psa_open_key(). Such keys have an application
  key identifier in the vendor range, as documented in the description of
  #psa_key_id_t.

  The application must eventually close the handle with psa_close_key() or
  psa_destroy_key() to release associated resources. If the application dies
  without calling one of these functions, the implementation should perform
  the equivalent of a call to psa_close_key().

  Some implementations permit an application to open the same key multiple
  times. If this is successful, each call to psa_open_key() will return a
  different key handle.

  key is not a valid persistent key identifier.

  note: This API is not part of the PSA Cryptography API Release 1.0.0
  specification. It was defined in the 1.0 Beta 3 version of the
  specification but was removed in the 1.0.0 released version. This API is
  kept for the time being to not break applications relying on it. It is not
  deprecated yet but will be in the near future.

  note: Applications that rely on opening a key multiple times will not be
  portable to implementations that only permit a single key handle to be
  opened. See also :ref:\`key-handles\`.

  </details>

  **C implementation:** [psa_crypto_slot_management.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-993)

  Source: [crypto_compat.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-46) · [LMX adapter: crypto.lm2:12670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12670) · [crypto_compat.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-106) · [LMX adapter: crypto.lm2:12670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12670)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_175459306a2ac958).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L11528)

  Remove non-essential copies of key material from memory.

  **Result:** #PSA_SUCCESS
  The key material will have been removed from memory if it is not
  currently required.
  #PSA_ERROR_INVALID_ARGUMENT
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_purge_key`](../../docs/core_catalog/bindings/crypto.lm2#L11528):**

  ```lm2
  crypto\mbedtls\psa_purge_key(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the key identifier designates a volatile key, this functions does not do
  anything and returns successfully.

  If the key identifier designates a persistent key, then this function will
  free all resources associated with the key in volatile memory. The key
  data in persistent storage is not affected and the key can still be used.

  key is not a valid key identifier.

  </details>

  **C implementation:** [psa_crypto_slot_management.c:1062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-1062)

  Source: [crypto.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-416) · [LMX adapter: crypto.lm2:11501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11501) · [crypto.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-437) · [LMX adapter: crypto.lm2:11501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b3272164aee9fc17).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `attributes`, `key`, `owner` | The attributes object receives PSA key properties; owner sets the service-key-ID owner. |
| `alg`, `alg2`, `bits`, `type`, `usage_flags` | Algorithms, key width in bits, type and permitted operations use the corresponding PSA constants. |
| `lifetime`, `slot_number`, `data`, `data_length` | Lifetime/slot selects storage; domain parameters use a buffer with a byte length. |

- [`crypto\mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L20325)

  Set the owner identifier of a key.

  **Call shape [`mbedtls_set_key_owner_id`](../../docs/core_catalog/bindings/crypto.lm2#L20325):**

  ```lm2
  crypto\mbedtls\mbedtls_set_key_owner_id(input_attributes input_owner)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When key identifiers encode key owner identifiers, psa_set_key_id() does
  not allow to define in key attributes the owner of volatile keys as
  psa_set_key_id() enforces the key to be persistent.

  This function allows to set in key attributes the owner identifier of a
  key. It is intended to be used for volatile keys. For persistent keys,
  it is recommended to use the PSA Cryptography API psa_set_key_id() to define
  the owner of a key.

  </details>

  **Implementation in header:** [crypto_struct.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-357) · [LMX adapter: crypto.lm2:20318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20318)

  Source: [crypto.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-152) · [LMX adapter: crypto.lm2:20318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20318) · [crypto.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-166) · [LMX adapter: crypto.lm2:20318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20318)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_921becc629760384).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L20362)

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

  Example license — Apache-2.0.

  **Call shape [`psa_set_key_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L20362):**

  ```lm2
  crypto\mbedtls\psa_set_key_algorithm(input_attributes input_alg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The permitted algorithm policy of a key encodes which algorithm or
  algorithms are permitted to be used with this key. The following
  algorithm policies are supported:
  - 0 does not allow any cryptographic operation with the key. The key
  may be used for non-cryptographic actions such as exporting (if
  permitted by the usage flags).
  - An algorithm value permits this particular algorithm.
  - An algorithm wildcard built from #PSA_ALG_ANY_HASH allows the specified
  signature scheme with any hash algorithm.
  - An algorithm built from #PSA_ALG_AT_LEAST_THIS_LENGTH_MAC allows
  any MAC algorithm from the same base class (e.g. CMAC) which
  generates/verifies a MAC length greater than or equal to the length
  encoded in the wildcard algorithm.
  - An algorithm built from #PSA_ALG_AEAD_WITH_AT_LEAST_THIS_LENGTH_TAG
  allows any AEAD algorithm from the same base class (e.g. CCM) which
  generates/verifies a tag length greater than or equal to the length
  encoded in the wildcard algorithm.

  This function overwrites any algorithm policy
  previously set in `attributes.`

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate each of its arguments exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-407) · [LMX adapter: crypto.lm2:20355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20355)

  Source: [crypto.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-259) · [LMX adapter: crypto.lm2:20355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20355) · [crypto.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-289) · [LMX adapter: crypto.lm2:20355](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6308fe37ce21fcce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L20442)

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

  Example license — Apache-2.0.

  **Call shape [`psa_set_key_bits`](../../docs/core_catalog/bindings/crypto.lm2#L20442):**

  ```lm2
  crypto\mbedtls\psa_set_key_bits(input_attributes input_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function overwrites any key size previously set in `attributes.`

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate each of its arguments exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-431) · [LMX adapter: crypto.lm2:20434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20434)

  Source: [crypto.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-324) · [LMX adapter: crypto.lm2:20434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20434) · [crypto.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-338) · [LMX adapter: crypto.lm2:20434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1f5095376cf0030).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L20417)

  Set domain parameters for a key.

  **Result:** #PSA_SUCCESS \emptydescription
  #PSA_ERROR_NOT_SUPPORTED \emptydescription

  **Call shape [`psa_set_key_domain_parameters`](../../docs/core_catalog/bindings/crypto.lm2#L20417):**

  ```lm2
  crypto\mbedtls\psa_set_key_domain_parameters(input_attributes input_type input_data input_data_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: Mbed TLS no longer supports any domain parameters.
  This function only does the equivalent of
  psa_set_key_type() and will be removed in a future version
  of the library.

  </details>

  **Implementation in header:** [crypto_compat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-180) · [LMX adapter: crypto.lm2:20404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20404)

  Source: [crypto_compat.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-164) · [LMX adapter: crypto.lm2:20404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20404) · [crypto_compat.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-180) · [LMX adapter: crypto.lm2:20404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20404)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8ee265c43da89e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L20351)

  Declare the enrollment algorithm for a key.

  **Call shape [`psa_set_key_enrollment_algorithm`](../../docs/core_catalog/bindings/crypto.lm2#L20351):**

  ```lm2
  crypto\mbedtls\psa_set_key_enrollment_algorithm(input_attributes input_alg2)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An operation on a key may indifferently use the algorithm set with
  psa_set_key_algorithm() or with this function.

  warning: Setting an enrollment algorithm is not recommended, because
  using the same key with different algorithms can allow some
  attacks based on arithmetic relations between different
  computations made with the same key, or can escalate harmless
  side channels into exploitable ones. Use this function only
  if it is necessary to support a protocol for which it has been
  verified that the usage of the key with multiple algorithms
  is safe.

  </details>

  **Implementation in header:** [crypto_extra.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-87) · [LMX adapter: crypto.lm2:20343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20343)

  Source: [crypto_extra.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-68) · [LMX adapter: crypto.lm2:20343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20343) · [crypto_extra.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-87) · [LMX adapter: crypto.lm2:20343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20343)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0c721f788f7ae8d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L20338)

  Declare a key as persistent and set its key identifier.

  **Call shape [`psa_set_key_id`](../../docs/core_catalog/bindings/crypto.lm2#L20338):**

  ```lm2
  crypto\mbedtls\psa_set_key_id(input_attributes input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the attribute structure currently declares the key as volatile (which
  is the default content of an attribute structure), this function sets
  the lifetime attribute to #PSA_KEY_LIFETIME_PERSISTENT.

  This function does not access storage, it merely stores the given
  value in the structure.
  The persistent key will be written to storage when the attribute
  structure is passed to a key creation function such as
  psa_import_key(), psa_generate_key(), psa_generate_key_custom(),
  psa_key_derivation_output_key(), psa_key_derivation_output_key_custom()
  or psa_copy_key().

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate each of its arguments exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-335) · [LMX adapter: crypto.lm2:20330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20330)

  Source: [crypto.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-124) · [LMX adapter: crypto.lm2:20330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20330) · [crypto.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-148) · [LMX adapter: crypto.lm2:20330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ffebab96f87c574).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L20375)

  Set the location of a persistent key.

  **Call shape [`psa_set_key_lifetime`](../../docs/core_catalog/bindings/crypto.lm2#L20375):**

  ```lm2
  crypto\mbedtls\psa_set_key_lifetime(input_attributes input_lifetime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  To make a key persistent, you must give it a persistent key identifier
  with psa_set_key_id(). By default, a key that has a persistent identifier
  is stored in the default storage area identifier by
  #PSA_KEY_LIFETIME_PERSISTENT. Call this function to choose a storage
  area, or to explicitly declare the key as volatile.

  This function does not access storage, it merely stores the given
  value in the structure.
  The persistent key will be written to storage when the attribute
  structure is passed to a key creation function such as
  psa_import_key(), psa_generate_key(), psa_generate_key_custom(),
  psa_key_derivation_output_key(), psa_key_derivation_output_key_custom()
  or psa_copy_key().

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate each of its arguments exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-364) · [LMX adapter: crypto.lm2:20367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20367)

  Source: [crypto.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-170) · [LMX adapter: crypto.lm2:20367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20367) · [crypto.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-196) · [LMX adapter: crypto.lm2:20367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20367)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78a813d9f2ede865).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L20387)

  Choose the slot number where a key is stored.

  **Call shape [`psa_set_key_slot_number`](../../docs/core_catalog/bindings/crypto.lm2#L20387):**

  ```lm2
  crypto\mbedtls\psa_set_key_slot_number(input_attributes input_slot_number)
  ```

  <a id="worked-capi_8f3143edf734a7dc"></a>
  **LMX example · `psa_set_key_slot_number`**

  Call `psa_set_key_slot_number` only after a settings change.

  ```lm2
  if: settingsChanged
      crypto\mbedtls\psa_set_key_slot_number(attributes slot_number)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  This function declares a slot number in the specified attribute
  structure.

  A slot number is only meaningful for keys that are stored in a secure
  element. It is up to the secure element driver to decide how PSA slot
  numbers map to any other interface that the secure element may have.

  note: Setting a slot number in key attributes for a key creation can
  cause the following errors when creating the key:
  - #PSA_ERROR_NOT_SUPPORTED if the selected secure element does
  not support choosing a specific slot number.
  - #PSA_ERROR_NOT_PERMITTED if the caller is not permitted to
  choose slot numbers in general or to choose this specific slot.
  - #PSA_ERROR_INVALID_ARGUMENT if the chosen slot number is not
  valid in general or not valid for this specific key.
  - #PSA_ERROR_ALREADY_EXISTS if there is already a key in the
  selected slot.

  </details>

  **Implementation in header:** [crypto_extra.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-157) · [LMX adapter: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20380)

  Source: [crypto_extra.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-134) · [LMX adapter: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20380) · [crypto_extra.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_extra.h&lang=en#line-157) · [LMX adapter: crypto.lm2:20380](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20380)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8f3143edf734a7dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L20399)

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

  Example license — Apache-2.0.

  **Call shape [`psa_set_key_type`](../../docs/core_catalog/bindings/crypto.lm2#L20399):**

  ```lm2
  crypto\mbedtls\psa_set_key_type(input_attributes input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function overwrites any key type
  previously set in `attributes.`

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate each of its arguments exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-419) · [LMX adapter: crypto.lm2:20392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20392)

  Source: [crypto.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-306) · [LMX adapter: crypto.lm2:20392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20392) · [crypto.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-320) · [LMX adapter: crypto.lm2:20392](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20392)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2f72625e999e0a93).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L20429)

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

  Example license — Apache-2.0.

  **Call shape [`psa_set_key_usage_flags`](../../docs/core_catalog/bindings/crypto.lm2#L20429):**

  ```lm2
  crypto\mbedtls\psa_set_key_usage_flags(input_attributes input_usage_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Usage flags are part of a key's usage policy. They encode what
  kind of operations are permitted on the key. For more details,
  refer to the documentation of the type #psa_key_usage_t.

  This function overwrites any usage flags
  previously set in `attributes.`

  This function may be declared as `static` (i.e. without external
  linkage). This function may be provided as a function-like macro,
  but in this case it must evaluate each of its arguments exactly once.

  </details>

  **Implementation in header:** [crypto_struct.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-394) · [LMX adapter: crypto.lm2:20422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20422)

  Source: [crypto.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-227) · [LMX adapter: crypto.lm2:20422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20422) · [crypto.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-243) · [LMX adapter: crypto.lm2:20422](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-20422)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c563c077f97f186).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`handle` is closed with psa_close_key; `key` is destroyed with psa_destroy_key. These are distinct operations on a handle and the key itself.

- [`crypto\psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L22314)

  Close a key handle.

  **Result:** #PSA_SUCCESS
  #PSA_ERROR_INVALID_HANDLE
  #PSA_ERROR_COMMUNICATION_FAILURE \emptydescription
  #PSA_ERROR_CORRUPTION_DETECTED \emptydescription
  #PSA_ERROR_BAD_STATE
  The library has not been previously initialized by psa_crypto_init().
  It is implementation-dependent whether a failure to initialize
  results in this error code.

  **Call shape [`psa_close_key`](../../docs/core_catalog/bindings/crypto.lm2#L22314):**

  ```lm2
  crypto\mbedtls\psa_close_key(input_handle)
  ```

  <a id="worked-capi_dfd2c111724eb6f1"></a>
  **LMX example · `psa_close_key`**

  Call `psa_close_key` once and compare the status with the one expected for this case.

  ```lm2
  crypto\mbedtls\psa_status_t: observed := crypto\mbedtls\psa_close_key(handle)
  int: matched := observed = expectedStatus
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  <details>
  <summary>Details from the library documentation</summary>

  If the handle designates a volatile key, this will destroy the key material
  and free all associated resources, just like psa_destroy_key().

  If this is the last open handle to a persistent key, then closing the handle
  will free all resources associated with the key in volatile memory. The key
  data in persistent storage is not affected and can be opened again later
  with a call to psa_open_key().

  Closing the key handle makes the handle invalid, and the key handle
  must not be used again by the application.

  handle was a valid handle or `0.` It is now closed.
  handle is not a valid handle nor `0.`

  note: This API is not part of the PSA Cryptography API Release 1.0.0
  specification. It was defined in the 1.0 Beta 3 version of the
  specification but was removed in the 1.0.0 released version. This API is
  kept for the time being to not break applications relying on it. It is not
  deprecated yet but will be in the near future.

  note: If the key handle was used to set up an active
  :ref:\`multipart operation <multipart-operations>\`, then closing the
  key handle can cause the multipart operation to fail. Applications should
  maintain the key handle until after the multipart operation has finished.

  </details>

  **C implementation:** [psa_crypto_slot_management.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_slot_management.c&lang=en#line-1021)

  Source: [crypto_compat.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-109) · [LMX adapter: crypto.lm2:22304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22304) · [crypto_compat.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_compat.h&lang=en#line-147) · [LMX adapter: crypto.lm2:22304](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22304)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfd2c111724eb6f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L11519)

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

  Example license — Apache-2.0.

  **Call shape [`psa_destroy_key`](../../docs/core_catalog/bindings/crypto.lm2#L11519):**

  ```lm2
  crypto\mbedtls\psa_destroy_key(input_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function destroys a key from both volatile
  memory and, if applicable, non-volatile storage. Implementations shall
  make a best effort to ensure that the key material cannot be recovered.

  This function also erases any metadata such as policies and frees
  resources associated with the key.

  If a key is currently in use in a multipart operation, then destroying the
  key will cause the multipart operation to fail.

  key was a valid identifier and the key material that it
  referred to has been erased. Alternatively, `key` is `0.`
  key is not a valid identifier nor `0.`

  warning: We can only guarantee that the the key material will
  eventually be wiped from memory. With threading enabled
  and during concurrent execution, copies of the key material may
  still exist until all threads have finished using the key.

  </details>

  **C implementation:** [psa_crypto.c:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto.c&lang=en#line-1280)

  Source: [crypto.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-532) · [LMX adapter: crypto.lm2:11501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11501) · [crypto.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-582) · [LMX adapter: crypto.lm2:11501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d116f3a57e2e9c8).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

Init functions take no arguments and return an empty attributes/policy value. In reset, `attributes` is the mutable object whose properties are cleared.

- [`crypto\psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L21975)

  Return an initial value for a key attributes structure.

  **Call shape [`psa_key_attributes_init`](../../docs/core_catalog/bindings/crypto.lm2#L21975):**

  ```lm2
  crypto\mbedtls\psa_key_attributes_init()
  ```

  <a id="worked-capi_25848a56a473e3c9"></a>
  **LMX example · `psa_key_attributes_init`**

  Collect the inputs of `psa_key_attributes_init` in one method description.

  ```lm2
  ReadPsaKeyAttributesInit:
      return: crypto\mbedtls\psa_key_attributes_t
      run:
          return: crypto\mbedtls\psa_key_attributes_init()
  ```

  Calling `run` yields a `psa_key_attributes_t` value that another method of the same input type can receive.

  **Implementation in header:** [crypto_struct.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-329) · [LMX adapter: crypto.lm2:21969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21969)

  Source: [crypto.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-120) · [LMX adapter: crypto.lm2:21969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21969) · [crypto.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-122) · [LMX adapter: crypto.lm2:21969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25848a56a473e3c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L22063)

  **Call shape [`psa_key_policy_init`](../../docs/core_catalog/bindings/crypto.lm2#L22063):**

  ```lm2
  crypto\mbedtls\psa_key_policy_init()
  ```

  **Implementation in header:** [crypto_struct.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-276) · [LMX adapter: crypto.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22058)

  Source: [crypto_struct.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto_struct.h&lang=en#line-276) · [LMX adapter: crypto.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22058)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_498dc6b67f4b294c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L24087)

  Reset a key attribute structure to a freshly initialized state.

  **Call shape [`psa_reset_key_attributes`](../../docs/core_catalog/bindings/crypto.lm2#L24087):**

  ```lm2
  crypto\mbedtls\psa_reset_key_attributes(input_attributes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You must initialize the attribute structure as described in the
  documentation of the type #psa_key_attributes_t before calling this
  function. Once the structure has been initialized, you may call this
  function at any time.

  This function frees any auxiliary resources that the structure
  may contain.

  </details>

  **C implementation:** [psa_crypto_client.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpsa_crypto_client.c&lang=en#line-17)

  Source: [crypto.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-396) · [LMX adapter: crypto.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24076) · [crypto.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fpsa%2Fcrypto.h&lang=en#line-408) · [LMX adapter: crypto.lm2:24076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24076)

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

- [`crypto\crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7525)

  **Call shape [`crypto_kem_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7525):**

  ```lm2
  crypto\libsodium\crypto_kem_ciphertextbytes()
  ```

  **C implementation:** [crypto_kem.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-16)

  Source: [crypto_kem.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_ed5b587a38202c0c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L4069)

  **Call shape [`crypto_kem_dec`](../../docs/core_catalog/bindings/crypto.lm2#L4069):**

  ```lm2
  crypto\libsodium\crypto_kem_dec(input_ss input_ct input_sk)
  ```

  **C implementation:** [crypto_kem.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-59)

  Source: [crypto_kem.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-62) · [LMX adapter: crypto.lm2:4059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4059)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_cf7dc0358fbc897f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4943)

  **Call shape [`crypto_kem_enc`](../../docs/core_catalog/bindings/crypto.lm2#L4943):**

  ```lm2
  crypto\libsodium\crypto_kem_enc(input_ct input_ss input_pk)
  ```

  **C implementation:** [crypto_kem.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-53)

  Source: [crypto_kem.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-57) · [LMX adapter: crypto.lm2:4933](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4933)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2ce5feaa4a4b782f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8630)

  **Call shape [`crypto_kem_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L8630):**

  ```lm2
  crypto\libsodium\crypto_kem_keypair(input_pk input_sk)
  ```

  **C implementation:** [crypto_kem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-47)

  Source: [crypto_kem.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-53) · [LMX adapter: crypto.lm2:8599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-8599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5de46926a51e1e7f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7530)

  **Call shape [`crypto_kem_mlkem768_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7530):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_ciphertextbytes()
  ```

  **C implementation:** [kem_mlkem768.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-17)

  Source: [crypto_kem_mlkem768.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b748aa34f98f4f3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6377)

  **Call shape [`crypto_kem_mlkem768_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6377):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_dec(input_ss input_ct input_sk)
  ```

  **C implementation:** [kem_mlkem768.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-60)

  Source: [crypto_kem_mlkem768.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-61) · [LMX adapter: crypto.lm2:6365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7a6c23682ed7acc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6312)

  **Call shape [`crypto_kem_mlkem768_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6312):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_enc(input_ct input_ss input_pk)
  ```

  **C implementation:** [kem_mlkem768.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-47)

  Source: [crypto_kem_mlkem768.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-47) · [LMX adapter: crypto.lm2:6300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6300)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_73cc8b943eab5831).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6331)

  **Call shape [`crypto_kem_mlkem768_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6331):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_enc_deterministic(input_ct input_ss input_pk input_seed)
  ```

  **C implementation:** [kem_mlkem768.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-53)

  Source: [crypto_kem_mlkem768.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-54) · [LMX adapter: crypto.lm2:6317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_103a5f7c66edaf53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6360)

  **Call shape [`crypto_kem_mlkem768_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6360):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_keypair(input_pk input_sk)
  ```

  **C implementation:** [kem_mlkem768.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-41)

  Source: [crypto_kem_mlkem768.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-42) · [LMX adapter: crypto.lm2:6352](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_0fdce1470adf3ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7535)

  **Call shape [`crypto_kem_mlkem768_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7535):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_publickeybytes()
  ```

  **C implementation:** [kem_mlkem768.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-5)

  Source: [crypto_kem_mlkem768.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5c8c3cd9a31e69ae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7540)

  **Call shape [`crypto_kem_mlkem768_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7540):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_secretkeybytes()
  ```

  **C implementation:** [kem_mlkem768.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-11)

  Source: [crypto_kem_mlkem768.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b8596708f69e6302).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6347)

  **Call shape [`crypto_kem_mlkem768_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6347):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [kem_mlkem768.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-35)

  Source: [crypto_kem_mlkem768.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_f34c612a1c149b22).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7545)

  **Call shape [`crypto_kem_mlkem768_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7545):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_seedbytes()
  ```

  **C implementation:** [kem_mlkem768.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-29)

  Source: [crypto_kem_mlkem768.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_96bec7459757ed16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7550)

  **Call shape [`crypto_kem_mlkem768_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7550):**

  ```lm2
  crypto\libsodium\crypto_kem_mlkem768_sharedsecretbytes()
  ```

  **C implementation:** [kem_mlkem768.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fmlkem768%2Fkem_mlkem768.c&lang=en#line-23)

  Source: [crypto_kem_mlkem768.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_mlkem768.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b0608a8673f2283a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6653)

  **Call shape [`crypto_kem_primitive`](../../docs/core_catalog/bindings/crypto.lm2#L6653):**

  ```lm2
  crypto\libsodium\crypto_kem_primitive()
  ```

  **C implementation:** [crypto_kem.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-34)

  Source: [crypto_kem.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-45) · [LMX adapter: crypto.lm2:6623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6623)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_60c050c7625725ca).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7555)

  **Call shape [`crypto_kem_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7555):**

  ```lm2
  crypto\libsodium\crypto_kem_publickeybytes()
  ```

  **C implementation:** [crypto_kem.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-4)

  Source: [crypto_kem.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_26e1642efecc152f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7560)

  **Call shape [`crypto_kem_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7560):**

  ```lm2
  crypto\libsodium\crypto_kem_secretkeybytes()
  ```

  **C implementation:** [crypto_kem.c:10](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-10)

  Source: [crypto_kem.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_b4c08504ed965d12).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4986)

  **Call shape [`crypto_kem_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L4986):**

  ```lm2
  crypto\libsodium\crypto_kem_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [crypto_kem.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-40)

  Source: [crypto_kem.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-48) · [LMX adapter: crypto.lm2:4947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-4947)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_4b8e12107d1e6f3b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7565)

  **Call shape [`crypto_kem_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7565):**

  ```lm2
  crypto\libsodium\crypto_kem_seedbytes()
  ```

  <a id="worked-capi_baa304d239a9b5b6"></a>
  **LMX example · `crypto_kem_seedbytes`**

  How much space does a hexadecimal display of `crypto_kem_seedbytes()` bytes take?

  ```lm2
  size_t: bytes := crypto\libsodium\crypto_kem_seedbytes()
  size_t: hexDigits := bytes * 2
  ```

  One byte gives two digits. For 32 bytes the display takes 64 characters.

  **C implementation:** [crypto_kem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-28)

  Source: [crypto_kem.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-41) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_baa304d239a9b5b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7570)

  **Call shape [`crypto_kem_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7570):**

  ```lm2
  crypto\libsodium\crypto_kem_sharedsecretbytes()
  ```

  **C implementation:** [crypto_kem.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fcrypto_kem.c&lang=en#line-22)

  Source: [crypto_kem.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem.h&lang=en#line-37) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_386499b5508372e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7575)

  **Call shape [`crypto_kem_xwing_ciphertextbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7575):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_ciphertextbytes()
  ```

  **C implementation:** [kem_xwing.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-66)

  Source: [crypto_kem_xwing.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-25) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_bf8bf6376330ead4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6457)

  **Call shape [`crypto_kem_xwing_dec`](../../docs/core_catalog/bindings/crypto.lm2#L6457):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_dec(input_ss input_ct input_sk)
  ```

  **C implementation:** [kem_xwing.c:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-170)

  Source: [crypto_kem_xwing.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-60) · [LMX adapter: crypto.lm2:6445](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6445)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_e249b994dbd2e30a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6393)

  **Call shape [`crypto_kem_xwing_enc`](../../docs/core_catalog/bindings/crypto.lm2#L6393):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_enc(input_ct input_ss input_pk)
  ```

  **C implementation:** [kem_xwing.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-155)

  Source: [crypto_kem_xwing.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-47) · [LMX adapter: crypto.lm2:6382](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6382)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c14754f4454be148).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6411)

  **Call shape [`crypto_kem_xwing_enc_deterministic`](../../docs/core_catalog/bindings/crypto.lm2#L6411):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_enc_deterministic(input_ct input_ss input_pk input_seed)
  ```

  **C implementation:** [kem_xwing.c:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-118)

  Source: [crypto_kem_xwing.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-53) · [LMX adapter: crypto.lm2:6398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_083a3b5cf25a3772).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6440)

  **Call shape [`crypto_kem_xwing_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6440):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_keypair(input_pk input_sk)
  ```

  **C implementation:** [kem_xwing.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-105)

  Source: [crypto_kem_xwing.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-42) · [LMX adapter: crypto.lm2:6432](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6432)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_955b1af980cf9e49).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7580)

  **Call shape [`crypto_kem_xwing_publickeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7580):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_publickeybytes()
  ```

  **C implementation:** [kem_xwing.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-54)

  Source: [crypto_kem_xwing.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-17) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_5f5bcde4486fcaab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7585)

  **Call shape [`crypto_kem_xwing_secretkeybytes`](../../docs/core_catalog/bindings/crypto.lm2#L7585):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_secretkeybytes()
  ```

  **C implementation:** [kem_xwing.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-60)

  Source: [crypto_kem_xwing.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-21) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_384428c86de8222f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6427)

  **Call shape [`crypto_kem_xwing_seed_keypair`](../../docs/core_catalog/bindings/crypto.lm2#L6427):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_seed_keypair(input_pk input_sk input_seed)
  ```

  **C implementation:** [kem_xwing.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-84)

  Source: [crypto_kem_xwing.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-36) · [LMX adapter: crypto.lm2:6416](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6416)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c44e11a3866f420b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7590)

  **Call shape [`crypto_kem_xwing_seedbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7590):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_seedbytes()
  ```

  **C implementation:** [kem_xwing.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-78)

  Source: [crypto_kem_xwing.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-33) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_93c3381bc75052d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7595)

  **Call shape [`crypto_kem_xwing_sharedsecretbytes`](../../docs/core_catalog/bindings/crypto.lm2#L7595):**

  ```lm2
  crypto\libsodium\crypto_kem_xwing_sharedsecretbytes()
  ```

  **C implementation:** [kem_xwing.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fcrypto_kem%2Fxwing%2Fkem_xwing.c&lang=en#line-72)

  Source: [crypto_kem_xwing.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Fcrypto_kem_xwing.h&lang=en#line-29) · [LMX adapter: crypto.lm2:6754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6754)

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

- [`crypto\mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L23769)

  This function releases and clears the specified key wrapping context and underlying cipher sub-context.

  **Call shape [`mbedtls_nist_kw_free`](../../docs/core_catalog/bindings/crypto.lm2#L23769):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free context

  </details>

  **C implementation:** [nist_kw.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-103)

  Source: [nist_kw.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-100) · [nist_kw.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-91) · [LMX adapter: crypto.lm2:23764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23764)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fec3a4431fd517da).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L23776)

  This function initializes the specified key wrapping context to make references valid and prepare the context for mbedtls_nist_kw_setkey() or mbedtls_nist_kw_free().

  **Call shape [`mbedtls_nist_kw_init`](../../docs/core_catalog/bindings/crypto.lm2#L23776):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [nist_kw.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-46)

  Source: [nist_kw.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-43) · [nist_kw.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-59) · [LMX adapter: crypto.lm2:23764](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23764)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4348fb2694c57fc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10263)

  The key wrapping checkup routine.

  **Result:** `0` on success.
  `1` on failure.

  **Call shape [`mbedtls_nist_kw_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10263):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_self_test(input_verbose)
  ```

  <a id="worked-capi_e823aa7929f9da55"></a>
  **LMX example · `mbedtls_nist_kw_self_test`**

  Run the NIST_KW self-test quietly.

  ```lm2
  int: verbose := 0
  int: status := crypto\mbedtls\mbedtls_nist_kw_self_test(verbose)
  int: passed := status = 0
  ```

  Status zero sets `passed` to 1. The original code remains available for diagnostics.

  **C implementation:** [nist_kw.c:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-584)

  Source: [nist_kw.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-153) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144) · [nist_kw.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-159) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e823aa7929f9da55).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L18545)

  This function initializes the key wrapping context set in the ctx parameter and sets the encryption key.

  **Result:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for any invalid input.
  `MBEDTLS_ERR_CIPHER_FEATURE_UNAVAILABLE` for 128-bit block ciphers
  which are not supported.
  cipher-specific error code on failure of the underlying cipher.

  **Call shape [`mbedtls_nist_kw_setkey`](../../docs/core_catalog/bindings/crypto.lm2#L18545):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_setkey(input_ctx input_cipher input_key input_keybits input_is_wrap)
  ```

  **C implementation:** [nist_kw.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-51)

  Source: [nist_kw.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-69) · [LMX adapter: crypto.lm2:18528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18528) · [nist_kw.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-85) · [LMX adapter: crypto.lm2:18528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_829d6f6424cb7fd6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L18575)

  This function decrypts a buffer using key wrapping.

  **Result:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for invalid input length.
  `MBEDTLS_ERR_CIPHER_AUTH_FAILED` for verification failure of the ciphertext.
  cipher-specific error code on failure of the underlying cipher.

  **Call shape [`mbedtls_nist_kw_unwrap`](../../docs/core_catalog/bindings/crypto.lm2#L18575):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_unwrap(input_ctx input_mode input_input input_in_len input_output input_out_len input_out_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  KW-AD as defined in SP 800-38F section 6.2
  KWP-AD as defined in SP 800-38F section 6.3

  </details>

  **C implementation:** [nist_kw.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-323)

  Source: [nist_kw.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-319) · [nist_kw.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-124) · [LMX adapter: crypto.lm2:18550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ca0270b9300e4117).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L18593)

  This function encrypts a buffer using key wrapping.

  **Result:** `0` on success.
  `MBEDTLS_ERR_CIPHER_BAD_INPUT_DATA` for invalid input length.
  cipher-specific error code on failure of the underlying cipher.

  **Call shape [`mbedtls_nist_kw_wrap`](../../docs/core_catalog/bindings/crypto.lm2#L18593):**

  ```lm2
  crypto\mbedtls\mbedtls_nist_kw_wrap(input_ctx input_mode input_input input_in_len input_output input_out_len input_out_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  KW-AE as defined in SP 800-38F section 6.2
  KWP-AE as defined in SP 800-38F section 6.3

  </details>

  **C implementation:** [nist_kw.c:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-129)

  Source: [nist_kw.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fnist_kw.c&lang=en#line-125) · [nist_kw.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fnist_kw.h&lang=en#line-99) · [LMX adapter: crypto.lm2:18550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18550)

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

- [`crypto\mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L18233)

  Perform an unsigned addition of MPIs: X = |A| + |B|

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_add_abs`](../../docs/core_catalog/bindings/crypto.lm2#L18233):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_abs(input_X input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unsigned addition: X = |A| + |B|  (HAC 14.7)

  </details>

  **C implementation:** [bignum.c:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1005)

  Source: [bignum.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1002) · [bignum.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-685) · [LMX adapter: crypto.lm2:18221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fcea906db8a0f111).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L18155)

  Perform a signed addition of an MPI and an integer: X = A + b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_add_int`](../../docs/core_catalog/bindings/crypto.lm2#L18155):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_int(input_X input_A input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Signed addition: X = A + b

  </details>

  **C implementation:** [bignum.c:1166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1166)

  Source: [bignum.c:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1163) · [bignum.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-742) · [LMX adapter: crypto.lm2:18143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_748c10f26a48f6fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18243)

  Perform a signed addition of MPIs: X = A + B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_add_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18243):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_add_mpi(input_X input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Signed addition: X = A + B

  </details>

  **C implementation:** [bignum.c:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1150)

  Source: [bignum.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1147) · [bignum.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-714) · [LMX adapter: crypto.lm2:18221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1373396492825af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22861)

  Return the number of bits up to and including the most significant bit of value `1.`

  **Result:** The number of bits up to and including the most
  significant bit of value `1.`

  **Call shape [`mbedtls_mpi_bitlen`](../../docs/core_catalog/bindings/crypto.lm2#L22861):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_bitlen(input_X)
  ```

  <a id="worked-capi_5feb1e07ff2962e4"></a>
  **LMX example · `mbedtls_mpi_bitlen`**

  Compare the result of `mbedtls_mpi_bitlen` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_mpi_bitlen(X)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  * \note         This is same as the one-based index of the most
  significant bit of value `1.`

  Return the number of bits

  </details>

  **C implementation:** [bignum.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-478)

  Source: [bignum.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-475) · [bignum.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-430) · [LMX adapter: crypto.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5feb1e07ff2962e4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L22842)

  Compare the absolute values of two MPIs.

  **Result:** `1` if `|X|` is greater than `|Y|`.
  \c -1 if `|X|` is lesser than `|Y|`.
  `0` if `|X|` is equal to `|Y|`.

  **Call shape [`mbedtls_mpi_cmp_abs`](../../docs/core_catalog/bindings/crypto.lm2#L22842):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_abs(input_X input_Y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compare unsigned values

  </details>

  **C implementation:** [bignum.c:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-899)

  Source: [bignum.c:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-896) · [bignum.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-631) · [LMX adapter: crypto.lm2:22833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22833)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_355462bba370480f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L13886)

  Compare an MPI with an integer.

  **Result:** `1` if `X` is greater than `z.`
  \c -1 if `X` is lesser than `z.`
  `0` if `X` is equal to `z.`

  **Call shape [`mbedtls_mpi_cmp_int`](../../docs/core_catalog/bindings/crypto.lm2#L13886):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_int(input_X input_z)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compare signed values

  </details>

  **C implementation:** [bignum.c:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-989)

  Source: [bignum.c:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-986) · [bignum.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-673) · [LMX adapter: crypto.lm2:13877](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13877)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7a36eed3e5225042).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22850)

  Compare two MPIs.

  **Result:** `1` if `X` is greater than `Y.`
  \c -1 if `X` is lesser than `Y.`
  `0` if `X` is equal to `Y.`

  **Call shape [`mbedtls_mpi_cmp_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22850):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_cmp_mpi(input_X input_Y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Compare signed values

  </details>

  **C implementation:** [bignum.c:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-940)

  Source: [bignum.c:937](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-937) · [bignum.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-643) · [LMX adapter: crypto.lm2:22833](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22833)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_11dec85cdef97aea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18138)

  Make a copy of an MPI.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_copy`](../../docs/core_catalog/bindings/crypto.lm2#L18138):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_copy(input_X input_Y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Copy the contents of Y into X.

  This function is not constant-time. Leading zeros in Y may be removed.

  Ensure that X does not shrink. This is not guaranteed by the public API,
  but some code in the bignum module might still rely on this property.

  note: The limb-buffer in the destination MPI is enlarged
  if necessary to hold the value in the source MPI.

  </details>

  **C implementation:** [bignum.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-307)

  Source: [bignum.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-299) · [bignum.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-293) · [LMX adapter: crypto.lm2:18128](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18128)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d339b68b0049f6d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L18359)

  Perform a division with remainder of an MPI by an integer: A = Q * b + R

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `b` equals zero.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_div_int`](../../docs/core_catalog/bindings/crypto.lm2#L18359):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_div_int(input_Q input_R input_A input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Division by int: A = Q * b + R

  </details>

  **C implementation:** [bignum.c:1521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1521)

  Source: [bignum.c:1518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1518) · [bignum.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-823) · [LMX adapter: crypto.lm2:18343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18343)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0aa474c5b82a2387).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18380)

  Perform a division with remainder of two MPIs: A = Q * B + R

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `B` equals zero.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_div_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18380):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_div_mpi(input_Q input_R input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Division by mbedtls_mpi: A = Q * B + R  (HAC 14.20)

  </details>

  **C implementation:** [bignum.c:1398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1398)

  Source: [bignum.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1395) · [bignum.h:802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-802) · [LMX adapter: crypto.lm2:18364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_95c298c7455e792f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L18320)

  Perform a modular exponentiation: X = A^E mod N

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `N` is negative or
  even, or if `E` is negative.
  Another negative error code on different kinds of failures.

  **Call shape [`mbedtls_mpi_exp_mod`](../../docs/core_catalog/bindings/crypto.lm2#L18320):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_exp_mod(input_X input_A input_E input_N input_prec_RR)
  ```

  **C implementation:** [bignum.c:1737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1737)

  Source: [bignum.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-883) · [LMX adapter: crypto.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18298) · [bignum.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-910) · [LMX adapter: crypto.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfe2b618e3f3969d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L18488)

  Fill an MPI with a number of random bytes.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on failure.

  **Call shape [`mbedtls_mpi_fill_random`](../../docs/core_catalog/bindings/crypto.lm2#L18488):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_fill_random(input_X input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL if `f_rng` doesn't need a context argument.

  note: The bytes obtained from the RNG are interpreted
  as a big-endian representation of an MPI; this can
  be relevant in applications like deterministic ECDSA.

  </details>

  **C implementation:** [bignum.c:1881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1881)

  Source: [bignum.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-914) · [LMX adapter: crypto.lm2:18474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18474) · [bignum.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-931) · [LMX adapter: crypto.lm2:18474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18474)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f937120edb841216).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L18200)

  Compute the greatest common divisor: G = gcd(A, B)

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_gcd`](../../docs/core_catalog/bindings/crypto.lm2#L18200):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_gcd(input_G input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Greatest common divisor: G = gcd(A, B)
  Wrapper around mbedtls_mpi_gcd_modinv() that removes its restrictions.

  </details>

  **C implementation:** [bignum.c:1825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1825)

  Source: [bignum.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1821) · [bignum.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-973) · [LMX adapter: crypto.lm2:18187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18187)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d0883fb0a8ea18b6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L18469)

  Generate a prime number.

  **Result:** `0` if successful, in which case `X` holds a
  probably prime number.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `nbits` is not between

  **Call shape [`mbedtls_mpi_gen_prime`](../../docs/core_catalog/bindings/crypto.lm2#L18469):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_gen_prime(input_X input_nbits input_flags input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  3 and #MBEDTLS_MPI_MAX_BITS.

  </details>

  **C implementation:** [bignum.c:2278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2278)

  Source: [bignum.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-1050) · [LMX adapter: crypto.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18451) · [bignum.h:1069](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-1069) · [LMX adapter: crypto.lm2:18451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_35b605587a604d9c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L18437)

  Enlarge an MPI to the specified number of limbs.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_grow`](../../docs/core_catalog/bindings/crypto.lm2#L18437):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_grow(input_X input_nblimbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Enlarge to the specified number of limbs

  note: This function does nothing if the MPI is
  already large enough.

  </details>

  **C implementation:** [bignum.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-209)

  Source: [bignum.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-206) · [bignum.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-261) · [LMX adapter: crypto.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e415d9c160193b5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L18293)

  Compute the modular inverse: X = A^-1 mod N

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_BAD_INPUT_DATA if `N` is less than
  or equal to one.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if `A` has no modular
  inverse with respect to `N.`

  **Call shape [`mbedtls_mpi_inv_mod`](../../docs/core_catalog/bindings/crypto.lm2#L18293):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_inv_mod(input_X input_A input_N)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Modular inverse: X = A^-1 mod N

  Wrapper around mbedtls_mpi_gcd_modinv_odd() that lifts its limitations.

  </details>

  **C implementation:** [bignum.c:2042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2042)

  Source: [bignum.c:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2037) · [bignum.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-988) · [LMX adapter: crypto.lm2:18277](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_39abd6dfe857908b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L22868)

  Return the number of bits of value `0` before the least significant bit of value `1.`

  **Result:** The number of bits of value `0` before the least significant
  bit of value `1` in `X.`

  **Call shape [`mbedtls_mpi_lsb`](../../docs/core_catalog/bindings/crypto.lm2#L22868):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lsb(input_X)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the number of less significant zero-bits

  note: This is the same as the zero-based index of
  the least significant bit of value `1.`

  </details>

  **C implementation:** [bignum.c:462](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-462)

  Source: [bignum.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-459) · [bignum.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-416) · [LMX adapter: crypto.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_402fde8346fad707).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L13905)

  Check if an MPI is less than the other in constant time.

  **Result:** 0 on success.
  MBEDTLS_ERR_MPI_BAD_INPUT_DATA if the allocated length of
  the two input MPIs is not the same.

  **Call shape [`mbedtls_mpi_lt_mpi_ct`](../../docs/core_catalog/bindings/crypto.lm2#L13905):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lt_mpi_ct(input_X input_Y input_ret)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  1 if `X` is less than `Y.`
  0 if `X` is greater than or equal to `Y.`

  Compare signed values in constant time

  </details>

  **C implementation:** [bignum.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-57)

  Source: [bignum.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-54) · [bignum.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-655) · [LMX adapter: crypto.lm2:13891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13891)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e81ccefa0a9816b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L18523)

  Perform a modular reduction with respect to an integer. r = A mod b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `b` equals zero.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `b` is negative.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mod_int`](../../docs/core_catalog/bindings/crypto.lm2#L18523):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mod_int(input_r input_A input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Modulo: r = A mod b

  </details>

  **C implementation:** [bignum.c:1565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1565)

  Source: [bignum.c:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1562) · [bignum.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-864) · [LMX adapter: crypto.lm2:18510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18510)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3e41074092fd2a68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18217)

  Perform a modular reduction. R = A mod B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_DIVISION_BY_ZERO if `B` equals zero.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `B` is negative.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mod_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18217):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mod_mpi(input_R input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Modulo: R = A mod B

  </details>

  **C implementation:** [bignum.c:1539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1539)

  Source: [bignum.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1536) · [bignum.h:844](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-844) · [LMX adapter: crypto.lm2:18204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18204)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69b8f440943f256d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L18182)

  Perform a multiplication of an MPI with an unsigned integer: X = A * b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mul_int`](../../docs/core_catalog/bindings/crypto.lm2#L18182):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mul_int(input_X input_A input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Baseline multiplication: X = A * b

  </details>

  **C implementation:** [bignum.c:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1258)

  Source: [bignum.c:1255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1255) · [bignum.h:786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-786) · [LMX adapter: crypto.lm2:18170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18170)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7ea1952a7d2e5e40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18253)

  Perform a multiplication of two MPIs: X = A * B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_mul_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18253):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_mul_mpi(input_X input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Baseline multiplication: X = A * B  (HAC 14.12)

  </details>

  **C implementation:** [bignum.c:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1198)

  Source: [bignum.c:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1195) · [bignum.h:771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-771) · [LMX adapter: crypto.lm2:18221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f5c3a1b797c2bb96).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L18123)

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

  **Call shape [`mbedtls_mpi_random`](../../docs/core_catalog/bindings/crypto.lm2#L18123):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_random(input_X input_min input_N input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a random number between `min` inclusive and
  N exclusive.

  The procedure complies with RFC 6979 §3.3 (deterministic ECDSA)
  when the RNG is a suitably parametrized instance of HMAC_DRBG
  and `min` is `1.`

  min can be reached, but the upper bound `N` cannot.

  N must be strictly larger than `min.`

  note: There are `N - min` possible outputs. The lower bound

  </details>

  **C implementation:** [bignum.c:1900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1900)

  Source: [bignum.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-935) · [LMX adapter: crypto.lm2:18103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18103) · [bignum.h:967](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-967) · [LMX adapter: crypto.lm2:18103](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d0004d38eab3071).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L18040)

  Import an MPI from unsigned big endian binary data.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_read_binary`](../../docs/core_catalog/bindings/crypto.lm2#L18040):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_binary(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  buflen Bytes.

  Import X from unsigned binary data, big endian

  This function is guaranteed to return an MPI with exactly the necessary
  number of limbs (in particular, it does not skip 0s in the input).

  </details>

  **C implementation:** [bignum.c:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-825)

  Source: [bignum.c:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-819) · [bignum.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-539) · [LMX adapter: crypto.lm2:18028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c99ded3319ba39eb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L18050)

  Import X from unsigned binary data, little endian

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_read_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L18050):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_binary_le(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  buflen Bytes.

  Import X from unsigned binary data, little endian

  This function is guaranteed to return an MPI with exactly the necessary
  number of limbs (in particular, it does not skip 0s in the input).

  </details>

  **C implementation:** [bignum.c:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-798)

  Source: [bignum.c:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-792) · [bignum.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-554) · [LMX adapter: crypto.lm2:18028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18028)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c41d10f3b4b15ba4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L18083)

  Read an MPI from a line in an opened file.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the file read buffer
  is too small.
  Another negative error code on failure.

  **Call shape [`mbedtls_mpi_read_file`](../../docs/core_catalog/bindings/crypto.lm2#L18083):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_file(input_X input_radix input_fin)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Read X from an opened file

  note: On success, this function advances the file stream
  to the end of the current line or to EOF.

  The function returns `0` on an empty line.

  Leading whitespaces are ignored, as is a
  '0x' prefix for radix `16.`

  </details>

  **C implementation:** [bignum.c:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-705)

  Source: [bignum.c:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-702) · [bignum.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-497) · [LMX adapter: crypto.lm2:18071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f1d0d0f622aa706d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L18066)

  Import an MPI from an ASCII string.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_mpi_read_string`](../../docs/core_catalog/bindings/crypto.lm2#L18066):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_read_string(input_X input_radix input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Import from an ASCII string

  </details>

  **C implementation:** [bignum.c:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-518)

  Source: [bignum.c:515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-515) · [bignum.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-459) · [LMX adapter: crypto.lm2:18055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_eda49634a1978efa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L18398)

  Perform a safe conditional swap which doesn't reveal whether the condition was true or not.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_safe_cond_swap`](../../docs/core_catalog/bindings/crypto.lm2#L18398):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_safe_cond_swap(input_X input_Y input_swap)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Conditionally swap X and Y, without leaking information
  about whether the swap was made or not.
  Here it is not ok to simply swap the pointers, which would lead to
  different memory access patterns when X and Y are used afterwards.

  note: This function is equivalent to
  if( swap ) mbedtls_mpi_swap( X, Y );
  except that it avoids leaking any information about whether
  the swap was done or not (the above code may leak
  information through branch prediction and/or memory access
  patterns analysis).

  warning: If `swap` is neither 0 nor 1, the result of this function
  is indeterminate, and both `X` and `Y` might end up with
  values different to either of the original ones.

  </details>

  **C implementation:** [bignum.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-149)

  Source: [bignum.c:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-143) · [bignum.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-346) · [LMX adapter: crypto.lm2:18385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18385)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6df9453e93f4c975).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10256)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_mpi_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10256):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_self_test(input_verbose)
  ```

  **C implementation:** [bignum.c:2412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2412)

  Source: [bignum.c:2409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2409) · [bignum.h:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-1075) · [LMX adapter: crypto.lm2:10144](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10144)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b1aae2e1518969bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L18414)

  Perform a left-shift on an MPI: X <<= count

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_shift_l`](../../docs/core_catalog/bindings/crypto.lm2#L18414):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shift_l(input_X input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Left-shift: X <<= count

  </details>

  **C implementation:** [bignum.c:866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-866)

  Source: [bignum.c:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-863) · [bignum.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-605) · [LMX adapter: crypto.lm2:18403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18403)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a92c77cf6ad3d8c6).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L18423)

  Perform a right-shift on an MPI: X >>= count

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_shift_r`](../../docs/core_catalog/bindings/crypto.lm2#L18423):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shift_r(input_X input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Right-shift: X >>= count

  </details>

  **C implementation:** [bignum.c:888](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-888)

  Source: [bignum.c:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-885) · [bignum.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-619) · [LMX adapter: crypto.lm2:18403](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18403)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_03df24a06517df84).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L18446)

  This function resizes an MPI downwards, keeping at least the specified number of limbs.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed
  (this can only happen when resizing up).
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_shrink`](../../docs/core_catalog/bindings/crypto.lm2#L18446):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_shrink(input_X input_nblimbs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If `X` is smaller than `nblimbs`, it is resized up
  instead.

  Resize down as much as possible,
  while keeping at least the specified number of limbs

  </details>

  **C implementation:** [bignum.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-240)

  Source: [bignum.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-236) · [bignum.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-276) · [LMX adapter: crypto.lm2:18427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18427)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91bb33584b4ca1fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L18263)

  Perform an unsigned subtraction of MPIs: X = |A| - |B|

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_NEGATIVE_VALUE if `B` is greater than `A.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_sub_abs`](../../docs/core_catalog/bindings/crypto.lm2#L18263):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_abs(input_X input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unsigned subtraction: X = |A| - |B|  (HAC 14.9, 14.10)

  </details>

  **C implementation:** [bignum.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1066)

  Source: [bignum.c:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1063) · [bignum.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-699) · [LMX adapter: crypto.lm2:18221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_12bf815d3a417183).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L18165)

  Perform a signed subtraction of an MPI and an integer: X = A - b

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_sub_int`](../../docs/core_catalog/bindings/crypto.lm2#L18165):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_int(input_X input_A input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Signed subtraction: X = A - b

  </details>

  **C implementation:** [bignum.c:1182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1182)

  Source: [bignum.c:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1179) · [bignum.h:756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-756) · [LMX adapter: crypto.lm2:18143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45056d62ff61be83).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18273)

  Perform a signed subtraction of MPIs: X = A - B

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_sub_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L18273):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_sub_mpi(input_X input_A input_B)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Signed subtraction: X = A - B

  </details>

  **C implementation:** [bignum.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1158)

  Source: [bignum.c:1155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-1155) · [bignum.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-728) · [LMX adapter: crypto.lm2:18221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18221)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4cf3d2014a6af0f9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L23743)

  Swap the contents of two MPIs.

  **Call shape [`mbedtls_mpi_swap`](../../docs/core_catalog/bindings/crypto.lm2#L23743):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_swap(input_X input_Y)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Swap the contents of X and Y

  </details>

  **C implementation:** [bignum.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-349)

  Source: [bignum.c:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-346) · [bignum.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-308) · [LMX adapter: crypto.lm2:23736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_495c914916ec23a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L13923)

  Export X into unsigned binary data, big endian. Always fills the whole buffer, which will start with zeros if the number is smaller.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if `buf` isn't
  large enough to hold the value of `X.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_write_binary`](../../docs/core_catalog/bindings/crypto.lm2#L13923):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_binary(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  buflen Bytes.

  Export X into unsigned binary data, big endian

  </details>

  **C implementation:** [bignum.c:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-857)

  Source: [bignum.c:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-854) · [bignum.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-569) · [LMX adapter: crypto.lm2:13910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3eee7ac833f79937).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L13934)

  Export X into unsigned binary data, little endian. Always fills the whole buffer, which will end with zeros if the number is smaller.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if `buf` isn't
  large enough to hold the value of `X.`
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_write_binary_le`](../../docs/core_catalog/bindings/crypto.lm2#L13934):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_binary_le(input_X input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  buflen Bytes.

  Export X into unsigned binary data, little endian

  </details>

  **C implementation:** [bignum.c:848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-848)

  Source: [bignum.c:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-845) · [bignum.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-587) · [LMX adapter: crypto.lm2:13910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13910)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_04ff0c35135e84d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L11644)

  Export an MPI into an opened file.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_mpi_write_file`](../../docs/core_catalog/bindings/crypto.lm2#L11644):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_file(input_p input_X input_radix input_fout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write X into an opened file (or stdout if fout == NULL)

  </details>

  **C implementation:** [bignum.c:750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-750)

  Source: [bignum.c:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-747) · [bignum.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-520) · [LMX adapter: crypto.lm2:11630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11630)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93d7c3d5d675dfa3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L13850)

  Export an MPI to an ASCII string.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_BUFFER_TOO_SMALL if the target buffer `buf`
  is too small to hold the value of `X` in the desired base.
  In this case, `*olen` is nonetheless updated to contain the
  size of `buf` required for a successful call.
  Another negative error code on different kinds of failure.

  **Call shape [`mbedtls_mpi_write_string`](../../docs/core_catalog/bindings/crypto.lm2#L13850):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_write_string(input_X input_radix input_buf input_buflen input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Export into an ASCII string

  note: You can call this function with `buflen == 0` to obtain the
  minimum required buffer size in `*olen`.

  </details>

  **C implementation:** [bignum.c:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-620)

  Source: [bignum.c:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-617) · [bignum.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-471) · [LMX adapter: crypto.lm2:13832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13832)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f8b6b4045787fa3d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`X` is the MPI object whose storage is released by mbedtls_mpi_free.

- [`crypto\mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L23753)

  This function frees the components of an MPI context.

  **Call shape [`mbedtls_mpi_free`](../../docs/core_catalog/bindings/crypto.lm2#L23753):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_free(input_X)
  ```

  <a id="worked-capi_45da6e3acb2b9ed0"></a>
  **LMX example · `mbedtls_mpi_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      crypto\mbedtls\mbedtls_mpi_free(X)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mbedtls_mpi_free`.

  <details>
  <summary>Details from the library documentation</summary>

  Unallocate one MPI

  </details>

  **C implementation:** [bignum.c:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-191)

  Source: [bignum.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-188) · [bignum.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-252) · [LMX adapter: crypto.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23747)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45da6e3acb2b9ed0).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `pos` | X is the integer to inspect; get_bit returns the bit numbered pos, and size returns binary-representation size in bytes. |
| `rounds`, `f_rng`, `p_rng` | Primality testing uses the supplied round count and an RNG with its state. |

- [`crypto\mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L13949)

  Get a specific bit from an MPI.

  **Result:** `0` or `1` on success, depending on whether bit `pos`
  of `X` is unset or set.
  A negative error code on failure.

  **Call shape [`mbedtls_mpi_get_bit`](../../docs/core_catalog/bindings/crypto.lm2#L13949):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_get_bit(input_X input_pos)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get a specific bit

  </details>

  **C implementation:** [bignum.c:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-395)

  Source: [bignum.c:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-392) · [bignum.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-387) · [LMX adapter: crypto.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e4d914bf8d041c59).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13872)

  Miller-Rabin primality test.

  **Result:** `0` if successful, i.e. `X` is probably prime.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if a memory allocation failed.
  #MBEDTLS_ERR_MPI_NOT_ACCEPTABLE if `X` is not prime.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_is_prime_ext`](../../docs/core_catalog/bindings/crypto.lm2#L13872):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_is_prime_ext(input_X input_rounds input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rounds should be at least the half of the security
  strength of the cryptographic algorithm. On the other hand,
  if `X` is chosen uniformly or non-adversarially (as is the
  case when mbedtls_mpi_gen_prime calls this function), then
  rounds can be much lower.

  warning: If `X` is potentially generated by an adversary, for example
  when validating cryptographic parameters that you didn't
  generate yourself and that are supposed to be prime, then

  </details>

  **C implementation:** [bignum.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-2240)

  Source: [bignum.h:1009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-1009) · [LMX adapter: crypto.lm2:13855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13855) · [bignum.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-1036) · [LMX adapter: crypto.lm2:13855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_59541f0c106566e3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L22875)

  Return the total size of an MPI value in bytes.

  **Result:** The least number of bytes capable of storing
  the absolute value of `X.`

  **Call shape [`mbedtls_mpi_size`](../../docs/core_catalog/bindings/crypto.lm2#L22875):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_size(input_X)
  ```

  <a id="worked-capi_565d48b2b8aca765"></a>
  **LMX example · `mbedtls_mpi_size`**

  Compare the result of `mbedtls_mpi_size` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := crypto\mbedtls\mbedtls_mpi_size(X)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Return the total size in bytes

  note: The value returned by this function may be less than
  the number of bytes used to store `X` internally.
  This happens if and only if there are trailing bytes
  of value zero.

  </details>

  **C implementation:** [bignum.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-486)

  Source: [bignum.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-483) · [bignum.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-444) · [LMX adapter: crypto.lm2:22854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22854)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_565d48b2b8aca765).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`X` is storage for an MPI object; init prepares an empty integer.

- [`crypto\mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L23759)

  Initialize an MPI context.

  **Call shape [`mbedtls_mpi_init`](../../docs/core_catalog/bindings/crypto.lm2#L23759):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_init(input_X)
  ```

  <a id="worked-capi_c25b4836965862f6"></a>
  **LMX example · `mbedtls_mpi_init`**

  Call `mbedtls_mpi_init` only after a settings change.

  ```lm2
  if: settingsChanged
      crypto\mbedtls\mbedtls_mpi_init(X)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  This makes the MPI ready to be set or freed,
  but does not define a value for the MPI.

  Initialize one MPI

  </details>

  **C implementation:** [bignum.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-181)

  Source: [bignum.c:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-178) · [bignum.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-242) · [LMX adapter: crypto.lm2:23747](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23747)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c25b4836965862f6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `X`, `z` | Lset writes integer value z to MPI X. |
| `pos`, `val` | Set_bit sets the bit of X numbered pos; val is 0 or 1. |

- [`crypto\mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L18098)

  Store integer value in MPI.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_lset`](../../docs/core_catalog/bindings/crypto.lm2#L18098):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_lset(input_X input_z)
  ```

  <a id="worked-capi_e9ebac3da49ab2a5"></a>
  **LMX example · `mbedtls_mpi_lset`**

  Check whether `mbedtls_mpi_lset` succeeded.

  ```lm2
  int: status := crypto\mbedtls\mbedtls_mpi_lset(X z)
  int: succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Set value from integer

  </details>

  **C implementation:** [bignum.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-377)

  Source: [bignum.c:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-374) · [bignum.h:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-375) · [LMX adapter: crypto.lm2:18088](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18088)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9ebac3da49ab2a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L18505)

  Modify a specific bit in an MPI.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_MPI_ALLOC_FAILED if memory allocation failed.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_mpi_set_bit`](../../docs/core_catalog/bindings/crypto.lm2#L18505):**

  ```lm2
  crypto\mbedtls\mbedtls_mpi_set_bit(input_X input_pos input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set a bit to a specific value of 0 or 1

  note: This function will grow the target MPI if necessary to set a
  bit to `1` in a not yet existing limb. It will not grow if
  the bit should be set to `0.`

  </details>

  **C implementation:** [bignum.c:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-407)

  Source: [bignum.c:404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbignum.c&lang=en#line-404) · [bignum.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbignum.h&lang=en#line-399) · [LMX adapter: crypto.lm2:18493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2ace67c2b0a3affe).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-session-identity"></a>
## Secure session identifiers

To compare two TLS session IDs, read their lengths first. Pass the address of `session` to `session_id_bytes` to access the bytes. Copy the ID before closing the session if you need it later.

- [`crypto\mbedtls\session_id_bytes`](../../docs/core_catalog/bindings/typed/session.lm2#L20)

  Returns the first byte address of the TLS session identifier. The session owns the buffer. Copy only as many bytes as `mbedtls_ssl_session_get_id_len` reports.

  **Call shape [`session_id_bytes`](../../docs/core_catalog/bindings/typed/session.lm2#L20):**

  ```lm2
  crypto\mbedtls\session_id_bytes(input_session)
  ```

  <a id="worked-capi_217fa96c0d098830"></a>
  **LMX example · `session_id_bytes`**

  How many hexadecimal digits do we need for this session identifier?

  ```lm2
  const: @uchar: data := crypto\mbedtls\session_id_bytes(session)
  size_t: used := net\tls\mbedtls\mbedtls_ssl_session_get_id_len(session)
  size_t: digits := used * 2
  ```

  The buffer holds 32 bytes but may be only partly filled. A 12-byte identifier takes 24 digits. When the length is zero, leave `data` unread.

  **C implementation** [session_id.h:8 (lmx_session_id_bytes)](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fsession_id.h&lang=en#line-8) · [LMX adapter: session.lm2:17](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftyped%2Fsession.lm2&lang=en#line-17)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_217fa96c0d098830).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md)
