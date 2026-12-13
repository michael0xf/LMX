# Certificates

Certificates — the Mbed TLS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto\certificate`.

A certificate binds a public key to subject information and an issuer signature. A usual sequence is to parse certificates, supply trusted roots and verify the chain; certificate creation uses a separate writing context.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L547) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

## Contents

- [Certificate reading and parsing](#purpose-parsing)
- [Chain and signature verification](#purpose-verification)
- [Certificate creation and writing](#purpose-writing)
- [Fields, extensions and resources](#purpose-properties)

<a id="purpose-parsing"></a>
## Certificate reading and parsing

Parsing converts PEM or DER into certificate fields and associated chain records.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Meaning and use |
| --- | --- |
| `chain`, `csr`, `ctx` | Target certificate/CRL chain, CSR request or configured certificate/CSR writer state. |
| `buf`, `buflen`, `size` | For parse, `buf` holds input DER/PEM and `buflen` is its length; PEM includes the terminating NUL. For write, `buf` is output of `size` bytes; DER is written at the buffer end. |
| `path` | File/directory path from which certificates are read. |
| `make_copy`, `cb`, `p_ctx` | DER-copy mode and extension callback with user context. In no-copy parsing, input bytes must live as long as the parsed object. |
| `f_rng`, `p_rng` | Random-byte generator and its state for signing the written object. |
| `cn`, `dst` | IP-address text for `parse_cn_inet_pton`; `dst` receives 4 IPv4 bytes or 16 IPv6 bytes and must have 16-byte capacity. |

- [`crypto\certificate\mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1112)

  Parse one or more CRLs and append them to the chained list

  **Result:** 0 if successful, or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1112):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse one or more CRLs and add them to the chained list

  note: Multiple CRLs are accepted only if using PEM format

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_crl.c:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-505)

  Source: [x509_crl.c:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-502) · [x509_crl.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-111) · [LMX adapter: crypto.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0d14d1fdf19ffc4e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1121)

  Parse a DER-encoded CRL and append it to the chained list

  **Result:** 0 if successful, or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1121):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse_der(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse one  CRLs in DER format and append it to the chained list

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_crl.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-283)

  Source: [x509_crl.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-280) · [x509_crl.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-95) · [LMX adapter: crypto.lm2:1101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c6bc1fc6a3b6ba75).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1096)

  Load one or more CRLs and append them to the chained list

  **Result:** 0 if successful, or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1096):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_parse_file(input_chain input_path)
  ```

  <a id="worked-capi_f0c7221f1541f815"></a>
  **LMX example · `mbedtls_x509_crl_parse_file`**

  Check whether `mbedtls_x509_crl_parse_file` succeeded.

  ```lm2
  int:
      status := crypto\certificate\mbedtls\mbedtls_x509_crl_parse_file(chain path)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Load one or more CRLs and add them to the chained list

  note: Multiple CRLs are accepted only if using PEM format

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_crl.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-567)

  Source: [x509_crl.c:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-564) · [x509_crl.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-130) · [LMX adapter: crypto.lm2:1087](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1087)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0c7221f1541f815).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1168)

  Parse one DER-encoded or one or more concatenated PEM-encoded certificates and add them to the chained list.

  **Result:** `0` if all certificates were parsed successfully.
  The (positive) number of certificates that couldn't
  be parsed if parsing was partly successful (see above).
  A negative X509 or PEM error code otherwise.

  **Call shape [`mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1168):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For CRTs in PEM encoding, the function parses permissively:
  if at least one certificate can be parsed, the function
  returns the number of certificates for which parsing failed
  (hence `0` if all certificates were parsed successfully).
  If no certificate could be parsed, the function returns
  the first (negative) error encountered during parsing.

  PEM encoded certificates may be interleaved by other data
  such as human readable descriptions of their content, as
  long as the certificates are enclosed in the PEM specific
  '-----{BEGIN/END} CERTIFICATE-----' delimiters.

  Parse one or more PEM certificates from a buffer and add them to the chained
  list

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_crt.c:1399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1399)

  Source: [x509_crt.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1395) · [x509_crt.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-495) · [LMX adapter: crypto.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46af47601ae07962).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/crypto.lm2#L885)

  This function parses a CN string as an IP address.

  **Result:** Length of binary IP address; num bytes written to target.
  `0` on failure to parse CN string as an IP address.

  **Call shape [`mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/crypto.lm2#L885):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_cn_inet_pton(input_cn input_dst)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: `cn` is parsed as an IPv6 address if string contains ':',
  else `cn` is parsed as an IPv4 address.

  </details>

  **C implementation:** [x509_crt.c:2885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-2885)

  Source: [x509.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-470) · [LMX adapter: crypto.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-874) · [x509.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-485) · [LMX adapter: crypto.lm2:874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-874)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_24251fc87af1a86b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1179)

  Parse a single DER formatted certificate and add it to the end of the provided chained list.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1179):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  buf. In particular, `buf` may be destroyed or reused
  after this call returns. To avoid duplicating the CRT
  buffer (at the cost of stricter lifetime constraints),
  use mbedtls_x509_crt_parse_der_nocopy() instead.

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  note: This function makes an internal copy of the CRT buffer

  </details>

  **C implementation:** [x509_crt.c:1388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1388)

  Source: [x509_crt.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-344) · [LMX adapter: crypto.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1154) · [x509_crt.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-368) · [LMX adapter: crypto.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0da59d2cf804a7f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/crypto.lm2#L1193)

  Parse a single DER formatted certificate and add it to the end of the provided chained list. This is a variant of mbedtls_x509_crt_parse_der() which takes temporary ownership of the CRT buffer until the CRT is destroyed.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/crypto.lm2#L1193):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der_nocopy(input_chain input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  note: This call is functionally equivalent to
  mbedtls_x509_crt_parse_der(), but it avoids creating a
  copy of the input buffer at the cost of stronger lifetime
  constraints. This is useful in constrained environments
  where duplication of the CRT cannot be tolerated.

  </details>

  **C implementation:** [x509_crt.c:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1371)

  Source: [x509_crt.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-460) · [LMX adapter: crypto.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1154) · [x509_crt.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-491) · [LMX adapter: crypto.lm2:1154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_433306324dbb20ac).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1220)

  Parse a single DER formatted certificate and add it to the end of the provided chained list.

  **Result:** `0` if successful.
  A negative error code on failure.

  **Call shape [`mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1220):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_der_with_ext_cb(input_chain input_buf input_buflen input_make_copy input_cb input_p_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  note: This call is functionally equivalent to
  mbedtls_x509_crt_parse_der(), and/or
  mbedtls_x509_crt_parse_der_nocopy()
  but it calls the callback with every unsupported
  certificate extension and additionally the
  "certificate policies" extension if it contains any
  unsupported certificate policies. The callback must return a negative error code if it
  does not know how to handle such an extension. When the callback fails to parse a critical extension
  mbedtls_x509_crt_parse_der_with_ext_cb() also fails.

  When the callback fails to parse a non critical extension
  mbedtls_x509_crt_parse_der_with_ext_cb() simply skips
  the extension and continues parsing. Future versions of the library may invoke the callback
  in other cases, if and when the need arises.

  </details>

  **C implementation:** [x509_crt.c:1378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1378)

  Source: [x509_crt.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-409) · [LMX adapter: crypto.lm2:1198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1198) · [x509_crt.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-453) · [LMX adapter: crypto.lm2:1198](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_802123720bb77952).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1138)

  Load one or more certificates and add them to the chained list. Parses permissively. If some certificates can be parsed, the result is the number of failed certificates it encountered. If none complete correctly, the first error is returned.

  **Result:** 0 if all certificates parsed successfully, a positive number
  if partly successful or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1138):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_file(input_chain input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Load one or more certificates and add them to the chained list

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_crt.c:1513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1513)

  Source: [x509_crt.c:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1510) · [x509_crt.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-532) · [LMX adapter: crypto.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e8c091efbdc9a5f5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/crypto.lm2#L1149)

  Load one or more certificate files from a path and add them to the chained list. Parses permissively. If some certificates can be parsed, the result is the number of failed certificates it encountered. If none complete correctly, the first error is returned.

  **Result:** 0 if all certificates parsed successfully, a positive number
  if partly successful or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/crypto.lm2#L1149):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_parse_path(input_chain input_path)
  ```

  **C implementation:** [x509_crt.c:1530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1530)

  Source: [x509_crt.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-551) · [LMX adapter: crypto.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1126) · [x509_crt.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-564) · [LMX adapter: crypto.lm2:1126](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5420826c97e8cd42).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1371)

  Load a Certificate Signing Request (CSR), DER or PEM format

  **Result:** 0 if successful, or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/crypto.lm2#L1371):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse(input_csr input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a CSR, allowing for PEM or raw DER encoding

  note: See notes for `mbedtls_x509_csr_parse_der`()

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_csr.c:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-463)

  Source: [x509_csr.c:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-460) · [x509_csr.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-156) · [LMX adapter: crypto.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1360)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_92df9c82198c8ad1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1380)

  Load a Certificate Signing Request (CSR) in DER format

  **Result:** 0 if successful, or a specific X509 error code

  **Call shape [`mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/crypto.lm2#L1380):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_der(input_csr input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a CSR in DER format

  note: Any unsupported requested extensions are silently
  ignored, unless the critical flag is set, in which case
  the CSR is rejected.

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_csr.c:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-443)

  Source: [x509_csr.c:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-440) · [x509_csr.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-75) · [LMX adapter: crypto.lm2:1360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1360)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6ffc56bfee9c539).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1400)

  Load a Certificate Signing Request (CSR) in DER format

  **Result:** 0 if successful, or a specific X509 error code

  **Call shape [`mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1400):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_der_with_ext_cb(input_csr input_buf input_buflen input_cb input_p_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parse a CSR in DER format with callback for unknown extensions

  note: Any unsupported requested extensions are silently
  ignored, unless the critical flag is set, in which case
  the result of the callback function decides whether
  CSR is rejected.

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [x509_csr.c:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-452)

  Source: [x509_csr.c:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-449) · [x509_csr.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-130) · [LMX adapter: crypto.lm2:1385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1385)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ba4458dff67d7ee).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1355)

  Load a Certificate Signing Request (CSR)

  **Result:** 0 if successful, or a specific X509 or PEM error code

  **Call shape [`mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/crypto.lm2#L1355):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_parse_file(input_csr input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Load a CSR into the structure

  note: See notes for `mbedtls_x509_csr_parse`()

  </details>

  **C implementation:** [x509_csr.c:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-513)

  Source: [x509_csr.c:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-510) · [x509_csr.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-175) · [LMX adapter: crypto.lm2:1346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1346)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2aab7b3a8197bbc1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/crypto.lm2#L1608)

  Write a built up certificate to a X509 DER structure

  **Result:** length of data written if successful, or a specific
  error code

  **Call shape [`mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/crypto.lm2#L1608):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_der(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a built up certificate to a X509 DER structure

  Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  note: `f_rng` is used for the signature operation.

  </details>

  **C implementation:** [x509write_crt.c:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-421)

  Source: [x509_crt.h:1161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1161) · [LMX adapter: crypto.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1592) · [x509_crt.h:1178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1178) · [LMX adapter: crypto.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_14865bc8a9d3f1f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1619)

  Write a built up certificate to a X509 PEM string

  **Result:** 0 if successful, or a specific error code

  **Call shape [`mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1619):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_pem(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: `f_rng` is used for the signature operation.

  </details>

  **C implementation:** [x509write_crt.c:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-665)

  Source: [x509_crt.h:1183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1183) · [LMX adapter: crypto.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1592) · [x509_crt.h:1196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1196) · [LMX adapter: crypto.lm2:1592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0a5126e6e7f715b5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/crypto.lm2#L1743)

  Write a CSR (Certificate Signing Request) to a DER structure

  **Result:** length of data written if successful, or a specific
  error code

  **Call shape [`mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/crypto.lm2#L1743):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_der(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Write a CSR (Certificate Signing Request) to a DER structure

  Note: data is written at the end of the buffer! Use the return value to determine where you should start using the buffer

  note: `f_rng` is used for the signature operation.

  </details>

  **C implementation:** [x509write_csr.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-289)

  Source: [x509_csr.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-333) · [LMX adapter: crypto.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1727) · [x509_csr.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-351) · [LMX adapter: crypto.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9be479a90fcb0045).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1754)

  Write a CSR (Certificate Signing Request) to a PEM string

  **Result:** 0 if successful, or a specific error code

  **Call shape [`mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/crypto.lm2#L1754):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_pem(input_ctx input_buf input_size input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: `f_rng` is used for the signature operation.

  </details>

  **C implementation:** [x509write_csr.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-314)

  Source: [x509_csr.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-356) · [LMX adapter: crypto.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1727) · [x509_csr.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-370) · [LMX adapter: crypto.lm2:1727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1727)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9d47edfdbcd379da).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`san_buf` contains one encoded Subject Alternative Name; `san` receives the parsed value.

- [`crypto\certificate\mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1021)

  This function parses an item in the SubjectAlternativeNames extension. Please note that this function might allocate additional memory for a subject alternative name, thus mbedtls_x509_free_subject_alt_name has to be called to dispose of this additional memory afterwards.

  **Result:** `0` on success
  #MBEDTLS_ERR_X509_FEATURE_UNAVAILABLE for an unsupported
  SAN type.
  Another negative value for any other failure.

  **Call shape [`mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1021):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_parse_subject_alt_name(input_san_buf input_san)
  ```

  <a id="worked-capi_f6819595785594db"></a>
  **LMX example · `mbedtls_x509_parse_subject_alt_name`**

  Check whether `mbedtls_x509_parse_subject_alt_name` succeeded.

  ```lm2
  int:
      status := crypto\certificate\mbedtls\mbedtls_x509_parse_subject_alt_name(san_buf san)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  crt->subject_alt_names sequence, and pass it to
  this function.

  note: Supported GeneralName types, as defined in RFC 5280:
  "rfc822Name", "dnsName", "directoryName",
  "uniformResourceIdentifier" and "hardware_module_name"
  of type "otherName", as defined in RFC 4108.

  note: This function should be called on a single raw data of
  subject alternative name. For example, after successful
  certificate parsing, one must iterate on every item in the
  warning: The target structure contains pointers to the raw data of the
  parsed certificate, and its lifetime is restricted by the
  lifetime of the certificate.

  </details>

  **C implementation:** [x509.c:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1394)

  Source: [x509.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-429) · [LMX adapter: crypto.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1008) · [x509.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-461) · [LMX adapter: crypto.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1008)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f6819595785594db).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-verification"></a>
## Chain and signature verification

Verification checks signatures, certificate constraints and selected trust anchors.

| Arguments | Meaning and use |
| --- | --- |
| `crt`, `trust_ca`, `ca_crl`, `crl` | Chain to verify, trusted CAs and revocation lists; `crl_init/free` initialize/release CRL contents. |
| `cn`, `profile`, `usage`, `usage_oid`, `usage_len` | Expected name, allowed-algorithm profile, key-usage flags or usage OID with byte length. |
| `flags` | Output failure flags for verify; input flags for formatting by `verify_info`. |
| `f_vrfy`, `p_vrfy`, `f_ca_cb`, `p_ca_cb`, `rs_ctx` | Verification and trusted-CA lookup callbacks with their contexts; `rs_ctx` retains restartable-verification state. |
| `buf`, `size`, `prefix` | Output CRL/verification description, byte capacity and prefix for each line. |

- [`crypto\certificate\mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/crypto.lm2#L1855)

  Unallocate all CRL data

  **Call shape [`mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/crypto.lm2#L1855):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_free(input_crl)
  ```

  **C implementation:** [x509_crl.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-672)

  Source: [x509_crl.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-170) · [LMX adapter: crypto.lm2:1850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1850) · [x509_crl.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-175) · [LMX adapter: crypto.lm2:1850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_21b0539b97e3cbd4).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/crypto.lm2#L917)

  Returns an informational string about the CRL.

  **Result:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Call shape [`mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/crypto.lm2#L917):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_info(input_buf input_size input_prefix input_crl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return an informational string about the CRL.

  </details>

  **C implementation:** [x509_crl.c:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-589)

  Source: [x509_crl.c:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-586) · [x509_crl.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-148) · [LMX adapter: crypto.lm2:904](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-904)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f3bd39e26a9d82a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/crypto.lm2#L1861)

  Initialize a CRL (chain)

  **Call shape [`mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/crypto.lm2#L1861):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crl_init(input_crl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize a CRL chain

  </details>

  **C implementation:** [x509_crl.c:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-664)

  Source: [x509_crl.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crl.c&lang=en#line-661) · [x509_crl.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crl.h&lang=en#line-163) · [LMX adapter: crypto.lm2:1850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1fc84afa09cee249).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1037)

  Check usage of certificate against extendedKeyUsage.

  **Result:** 0 if this use of the certificate is allowed,
  MBEDTLS_ERR_X509_BAD_INPUT_DATA if not.

  **Call shape [`mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1037):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_check_extended_key_usage(input_crt input_usage_oid input_usage_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Usually only makes sense on leaf certificates.

  </details>

  **C implementation:** [x509_crt.c:1961](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1961)

  Source: [x509_crt.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-845) · [LMX adapter: crypto.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1026) · [x509_crt.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-858) · [LMX adapter: crypto.lm2:1026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1026)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0297778ad745001b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1082)

  Check usage of certificate against keyUsage extension.

  **Result:** 0 is these uses of the certificate are allowed,
  MBEDTLS_ERR_X509_BAD_INPUT_DATA if the keyUsage extension
  is present but does not match the usage argument.

  **Call shape [`mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1082):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_check_key_usage(input_crt input_usage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Except for decipherOnly and encipherOnly, a bit set in the
  usage argument means this bit MUST be set in the
  certificate. For decipherOnly and encipherOnly, it means
  that bit MAY be set.

  note: You should only call this function on leaf certificates, on
  (intermediate) CAs the keyUsage extension is automatically
  checked by `mbedtls_x509_crt_verify`().

  </details>

  **C implementation:** [x509_crt.c:1935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1935)

  Source: [x509_crt.h:821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-821) · [LMX adapter: crypto.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1071) · [x509_crt.h:842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-842) · [LMX adapter: crypto.lm2:1071](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1071)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_05e0434116dbfcfc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/crypto.lm2#L1066)

  Verify the certificate revocation status

  **Result:** 1 if the certificate is revoked, 0 otherwise

  **Call shape [`mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/crypto.lm2#L1066):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_is_revoked(input_crt input_crl)
  ```

  <a id="worked-capi_5eb58b4ce8e2f6d4"></a>
  **LMX example · `mbedtls_x509_crt_is_revoked`**

  Record the answer from `mbedtls_x509_crt_is_revoked` and count true results.

  ```lm2
  int: matches := 0, flag := crypto\certificate\mbedtls\mbedtls_x509_crt_is_revoked(crt crl)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Return 1 if the certificate is revoked, or 0 otherwise.

  </details>

  **C implementation:** [x509_crt.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1995)

  Source: [x509_crt.c:1992](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1992) · [x509_crt.h:863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-863) · [LMX adapter: crypto.lm2:1057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1057)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5eb58b4ce8e2f6d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/crypto.lm2#L1341)

  Verify a chain of certificates.

  **Result:** `0` if the chain is valid with respect to the
  passed CN, CAs, CRLs and security profile.
  #MBEDTLS_ERR_X509_CERT_VERIFY_FAILED in case the
  certificate chain verification failed. In this case,
  Another negative error code in case of a fatal error
  encountered during the verification process.

  **Call shape [`mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/crypto.lm2#L1341):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify(input_crt input_trust_ca input_ca_crl input_cn input_flags input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The verify callback is a user-supplied callback that
  can clear / modify / add flags for a certificate. If set,
  the verification callback is called for each
  certificate in the chain (from the trust-ca down to the
  presented crt). The parameters for the callback are:
  (void *parameter, mbedtls_x509_crt *crt, int certificate_depth,
  int *flags). With the flags representing current flags for
  that specific certificate and the certificate depth from
  the bottom (Peer cert depth = 0).

  All flags left after returning from the callback
  are also returned to the application. The function should
  return 0 for anything (including invalid certificates)
  other than fatal error, as a non-zero return code
  immediately aborts the verification process. For fatal
  errors, a specific error code should be used (different
  from MBEDTLS_ERR_X509_CERT_VERIFY_FAILED which should not
  be returned at this point), or MBEDTLS_ERR_X509_FATAL_ERROR
  can be used if no better code is available.

  *flags will have one or more
  MBEDTLS_X509_BADCERT_XXX or `MBEDTLS_X509_BADCRL_XXX`
  flags set.

  Verify the certificate validity (default profile, not restartable)

  note: In case verification failed, the results can be displayed
  using `mbedtls_x509_crt_verify_info`()

  note: Same as `mbedtls_x509_crt_verify_with_profile`() with the
  default security profile.

  note: It is your responsibility to provide up-to-date CRLs for
  all trusted CAs. If no CRL is provided for the CA that was
  used to sign the certificate, CRL verification is skipped
  silently, that is *without* setting any flag.

  note: The `trust_ca` list can contain two types of certificates:
  (1) those of trusted root CAs, so that certificates
  chaining up to those CAs will be trusted, and (2)
  self-signed end-entity certificates to be trusted (for
  specific peers you know) - in that case, the self-signed
  certificate doesn't need to have the CA bit set.

  </details>

  **C implementation:** [x509_crt.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3159)

  Source: [x509_crt.c:3156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3156) · [x509_crt.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-600) · [LMX adapter: crypto.lm2:1315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1b984ac7c7a573ad).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/crypto.lm2#L971)

  Returns an informational string about the verification status of a certificate.

  **Result:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Call shape [`mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/crypto.lm2#L971):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_info(input_buf input_size input_prefix input_flags)
  ```

  **C implementation:** [x509_crt.c:1907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1907)

  Source: [x509_crt.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-584) · [LMX adapter: crypto.lm2:958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-958) · [x509_crt.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-596) · [LMX adapter: crypto.lm2:958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-958)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1027134d524bac1c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L1310)

  Restartable version of `mbedtls_crt_verify_with_profile`()

  **Result:** See `mbedtls_crt_verify_with_profile`(), or
  #MBEDTLS_ERR_ECP_IN_PROGRESS if maximum number of
  operations was reached: see `mbedtls_ecp_set_max_ops`().

  **Call shape [`mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/crypto.lm2#L1310):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_restartable(input_crt input_trust_ca input_ca_crl input_profile input_cn input_flags input_f_vrfy input_p_vrfy input_rs_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Performs the same job as `mbedtls_crt_verify_with_profile`()
  but can return early and restart according to the limit
  set with `mbedtls_ecp_set_max_ops`() to reduce blocking.

  </details>

  **C implementation:** [x509_crt.c:3210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3210)

  Source: [x509_crt.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-719) · [LMX adapter: crypto.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1284) · [x509_crt.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-745) · [LMX adapter: crypto.lm2:1284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bf959222658cea2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1250)

  Version of `mbedtls_x509_crt_verify_with_profile`() which uses a callback to acquire the list of trusted CA certificates.

  **Result:** See `mbedtls_crt_verify_with_profile`().

  **Call shape [`mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/crypto.lm2#L1250):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_with_ca_cb(input_crt input_f_ca_cb input_p_ca_cb input_profile input_cn input_flags input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Verify the certificate validity (user-chosen profile, CA callback,
  not restartable).

  </details>

  **C implementation:** [x509_crt.c:3195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3195)

  Source: [x509_crt.c:3191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3191) · [x509_crt.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-789) · [LMX adapter: crypto.lm2:1225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_acd863fb984df0ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/crypto.lm2#L1279)

  Verify a chain of certificates with respect to a configurable security profile.

  **Result:** `0` if the chain is valid with respect to the
  passed CN, CAs, CRLs and security profile.
  #MBEDTLS_ERR_X509_CERT_VERIFY_FAILED in case the
  certificate chain verification failed. In this case,
  Another negative error code in case of a fatal error
  encountered during the verification process.

  **Call shape [`mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/crypto.lm2#L1279):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_verify_with_profile(input_crt input_trust_ca input_ca_crl input_profile input_cn input_flags input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  *flags will have one or more
  MBEDTLS_X509_BADCERT_XXX or `MBEDTLS_X509_BADCRL_XXX`
  flags set.

  Verify the certificate validity (user-chosen profile, not restartable)

  note: Same as `mbedtls_x509_crt_verify`(), but with explicit
  security profile.

  note: The restrictions on keys (RSA minimum size, allowed curves
  for ECDSA) apply to all certificates: trusted root,
  intermediate CAs if any, and end entity certificate.

  </details>

  **C implementation:** [x509_crt.c:3176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3176)

  Source: [x509_crt.c:3173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3173) · [x509_crt.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-677) · [LMX adapter: crypto.lm2:1255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1255)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b361e6572d506f7b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-writing"></a>
## Certificate creation and writing

Populate fields and extensions, supply the signing key, then produce PEM or DER output.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`csr` is a parsed certificate request; `ctx` is a certificate or request writer. Free releases the resources of its object type.

- [`crypto\certificate\mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1905)

  Unallocate all CSR data

  **Call shape [`mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1905):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_free(input_csr)
  ```

  <a id="worked-capi_51658d764a5b20e8"></a>
  **LMX example · `mbedtls_x509_csr_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      crypto\certificate\mbedtls\mbedtls_x509_csr_free(csr)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mbedtls_x509_csr_free`.

  **C implementation:** [x509_csr.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-626)

  Source: [x509_csr.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-212) · [LMX adapter: crypto.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1900) · [x509_csr.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-217) · [LMX adapter: crypto.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51658d764a5b20e8).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1964)

  Free the contents of a CRT write context

  **Call shape [`mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1964):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_free(input_ctx)
  ```

  **C implementation:** [x509write_crt.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-47)

  Source: [x509_crt.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1154) · [LMX adapter: crypto.lm2:1959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1959) · [x509_crt.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1159) · [LMX adapter: crypto.lm2:1959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b57c28bc8a9f0654).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1980)

  Free the contents of a CSR context

  **Call shape [`mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/crypto.lm2#L1980):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_free(input_ctx)
  ```

  **C implementation:** [x509write_csr.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-44)

  Source: [x509_csr.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-326) · [LMX adapter: crypto.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1975) · [x509_csr.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-331) · [LMX adapter: crypto.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_129bd39656e7070d).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Meaning and use |
| --- | --- |
| `csr` | Parsed CSR whose details are formatted. |
| `buf`, `size`, `prefix` | Output text, buffer capacity in bytes and prefix for each line. |

- [`crypto\certificate\mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/crypto.lm2#L953)

  Returns an informational string about the CSR.

  **Result:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Call shape [`mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/crypto.lm2#L953):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_info(input_buf input_size input_prefix input_csr)
  ```

  <a id="worked-capi_9f6b08930795f386"></a>
  **LMX example · `mbedtls_x509_csr_info`**

  Compare the result of `mbedtls_x509_csr_info` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := crypto\certificate\mbedtls\mbedtls_x509_csr_info(buf size prefix csr)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Return an informational string about the CSR.

  </details>

  **C implementation:** [x509_csr.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-537)

  Source: [x509_csr.c:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-534) · [x509_csr.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-189) · [LMX adapter: crypto.lm2:940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f6b08930795f386).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`csr` or `ctx` points to storage for a request/parser/writer; init prepares the corresponding object.

- [`crypto\certificate\mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1911)

  Initialize a CSR

  **Call shape [`mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1911):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_csr_init(input_csr)
  ```

  <a id="worked-capi_29b7bbdb871e3583"></a>
  **LMX example · `mbedtls_x509_csr_init`**

  Call `mbedtls_x509_csr_init` only after a settings change.

  ```lm2
  if: settingsChanged
      crypto\certificate\mbedtls\mbedtls_x509_csr_init(csr)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [x509_csr.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_csr.c&lang=en#line-618)

  Source: [x509_csr.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-205) · [LMX adapter: crypto.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1900) · [x509_csr.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-210) · [LMX adapter: crypto.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_29b7bbdb871e3583).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1970)

  Initialize a CRT writing context

  **Call shape [`mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1970):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  References:
  - certificates: RFC 5280, updated by RFC 6818
  - CSRs: PKCS#10 v1.7 aka RFC 2986
  - attributes: PKCS#9 v2.0 aka RFC 2985

  </details>

  **C implementation:** [x509write_crt.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-40)

  Source: [x509write_crt.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-7) · [x509_crt.h:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-934) · [LMX adapter: crypto.lm2:1959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1959)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b3bbf422f5ac1ae8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1986)

  Initialize a CSR context

  **Call shape [`mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/crypto.lm2#L1986):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  References:
  - CSRs: PKCS#10 v1.7 aka RFC 2986
  - attributes: PKCS#9 v2.0 aka RFC 2985

  </details>

  **C implementation:** [x509write_csr.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-39)

  Source: [x509write_csr.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-7) · [x509_csr.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-223) · [LMX adapter: crypto.lm2:1975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1975)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746b5949d70f3de1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Certificate/CSR writer object being configured. |
| `key`, `md_alg` | Key and signature hash algorithm. `set_issuer_key` supplies the issuer signing key, `set_subject_key` the subject public key; CSR uses the requester key. |
| `oid`, `oid_len`, `val`, `val_len`, `critical`, `exts` | Extension OID and DER value with byte lengths, critical flag; `exts` is a sequence of extended-key-usage OIDs. |
| `is_ca`, `max_pathlen`, `key_usage`, `ns_cert_type` | CA flag, maximum subordinate-CA path length and key/certificate usage bits. |
| `serial`, `serial_len` | Serial number as an MPI or big-endian byte array; `serial_len` is the array length. |
| `not_before`, `not_after` | UTC validity endpoints as `YYYYMMDDhhmmss` strings. |

- [`crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1947)

  Set the authorityKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_issuer_key() has been called before

  **Result:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1947):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_authority_key_identifier(input_ctx)
  ```

  **C implementation:** [x509write_crt.c:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-279)

  Source: [x509_crt.h:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1105) · [LMX adapter: crypto.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1939) · [x509_crt.h:1114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1114) · [LMX adapter: crypto.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_03e6724b606f7383).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/crypto.lm2#L1496)

  Set the basicConstraints extension for a CRT

  **Result:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/crypto.lm2#L1496):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_basic_constraints(input_ctx input_is_ca input_max_pathlen)
  ```

  **C implementation:** [x509write_crt.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-167)

  Source: [x509_crt.h:1079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1079) · [LMX adapter: crypto.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1485) · [x509_crt.h:1090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1090) · [LMX adapter: crypto.lm2:1485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1485)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3247c7e90639ebc3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1523)

  Set the Extended Key Usage Extension (e.g. MBEDTLS_OID_SERVER_AUTH)

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1523):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_ext_key_usage(input_ctx input_exts)
  ```

  **C implementation:** [x509write_crt.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-328)

  Source: [x509_crt.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1129) · [LMX adapter: crypto.lm2:1513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1513) · [x509_crt.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1139) · [LMX adapter: crypto.lm2:1513](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1513)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c504870534cd20f1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1467)

  Generic function to add to or replace an extension in the CRT

  **Result:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1467):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_extension(input_ctx input_oid input_oid_len input_critical input_val input_val_len)
  ```

  **C implementation:** [x509write_crt.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-158)

  Source: [x509_crt.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1061) · [LMX adapter: crypto.lm2:1450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1450) · [x509_crt.h:1074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1074) · [LMX adapter: crypto.lm2:1450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ee2b3155101d06dc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/crypto.lm2#L1563)

  Set the issuer key used for signing the certificate

  **Call shape [`mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/crypto.lm2#L1563):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_issuer_key(input_ctx input_key)
  ```

  **C implementation:** [x509write_crt.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-78)

  Source: [x509_crt.h:1044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1044) · [LMX adapter: crypto.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1556) · [x509_crt.h:1050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1050) · [LMX adapter: crypto.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1556)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b843348583e6a46).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1647)

  Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE | MBEDTLS_X509_KU_KEY_CERT_SIGN)

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1647):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_key_usage(input_ctx input_key_usage)
  ```

  **C implementation:** [x509write_crt.c:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-287)

  Source: [x509_crt.h:1117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1117) · [LMX adapter: crypto.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1638) · [x509_crt.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1126) · [LMX adapter: crypto.lm2:1638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1638)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_948b26ce13043c87).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1508)

  Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)

  **Call shape [`mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1508):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_md_alg(input_ctx input_md_alg)
  ```

  **C implementation:** [x509write_crt.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-66)

  Source: [x509_crt.h:1052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1052) · [LMX adapter: crypto.lm2:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1501) · [x509_crt.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1059) · [LMX adapter: crypto.lm2:1501](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_476b90a269518701).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1633)

  Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT | MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1633):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_ns_cert_type(input_ctx input_ns_cert_type)
  ```

  **C implementation:** [x509write_crt.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-369)

  Source: [x509_crt.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1142) · [LMX adapter: crypto.lm2:1624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1624) · [x509_crt.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1151) · [LMX adapter: crypto.lm2:1624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1624)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_534527cac3f2b72e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/crypto.lm2#L1537)

  Set the serial number for a Certificate.

  **Result:** 0 if successful

  **Call shape [`mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/crypto.lm2#L1537):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_serial(input_ctx input_serial)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated and will be removed in a
  future version of the library. Please use
  mbedtls_x509write_crt_set_serial_raw() instead.

  note: Even though the MBEDTLS_BIGNUM_C guard looks redundant since
  X509 depends on PK and PK depends on BIGNUM, this emphasizes
  a direct dependency between X509 and BIGNUM which is going
  to be deprecated in the future.

  </details>

  **C implementation:** [x509write_crt.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-99)

  Source: [x509_crt.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-952) · [LMX adapter: crypto.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1528) · [x509_crt.h:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-969) · [LMX adapter: crypto.lm2:1528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1528)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55fa5ddbe796efab).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/crypto.lm2#L1587)

  Set the serial number for a Certificate.

  **Result:** 0 if successful, or
  MBEDTLS_ERR_X509_BAD_INPUT_DATA if the provided input buffer
  is too big (longer than MBEDTLS_X509_RFC5280_MAX_SERIAL_LEN)

  **Call shape [`mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/crypto.lm2#L1587):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_serial_raw(input_ctx input_serial input_serial_len)
  ```

  **C implementation:** [x509write_crt.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-122)

  Source: [x509_crt.h:973](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-973) · [LMX adapter: crypto.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1575) · [x509_crt.h:986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-986) · [LMX adapter: crypto.lm2:1575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1575)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d10d8293e34a0524).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/crypto.lm2#L1570)

  Set the subject public key for the certificate

  **Call shape [`mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/crypto.lm2#L1570):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key(input_ctx input_key)
  ```

  **C implementation:** [x509write_crt.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-72)

  Source: [x509_crt.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1036) · [LMX adapter: crypto.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1556) · [x509_crt.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1042) · [LMX adapter: crypto.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1556)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4495b8b088474909).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1955)

  Set the subjectKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_subject_key() has been called before

  **Result:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L1955):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key_identifier(input_ctx)
  ```

  <a id="worked-capi_ddab7ee83b58725f"></a>
  **LMX example · `mbedtls_x509write_crt_set_subject_key_identifier`**

  Check whether `mbedtls_x509write_crt_set_subject_key_identifier` succeeded.

  ```lm2
  int:
      status := crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_key_identifier(ctx)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [x509write_crt.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-272)

  Source: [x509_crt.h:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1094) · [LMX adapter: crypto.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1939) · [x509_crt.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1103) · [LMX adapter: crypto.lm2:1939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1939)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ddab7ee83b58725f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/crypto.lm2#L1445)

  Set the validity period for a Certificate Timestamps should be in string format for UTC timezone i.e. "YYYYMMDDhhmmss" e.g. "20131231235959" for December 31st 2013 at 23:59:59

  **Result:** 0 if timestamp was parsed successfully, or
  a specific error code

  **Call shape [`mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/crypto.lm2#L1445):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_validity(input_ctx input_not_before input_not_after)
  ```

  **C implementation:** [x509write_crt.c:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-135)

  Source: [x509_crt.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-989) · [LMX adapter: crypto.lm2:1434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1434) · [x509_crt.h:1003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1003) · [LMX adapter: crypto.lm2:1434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1434)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9b9e3543540394c6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1684)

  Generic function to add to or replace an extension in the CSR

  **Result:** 0 if successful, or a MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/crypto.lm2#L1684):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_extension(input_ctx input_oid input_oid_len input_critical input_val input_val_len)
  ```

  **C implementation:** [x509write_csr.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-73)

  Source: [x509_csr.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-308) · [LMX adapter: crypto.lm2:1667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1667) · [x509_csr.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-321) · [LMX adapter: crypto.lm2:1667](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1667)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a97c6f41e8353990).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/crypto.lm2#L1722)

  Set the key for a CSR (public key will be included, private key used to sign the CSR when writing it)

  **Call shape [`mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/crypto.lm2#L1722):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_key(input_ctx input_key)
  ```

  **C implementation:** [x509write_csr.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-61)

  Source: [x509_csr.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-245) · [LMX adapter: crypto.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1715) · [x509_csr.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-252) · [LMX adapter: crypto.lm2:1715](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1715)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0933532e21e7f696).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1768)

  Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE | MBEDTLS_X509_KU_KEY_CERT_SIGN)

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/crypto.lm2#L1768):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_key_usage(input_ctx input_key_usage)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The  decipherOnly  flag from the Key Usage
  extension is represented by bit 8 (i.e.
  0x8000 ), which cannot typically be represented
  in an unsigned char. Therefore, the flag
  decipherOnly  (i.e.
  #MBEDTLS_X509_KU_DECIPHER_ONLY) cannot be set using this
  function.

  </details>

  **C implementation:** [x509write_csr.c:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-88)

  Source: [x509_csr.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-263) · [LMX adapter: crypto.lm2:1759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1759) · [x509_csr.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-280) · [LMX adapter: crypto.lm2:1759](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1759)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9bc2077bfa830330).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1696)

  Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)

  **Call shape [`mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L1696):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_md_alg(input_ctx input_md_alg)
  ```

  **C implementation:** [x509write_csr.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-56)

  Source: [x509_csr.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-254) · [LMX adapter: crypto.lm2:1689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1689) · [x509_csr.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-261) · [LMX adapter: crypto.lm2:1689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1689)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_70e7080c35764806).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1781)

  Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT | MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/crypto.lm2#L1781):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_ns_cert_type(input_ctx input_ns_cert_type)
  ```

  **C implementation:** [x509write_csr.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-111)

  Source: [x509_csr.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-296) · [LMX adapter: crypto.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1772) · [x509_csr.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-305) · [LMX adapter: crypto.lm2:1772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cb91089e7589546b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Certificate/CSR writer object receiving the fields. |
| `issuer_name`, `subject_name` | Issuer/subject DN attribute string, for example `CN=example,O=Example`. |
| `san_list` | Subject alternative-name list for the SAN extension. |
| `version` | `MBEDTLS_X509_CRT_VERSION_*` version code. |

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/crypto.lm2#L1415)

  Set the issuer name for a Certificate Issuer names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS CA"

  **Result:** 0 if issuer name was parsed successfully, or
  a specific error code

  **Call shape [`mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/crypto.lm2#L1415):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_issuer_name(input_ctx input_issuer_name)
  ```

  **C implementation:** [x509write_crt.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-91)

  Source: [x509_crt.h:1006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1006) · [LMX adapter: crypto.lm2:1405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1405) · [x509_crt.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1018) · [LMX adapter: crypto.lm2:1405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ff5f2ca2b133055e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1551)

  Set Subject Alternative Name

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1551):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_alternative_name(input_ctx input_san_list)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: "dnsName", "uniformResourceIdentifier", "IP address",
  "otherName", and "DirectoryName", as defined in RFC 5280,
  are supported.

  </details>

  **C implementation:** [x509write_crt.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-151)

  Source: [x509_crt.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-232) · [LMX adapter: crypto.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1542) · [x509_crt.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-244) · [LMX adapter: crypto.lm2:1542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1542)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_407dcc0b3988c4e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1429)

  Set the subject name for a Certificate Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"

  **Result:** 0 if subject name was parsed successfully, or
  a specific error code

  **Call shape [`mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1429):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_subject_name(input_ctx input_subject_name)
  ```

  **C implementation:** [x509write_crt.c:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-84)

  Source: [x509_crt.h:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1021) · [LMX adapter: crypto.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1419) · [x509_crt.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-1033) · [LMX adapter: crypto.lm2:1419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e1ea0f1e05ce5e0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/crypto.lm2#L1480)

  Set the version for a Certificate Default: MBEDTLS_X509_CRT_VERSION_3

  **Call shape [`mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/crypto.lm2#L1480):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_crt_set_version(input_ctx input_version)
  ```

  <a id="worked-capi_b62a65e226a8b98a"></a>
  **LMX example · `mbedtls_x509write_crt_set_version`**

  Call `mbedtls_x509write_crt_set_version` only after a settings change.

  ```lm2
  if: settingsChanged
      crypto\certificate\mbedtls\mbedtls_x509write_crt_set_version(ctx version)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  **C implementation:** [x509write_crt.c:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_crt.c&lang=en#line-60)

  Source: [x509_crt.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-941) · [LMX adapter: crypto.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1472) · [x509_crt.h:949](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-949) · [LMX adapter: crypto.lm2:1472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1472)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b62a65e226a8b98a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1710)

  Set Subject Alternative Name

  **Result:** 0 if successful, or MBEDTLS_ERR_X509_ALLOC_FAILED

  **Call shape [`mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/crypto.lm2#L1710):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_subject_alternative_name(input_ctx input_san_list)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Only "dnsName", "uniformResourceIdentifier" and "otherName",
  as defined in RFC 5280, are supported.

  </details>

  **C implementation:** [x509write_csr.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-82)

  Source: [x509_csr.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-282) · [LMX adapter: crypto.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1701) · [x509_csr.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-293) · [LMX adapter: crypto.lm2:1701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1701)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cafe7e3533775b2d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1662)

  Set the subject name for a CSR Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"

  **Result:** 0 if subject name was parsed successfully, or
  a specific error code

  **Call shape [`mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/crypto.lm2#L1662):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509write_csr_set_subject_name(input_ctx input_subject_name)
  ```

  **C implementation:** [x509write_csr.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509write_csr.c&lang=en#line-66)

  Source: [x509_csr.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-230) · [LMX adapter: crypto.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1652) · [x509_csr.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_csr.h&lang=en#line-242) · [LMX adapter: crypto.lm2:1652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1652)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fe6f42099d19971a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-properties"></a>
## Fields, extensions and resources

Queries read certificate fields; initialization and release manage the context lifetime.

| Arguments | Meaning and use |
| --- | --- |
| `crt`, `ctx`, `ext_type` | Certificate or restartable-verification state; `ext_type` is the extension mask to check. |
| `buf`, `size`, `prefix` | Output text representation, byte capacity and line prefix. |
| `dn`, `serial`, `san` | DN node, serial number or parsed SAN. `dn_get_next` advances to the next RDN; `free_subject_alt_name` releases SAN. |
| `head`, `name` | Output name list and input DN text for `string_to_names`. |
| `t1`, `t2`, `from`, `to` | Calendar values to compare; future/past checks compare `from/to` with the current system time. |
| `tt`, `now` | Input `mbedtls_time_t` time and output UTC calendar fields. |

- [`crypto\certificate\mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1871)

  Unallocate all certificate data

  **Call shape [`mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/crypto.lm2#L1871):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_free(input_crt)
  ```

  **C implementation:** [x509_crt.c:3237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3237)

  Source: [x509_crt.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-882) · [LMX adapter: crypto.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1866) · [x509_crt.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-887) · [LMX adapter: crypto.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cbf9b5f159d97c14).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/crypto.lm2#L1810)

  Access the ca_istrue field

  **Result:** `1` if this a CA certificate `0` otherwise.
  MBEDTLS_ERR_X509_INVALID_EXTENSIONS if the certificate does not contain
  the Optional Basic Constraint extension.

  **Call shape [`mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/crypto.lm2#L1810):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_get_ca_istrue(input_crt)
  ```

  **C implementation:** [x509_crt.c:3303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3303)

  Source: [x509_crt.h:919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-919) · [LMX adapter: crypto.lm2:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1802) · [x509_crt.h:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-929) · [LMX adapter: crypto.lm2:1802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1802)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6c78e4f53ccd0681).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L1052)

  Query certificate for given extension type

  **Result:** 0 if the given extension type is not present,
  non-zero otherwise

  **Call shape [`mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L1052):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_has_ext_type(input_ctx input_ext_type)
  ```

  **Implementation in header:** [x509_crt.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-913) · [LMX adapter: crypto.lm2:1042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1042)

  Source: [x509_crt.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-902) · [LMX adapter: crypto.lm2:1042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1042) · [x509_crt.h:913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-913) · [LMX adapter: crypto.lm2:1042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_699000f2ea9b5340).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/crypto.lm2#L935)

  Returns an informational string about the certificate.

  **Result:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Call shape [`mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/crypto.lm2#L935):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_info(input_buf input_size input_prefix input_crt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return an informational string about the certificate.

  </details>

  **C implementation:** [x509_crt.c:1756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1756)

  Source: [x509_crt.c:1751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-1751) · [x509_crt.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-569) · [LMX adapter: crypto.lm2:922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-922)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_309f97a65d8aeffd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1877)

  Initialize a certificate (chain)

  **Call shape [`mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/crypto.lm2#L1877):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_init(input_crt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize a certificate chain

  </details>

  **C implementation:** [x509_crt.c:3229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3229)

  Source: [x509_crt.c:3226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3226) · [x509_crt.h:875](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-875) · [LMX adapter: crypto.lm2:1866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1866)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b15720dcc292eb34).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L1888)

  Free the components of a restart context

  **Call shape [`mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/crypto.lm2#L1888):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_restart_free(input_ctx)
  ```

  **C implementation:** [x509_crt.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3292)

  Source: [x509_crt.c:3289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3289) · [x509_crt.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-895) · [LMX adapter: crypto.lm2:1882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1882)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4db2f6af0d8766e5).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L1895)

  Initialize a restart context

  **Call shape [`mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/crypto.lm2#L1895):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_crt_restart_init(input_ctx)
  ```

  **C implementation:** [x509_crt.c:3274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3274)

  Source: [x509_crt.c:3271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_crt.c&lang=en#line-3271) · [x509_crt.h:890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509_crt.h&lang=en#line-890) · [LMX adapter: crypto.lm2:1882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1882)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_57086e73b16227bf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/crypto.lm2#L1923)

  Return the next relative DN in an X509 name.

  **Result:** Pointer to the first attribute-value pair of the
  next RDN in sequence, or NULL if end is reached.

  **Call shape [`mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/crypto.lm2#L1923):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_dn_get_next(input_dn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Intended use is to compare function result to dn->next
  in order to detect boundaries of multi-valued RDNs.

  </details>

  **Implementation in header:** [x509.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-354) · [LMX adapter: crypto.lm2:1916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1916)

  Source: [x509.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-343) · [LMX adapter: crypto.lm2:1916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1916) · [x509.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-354) · [LMX adapter: crypto.lm2:1916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1916)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4ce3df3163a60619).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/crypto.lm2#L1003)

  Store the certificate DN in printable form into buf; no more than size characters will be written.

  **Result:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Call shape [`mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/crypto.lm2#L1003):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_dn_gets(input_buf input_size input_dn)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Store the name in printable form into buf; no more
  than size characters will be written

  </details>

  **C implementation:** [x509.c:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-812)

  Source: [x509.c:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-808) · [x509.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-312) · [LMX adapter: crypto.lm2:992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-992)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6a1ea28e36e0ccf3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1934)

  Unallocate all data related to subject alternative name

  **Call shape [`mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/crypto.lm2#L1934):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_free_subject_alt_name(input_san)
  ```

  **C implementation:** [x509.c:1503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1503)

  Source: [x509.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-463) · [LMX adapter: crypto.lm2:1928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1928) · [x509.h:468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-468) · [LMX adapter: crypto.lm2:1928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1928)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_15e87e1e93d600a1).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/crypto.lm2#L987)

  Store the certificate serial in printable form into buf; no more than size characters will be written.

  **Result:** The length of the string written (not including the
  terminated nul byte), or a negative error code.

  **Call shape [`mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/crypto.lm2#L987):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_serial_gets(input_buf input_size input_serial)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Store the serial in printable form into buf; no more
  than size characters will be written

  </details>

  **C implementation:** [x509.c:945](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-945)

  Source: [x509.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-941) · [x509.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-363) · [LMX adapter: crypto.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-976)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_27d7fb2f92d9ceea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/crypto.lm2#L1797)

  Convert the certificate DN string `name` into a linked list of mbedtls_x509_name (equivalent to mbedtls_asn1_named_data).

  **Result:** 0 on success, or a negative error code.

  **Call shape [`mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/crypto.lm2#L1797):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_string_to_names(input_head input_name)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function allocates a linked list, and places the head
  pointer in `head.` This list must later be freed by a
  call to mbedtls_asn1_free_named_data_list().

  </details>

  **C implementation:** [x509_create.c:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509_create.c&lang=en#line-281)

  Source: [x509.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-325) · [LMX adapter: crypto.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1786) · [x509.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-341) · [LMX adapter: crypto.lm2:1786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1786)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9e93f22eaaacad15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L1834)

  Compare pair of mbedtls_x509_time.

  **Result:** < 0 if t1 is before t2
  0 if t1 equals t2
  > 0 if t1 is after t2

  **Call shape [`mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/crypto.lm2#L1834):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_cmp(input_t1 input_t2)
  ```

  **C implementation:** [x509.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1036)

  Source: [x509.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-376) · [LMX adapter: crypto.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1826) · [x509.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-386) · [LMX adapter: crypto.lm2:1826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1826)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5fdf193c11a623cd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/crypto.lm2#L899)

  Fill mbedtls_x509_time with provided mbedtls_time_t.

  **Result:** `0` on success
  A non-zero return value on failure.

  **Call shape [`mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/crypto.lm2#L899):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_gmtime(input_tt input_now)
  ```

  **C implementation:** [x509.c:1053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1053)

  Source: [x509.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-389) · [LMX adapter: crypto.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-890) · [x509.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-398) · [LMX adapter: crypto.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a90eb9fb7a2677e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/crypto.lm2#L1822)

  Check a given mbedtls_x509_time against the system time and tell if it's in the future.

  **Result:** 1 if the given time is in the future or an error occurred,
  0 otherwise.

  **Call shape [`mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/crypto.lm2#L1822):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_is_future(input_from)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Intended usage is "if( is_future( valid_from ) ) ERROR".
  Hence the return value of 1 if on internal errors.

  </details>

  **C implementation — source variants:** [x509.c:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1086) · [x509.c:1105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1105)

  Source: [x509.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-415) · [LMX adapter: crypto.lm2:1815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1815) · [x509.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-427) · [LMX adapter: crypto.lm2:1815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1815)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2db30f68c895ef4f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\certificate\mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/crypto.lm2#L1845)

  Check a given mbedtls_x509_time against the system time and tell if it's in the past.

  **Result:** 1 if the given time is in the past or an error occurred,
  0 otherwise.

  **Call shape [`mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/crypto.lm2#L1845):**

  ```lm2
  crypto\certificate\mbedtls\mbedtls_x509_time_is_past(input_to)
  ```

  <a id="worked-capi_101ccdbd31d66311"></a>
  **LMX example · `mbedtls_x509_time_is_past`**

  Record the answer from `mbedtls_x509_time_is_past` and count true results.

  ```lm2
  int: matches := 0, flag := crypto\certificate\mbedtls\mbedtls_x509_time_is_past(to)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  note: Intended usage is "if( is_past( valid_to ) ) ERROR".
  Hence the return value of 1 if on internal errors.

  </details>

  **C implementation — source variants:** [x509.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1075) · [x509.c:1099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fx509.c&lang=en#line-1099)

  Source: [x509.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-401) · [LMX adapter: crypto.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1838) · [x509.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fx509.h&lang=en#line-413) · [LMX adapter: crypto.lm2:1838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-1838)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_101ccdbd31d66311).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md)
