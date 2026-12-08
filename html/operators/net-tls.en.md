# TLS connections

TLS connections — the Mbed TLS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\tls`.

TLS protects an underlying transport connection. Prepare settings and trusted certificates, create a session, perform the handshake and then exchange data. Session reuse allows negotiated parameters to be resumed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L32247) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

## Contents

- [Contexts, protocols and options](#purpose-configuration)
- [Certificates and peer verification](#purpose-identity)
- [Secure connection establishment](#purpose-handshake)
- [Sessions and resumption](#purpose-sessions)
- [Secure data transfer](#purpose-io)

<a id="purpose-configuration"></a>
## Contexts, protocols and options

Configuration selects protocols, algorithms and transport callbacks before the handshake.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `ciphersuite_id`, `ciphersuite_name` | conf holds shared configuration and ssl connection state. A numeric ID or name selects a cipher-suite description. |
| `protos`, `ciphersuites`, `curves`, `groups`, `sig_algs`, `hashes`, `profiles`, `order` | Lists supply ALPN protocols, cipher suites, key-exchange groups, signature/hash algorithms, and SRTP profiles. Use the terminator specified for each list; order selects preference ordering. |
| `endpoint`, `transport`, `mode`, `limit`, `early_data_enabled`, `ems`, `mfl_code`, `ignore_other_cids`, `len` | endpoint selects client/server and transport TLS/DTLS; remaining options control anti-replay, bad-MAC limit, early data, extended master secret, and fragment size. For conf_cid, len is CID length and ignore_other_cids controls handling of other CIDs. |
| `f_async_sign`, `f_async_decrypt`, `f_async_resume`, `f_async_cancel`, `config_data`, `f_ca_cb`, `p_ca_cb`, `f_cookie_write`, `f_cookie_check`, `p_cookie`, `f_dbg`, `p_dbg`, `f_rng`, `p_rng` | Callbacks provide asynchronous private-key work, CA lookup, cookie writing/checking, diagnostics, and random bytes. Paired p_* values and config_data hold user state. |
| `ca_chain`, `ca_crl`, `crt`, `dhm_P`, `P_len`, `dhm_G`, `G_len`, `dhm_ctx`, `bitlen` | CA chain/CRL supplies trust and revocation data; crt supplies CA-name hints. DH takes modulus P and generator G with byte lengths or an existing dhm_ctx; bitlen is the minimum DH length in bits. |
| `buf`, `buf_len`, `olen` | Context_save writes state into buf of capacity buf_len and reports required/written length through olen; success resets ssl, which no longer represents the saved connection. Context_load reads len bytes from buf. |
| `prf`, `secret`, `slen`, `label`, `random`, `rlen`, `dstbuf`, `dlen` | PRF reads secret of length slen, label, and random data of length rlen; prf selects the algorithm and dstbuf receives dlen bytes. |

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32378)

  **Call shape [`mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32378):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_id(input_ciphersuite_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ciphersuites.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1862)

  Source: [ssl_ciphersuites.h:464](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L464)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3338ccb25d7041a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32266)

  **Call shape [`mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32266):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_string(input_ciphersuite_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ciphersuites.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1842)

  Source: [ssl_ciphersuites.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_935e8501d1dce361).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33020)

  Set the supported Application Layer Protocols.

  **Result:** 0 on success, or MBEDTLS_ERR_SSL_BAD_INPUT_DATA.

  **Call shape [`mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33020):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_alpn_protocols(input_conf input_protos)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2895)

  Source: [ssl.h:4302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4302) · [ssl.h:4314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4314)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_83efa9ea40a5edff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L33604)

  Configure asynchronous private key operation callbacks.

  **Call shape [`mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L33604):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_async_private_cb(input_conf input_f_async_sign input_f_async_decrypt input_f_async_resume input_f_async_cancel input_config_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3121)

  Source: [ssl.h:2976](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2976) · [ssl.h:3006](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3006)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9edee5b021cad9a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L33463)

  Set the trusted certificate callback.

  **Call shape [`mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L33463):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_cb(input_conf input_f_ca_cb input_p_ca_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1910)

  Source: [ssl.h:3641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3641) · [ssl.h:3692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_636168f3d6784d04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L33666)

  Set the data required to verify peer certificate

  **Call shape [`mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L33666):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_chain(input_conf input_ca_chain input_ca_crl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1894)

  Source: [ssl.h:3605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3605) · [ssl.h:3616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3616)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_99e0bffd0e9bad2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L33687)

  Specify the length of Connection IDs for incoming encrypted DTLS records, as well as the behaviour on unexpected CIDs.

  **Result:** `0` on success.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if `len`
  is too large.

  **Call shape [`mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L33687):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cid(input_conf input_len input_ignore_other_cids)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-82)

  Source: [ssl_tls.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L80) · [ssl.h:3555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3555)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_beea4094105e208d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33053)

  Set the list of allowed ciphersuites and the preference order. First in the list has the highest preference.

  **Call shape [`mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33053):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ciphersuites(input_conf input_ciphersuites)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1800)

  Source: [ssl.h:3461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3461) · [ssl.h:3502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3502)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_575a324f28f19b2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L33505)

  Set the allowed curves in order of preference.

  **Call shape [`mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L33505):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_curves(input_conf input_curves)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2765)

  Source: [ssl_tls.c:2757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2757) · [ssl.h:3954](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3954)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_28875745a6781058).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33349)

  Set the debug callback

  **Call shape [`mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33349):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dbg(input_conf input_f_dbg input_p_dbg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1692)

  Source: [ssl.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2270) · [ssl.h:2284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2284)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f251fdbbd8f9ebf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33098)

  Set the Diffie-Hellman public P and G values from big-endian binary presentations. (Default values: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)

  **Result:** 0 if successful

  **Call shape [`mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33098):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_bin(input_conf input_dhm_P input_P_len input_dhm_G input_G_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2682)

  Source: [ssl.h:3910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3910) · [ssl.h:3923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3923)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_456cdf4bbaeb4793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L33562)

  Set the Diffie-Hellman public P and G values, read from existing context (server-side only)

  **Result:** 0 if successful

  **Call shape [`mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L33562):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_ctx(input_conf input_dhm_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2701)

  Source: [ssl.h:3927](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3927) · [ssl.h:3936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d8d62ef6d03e5580).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L33717)

  Set the minimum length for Diffie-Hellman parameters. (Client-side only.) (Default: 1024 bits.)

  **Call shape [`mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L33717):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dhm_min_bitlen(input_conf input_bitlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2725)

  Source: [ssl_tls.c:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2722) · [ssl.h:3940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3940)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fc09e4af65bfeac0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L33536)

  Set DN hints sent to client in CertificateRequest message

  **Call shape [`mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L33536):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dn_hints(input_conf input_crt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3633)

  Source: [ssl.h:3621](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3621) · [ssl.h:3633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3633)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_95ffe9d92893b6e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33004)

  Enable or disable anti-replay protection for DTLS. (DTLS only, no effect on TLS.) Default: enabled.

  **Call shape [`mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33004):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_anti_replay(input_conf input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1642)

  Source: [ssl.h:3149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3149) · [ssl.h:3164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3164)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e91d0d2ca784c53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L33729)

  Set a limit on the number of records with a bad MAC before terminating the connection. (DTLS only, no effect on TLS.) Default: 0 (disabled).

  **Call shape [`mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L33729):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_badmac_limit(input_conf input_limit)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1648)

  Source: [ssl.h:3167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3167) · [ssl.h:3190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3190)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d244d84ae50caae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L33620)

  Register callbacks for DTLS cookies (Server only. DTLS only.)

  **Call shape [`mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L33620):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_cookies(input_conf input_f_cookie_write input_f_cookie_check input_p_cookie)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls12_server.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=en#line-68)

  Source: [ssl.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3090) · [ssl.h:3118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3118)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_035ba72b033d8629).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L33523)

  Set the supported DTLS-SRTP protection profiles.

  **Result:** 0 on success
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA when the list of
  protection profiles is incorrect.

  **Call shape [`mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L33523):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_srtp_protection_profiles(input_conf input_profiles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2952)

  Source: [ssl.h:4362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4362) · [ssl.h:4381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_236598e8b073a198).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33193)

  Set the early data mode Default: disabled on server and client

  **Call shape [`mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33193):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_early_data(input_conf input_early_data_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1814)

  Source: [ssl.h:2174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2174) · [ssl.h:2200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d4b3d70f72276dfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33204)

  Set the current endpoint type

  **Call shape [`mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33204):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_endpoint(input_conf input_endpoint)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1631)

  Source: [ssl_tls.c:1628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1628) · [ssl.h:2108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2108)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b70d269742e02fdc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L32982)

  Enable or disable Extended Master Secret negotiation. (Default: MBEDTLS_SSL_EXTENDED_MS_ENABLED)

  **Call shape [`mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L32982):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_extended_master_secret(input_conf input_ems)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3026)

  Source: [ssl.h:4539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4539) · [ssl.h:4550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5686907876a2099b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33131)

  Set the allowed groups in order of preference.

  **Call shape [`mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33131):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_groups(input_conf input_groups)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2777)

  Source: [ssl_tls.c:2774](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2774) · [ssl.h:4000](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4000)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_76a7427e60b16453).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L33705)

  Set the maximum fragment length to emit and/or negotiate. (Typical: the smaller of #MBEDTLS_SSL_IN_CONTENT_LEN and #MBEDTLS_SSL_OUT_CONTENT_LEN, usually `2^14` bytes) (Server: set maximum fragment length to emit, usually negotiated by the client during handshake) (Client: set maximum fragment length to emit *and* negotiate with the server during handshake) (Default: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)

  **Result:** 0 if successful or MBEDTLS_ERR_SSL_BAD_INPUT_DATA

  **Call shape [`mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L33705):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_frag_len(input_conf input_mfl_code)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3033)

  Source: [ssl.h:4568](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4568) · [ssl.h:4606](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4606)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_045f75a2976a6e08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33229)

  Pick the ciphersuites order according to the second parameter in the SSL Server module (MBEDTLS_SSL_SRV_C). (Default, if never called: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)

  **Call shape [`mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33229):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_preference_order(input_conf input_order)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls12_server.c:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=en#line-4306)

  Source: [ssl.h:4610](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4610) · [ssl.h:4619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4619)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4dcd35d4717429d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L33576)

  Set the random number generator callback

  **Call shape [`mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L33576):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_rng(input_conf input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1684)

  Source: [ssl.h:2255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2255) · [ssl.h:2266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c4441e224880d7ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33145)

  Configure allowed signature algorithms for use in TLS key exchange.

  **Call shape [`mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33145):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_algs(input_conf input_sig_algs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2745)

  Source: [ssl_tls.c:2744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2744) · [ssl.h:4077](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4077)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56116e47fd87ab04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33065)

  Set the allowed hashes for signatures during the handshake.

  **Call shape [`mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33065):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_hashes(input_conf input_hashes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2737)

  Source: [ssl_tls.c:2734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L2734) · [ssl.h:4042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc2280a87ea9452a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33280)

  Set the transport type (TLS or DTLS). Default: TLS

  **Call shape [`mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33280):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_transport(input_conf input_transport)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1636)

  Source: [ssl.h:2129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2129) · [ssl.h:2143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2143)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a9686cb055999dbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L33850)

  Load serialized connection data to an SSL context.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH if the serialized data
  comes from a different Mbed TLS version or build.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if input data is invalid.

  **Call shape [`mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L33850):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_load(input_ssl input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5599)

  Source: [ssl_tls.c:5596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5596) · [ssl.h:5678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5678)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b740677474e23180).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34300)

  Save an active connection as serialized data in a buffer. This allows the freeing or re-using of the SSL context while still picking up the connection later in a way that it entirely transparent to the peer.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL if `buf` is too small.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED if memory allocation failed
  while resetting the context.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if a handshake is in
  progress, or there is pending data for reading or sending,
  or the connection does not use DTLS 1.2 with an AEAD
  ciphersuite, or renegotiation is enabled.

  **Call shape [`mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34300):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_save(input_ssl input_buf input_buf_len input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5127)

  Source: [ssl_tls.c:5089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5089) · [ssl.h:5604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5604)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d355874ce8776f86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L34523)

  **Call shape [`mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L34523):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_list_ciphersuites()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation — source variants:** [ssl_ciphersuites.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1796) · [ssl_ciphersuites.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1814)

  Source: [ssl_ciphersuites.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf03703c910fc4c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L32824)

  TLS-PRF function for key derivation.

  **Result:** 0 on success. An SSL specific error on failure.

  **Call shape [`mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L32824):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_tls_prf(input_prf input_secret input_slen input_label input_random input_rlen input_dstbuf input_dlen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-469)

  Source: [ssl.h:5827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5827) · [ssl.h:5842](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5842)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8dc63f728a2243a3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `info`, `ciphersuite_name`, `ciphersuite_id`, `profile` | conf/ssl selects a configuration or connection; info is a cipher-suite description. Cipher names/IDs and profile are converted to the corresponding description. |
| `tls_version`, `major`, `minor`, `max_early_data_size` | conf_min/max functions set version bounds: tls_version is an enum value and major/minor the older representation. max_early_data_size limits early data in bytes. |
| `support_mki_value`, `mki_value`, `mki_len` | support_mki_value enables SRTP MKI; mki_value holds a key identifier of mki_len bytes. |
| `enabled`, `own_cid`, `own_cid_len` | get_own_cid outputs receive the CID-enabled flag, bytes, and length. own_cid has MBEDTLS_SSL_CID_IN_LEN_MAX capacity. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L34542)

  **Call shape [`mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L34542):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_id(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl_ciphersuites.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-471)

  Source: [ssl_ciphersuites.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1c862de0c6bdf45a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L34533)

  **Call shape [`mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L34533):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_name(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl_ciphersuites.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-466)

  Source: [ssl_ciphersuites.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L466)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f976055b824ec16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L34574)

  Retrieve the configuration data set by mbedtls_ssl_conf_async_private_cb().

  **Result:** The configuration data set by
  mbedtls_ssl_conf_async_private_cb().

  **Call shape [`mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L34574):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_async_config_data(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3136)

  Source: [ssl.h:3013](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3013) · [ssl.h:3021](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3021)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fef002cc15ab010a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L34563)

  Get the current endpoint type

  **Result:** Endpoint type, either MBEDTLS_SSL_IS_CLIENT
  or MBEDTLS_SSL_IS_SERVER

  **Call shape [`mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L34563):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_endpoint(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2124)

  Source: [ssl.h:2116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2116) · [ssl.h:2124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6b9ebe2a57d44dcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34786)

  Retrieve the user data in an SSL configuration as an integer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34786):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_n(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2906)

  Source: [ssl.h:2896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2896) · [ssl.h:2906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2906)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6978dad60671b81e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34775)

  Retrieve the user data in an SSL configuration as a pointer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34775):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_p(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2890)

  Source: [ssl.h:2880](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2880) · [ssl.h:2890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b056455ebcbac4f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L33753)

  Set the maximum amount of 0-RTT data in bytes Default: #MBEDTLS_SSL_MAX_EARLY_DATA_SIZE

  **Call shape [`mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L33753):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_early_data_size(input_conf input_max_early_data_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1821)

  Source: [ssl.h:2204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2204) · [ssl.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2228)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d1ac4a11c210731).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33419)

  Set the maximum supported version sent from the client side and/or accepted at the server side.

  **Call shape [`mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33419):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_tls_version(input_conf input_tls_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4460)

  Source: [ssl.h:4448](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4448) · [ssl.h:4460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4460)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ad3b61b879d62d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33308)

  Set the maximum supported version sent from the client side and/or accepted at the server side.

  **Call shape [`mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33308):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_version(input_conf input_major input_minor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2999)

  Source: [ssl.h:4427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4427) · [ssl.h:4444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4444)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2bf02a9c1d512f2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33427)

  Set the minimum supported version sent from the client side and/or accepted at the server side.

  **Call shape [`mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L33427):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_tls_version(input_conf input_tls_version)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4517)

  Source: [ssl.h:4505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4505) · [ssl.h:4517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4517)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_850a5aa1e4685be1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33317)

  Set the minimum accepted SSL/TLS protocol version

  **Call shape [`mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33317):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_version(input_conf input_major input_minor)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3004)

  Source: [ssl.h:4467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4467) · [ssl.h:4501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0718942e0dc46e19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33268)

  Manage support for mki(master key id) value in use_srtp extension. MKI is an optional part of SRTP used for key management and re-keying. See RFC3711 section 3.1 for details. The default value is #MBEDTLS_SSL_DTLS_SRTP_MKI_UNSUPPORTED.

  **Call shape [`mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33268):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_srtp_mki_value_supported(input_conf input_support_mki_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2929)

  Source: [ssl.h:4346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4346) · [ssl.h:4359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_74e5bd03726241c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L34675)

  Return the SSL configuration structure associated with the given SSL context.

  **Result:** Pointer to the SSL configuration associated with `ssl.`

  **Call shape [`mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L34675):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_get_config(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2298)

  Source: [ssl.h:2288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2288) · [ssl.h:2298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a383c763e28b1a0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34316)

  Set the mki_value for the current DTLS-SRTP session.

  **Result:** 0 on success
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE

  **Call shape [`mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34316):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_dtls_srtp_set_mki_value(input_ssl input_mki_value input_mki_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2935)

  Source: [ssl.h:4385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4385) · [ssl.h:4401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746d5dc7eeae7f45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L34587)

  Get the name of the negotiated Application Layer Protocol. This function should be called after the handshake is completed.

  **Result:** Protocol name, or NULL if no protocol was negotiated.

  **Call shape [`mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L34587):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_alpn_protocol(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2922)

  Source: [ssl.h:4316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4316) · [ssl.h:4325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50148febf4a6ceb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34664)

  Retrieve the asynchronous operation user context.

  **Result:** The asynchronous operation user context that was last
  set during the current handshake. If
  mbedtls_ssl_set_async_operation_data() has not yet been
  called during the current handshake, this function returns

  **Call shape [`mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34664):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_async_operation_data(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3141)

  Source: [ssl.h:3023](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3023) · [ssl.h:3037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_23eb3b692f81f948).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L34700)

  Return the number of application data bytes remaining to be read from the current record.

  **Result:** How many bytes are available in the application
  data record read buffer.

  **Call shape [`mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L34700):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_bytes_avail(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5588)

  Source: [ssl_msg.c:5585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_msg.c#L5585) · [ssl.h:4852](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4852)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6172b6075fb989a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L34594)

  Return the name of the current ciphersuite

  **Result:** a string containing the ciphersuite name

  **Call shape [`mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L34594):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3184)

  Source: [ssl.h:4892](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4892) · [ssl.h:4899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4899)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d5fd9f597860cbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32257)

  Return the ID of the ciphersuite associated with the given name

  **Result:** the ID with the ciphersuite or 0 if not found

  **Call shape [`mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32257):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id(input_ciphersuite_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ciphersuites.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1890)

  Source: [ssl.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2043) · [ssl.h:2051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2051)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91a400a77cbc5c84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L34619)

  Return the id of the current ciphersuite

  **Result:** a ciphersuite id

  **Call shape [`mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L34619):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id_from_ssl(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3175)

  Source: [ssl.h:4883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4883) · [ssl.h:4890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d35309cea96c41a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32278)

  Return the name of the ciphersuite associated with the given ID

  **Result:** a string containing the ciphersuite name

  **Call shape [`mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32278):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_name(input_ciphersuite_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ciphersuites.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1877)

  Source: [ssl.h:2033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2033) · [ssl.h:2041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2041)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4ffa4f0e043501b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L34840)

  Get the status of the negotiation of the use of early data.

  **Result:** #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if this function is called
  from the server-side.

  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if this function is called
  prior to completion of the handshake.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_NOT_INDICATED if the client
  has not indicated the use of early data to the server.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_ACCEPTED if the client has
  indicated the use of early data and the server has accepted
  it.

  #MBEDTLS_SSL_EARLY_DATA_STATUS_REJECTED if the client has
  indicated the use of early data but the server has rejected
  it. In this situation, the client may want to re-send the
  early data it may have tried to send by calling
  mbedtls_ssl_write_early_data() as ordinary post-handshake
  application data by calling mbedtls_ssl_write().

  **Call shape [`mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L34840):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_early_data_status(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls13_client.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls13_client.c&lang=en#line-2347)

  Source: [ssl.h:5565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5565) · [ssl.h:5591](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5591)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0100501611ea13cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34161)

  Get information about our request for usage of the CID extension in the current connection.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34161):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_own_cid(input_ssl input_enabled input_own_cid input_own_cid_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-132)

  Source: [ssl.h:2434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2434) · [ssl.h:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d765d7283e12cfd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L32728)

  **Call shape [`mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L32728):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_srtp_profile_as_string(input_profile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4330)

  Source: [ssl.h:4330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4dee9d12cbe5c8c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34917)

  Retrieve the user data in an SSL context as an integer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34917):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_n(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2969)

  Source: [ssl.h:2959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2959) · [ssl.h:2969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2969)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5a1425638fdc2ff2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34906)

  Retrieve the user data in an SSL context as a pointer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34906):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_p(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2953)

  Source: [ssl.h:2943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2943) · [ssl.h:2953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2953)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3da6c841da593ff3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L34601)

  Return the current TLS version

  **Result:** a string containing the TLS version

  **Call shape [`mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L34601):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3193)

  Source: [ssl.h:4919](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4919) · [ssl.h:4926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4926)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02859286543d80c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L34651)

  Return the (D)TLS protocol version negotiated in the given connection.

  **Result:** The negotiated protocol version.

  **Call shape [`mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L34651):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version_number(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4913)

  Source: [ssl.h:4902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4902) · [ssl.h:4913](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4913)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3c1138d6a45cb1bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `endpoint`, `transport`, `preset` | Config_defaults fills a configuration from role, transport, and preset; setup associates initialized ssl with conf. |
| `n`, `p`, `ctx` | n/p sets a user number or pointer on a configuration/connection. In set_async_operation_data, ctx is operation state; in cookie functions it is a DTLS-cookie context. |
| `f_rng`, `p_rng`, `delay` | Cookie_setup takes a random-byte generator and its state. delay is cookie lifetime: seconds when time is available, otherwise the number of issued cookies; 0 disables expiration. |
| `p_bio`, `f_send`, `f_recv`, `f_recv_timeout`, `p_timer`, `f_set_timer`, `f_get_timer` | Transport callbacks send/receive encrypted data with p_bio; timer callbacks service DTLS timeouts with p_timer. |
| `enable`, `own_cid`, `own_cid_len`, `info`, `ilen`, `allow_packing`, `mtu` | enable and own_cid configure the local CID. info/ilen supplies the client transport ID for DTLS cookies. allow_packing permits record packing; mtu limits datagram byte size. |
| `ca_chain`, `ca_crl`, `crt`, `pw`, `pw_len`, `pwd` | The current handshake receives a trust chain/CRL and CA hints. EC-JPAKE takes password pw of pw_len bytes or opaque key ID pwd. |

- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L33790)

  Set the user data in an SSL configuration to an integer.

  **Call shape [`mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L33790):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_n(input_conf input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2873)

  Source: [ssl.h:2866](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2866) · [ssl.h:2873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2873)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ab04621720bcbf2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L33475)

  Set the user data in an SSL configuration to a pointer.

  **Call shape [`mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L33475):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_p(input_conf input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2859)

  Source: [ssl.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2849) · [ssl.h:2859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_27e770f665a69aae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33335)

  Load reasonable default SSL configuration values. (You need to call mbedtls_ssl_config_init() first.)

  **Result:** 0 if successful, or
  MBEDTLS_ERR_XXX_ALLOC_FAILED on memory allocation error.

  **Call shape [`mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33335):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_defaults(input_conf input_endpoint input_transport input_preset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:5927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5927)

  Source: [ssl_tls.c:5924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5924) · [ssl.h:5784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5784)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c557f7a29541c419).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L34430)

  Set expiration delay for cookies (Default MBEDTLS_SSL_COOKIE_TIMEOUT)

  **Call shape [`mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L34430):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_set_timeout(input_ctx input_delay)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cookie.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-80)

  Source: [ssl_cookie.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L76) · [ssl_cookie.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ff3bc3e9556d562f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L34417)

  Setup cookie context (generate keys)

  **Call shape [`mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L34417):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_setup(input_ctx input_f_rng input_p_rng)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cookie.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-104)

  Source: [ssl_cookie.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L69) · [ssl_cookie.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L72)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52882d721535dfaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34023)

  Retrieve the asynchronous operation user context.

  **Call shape [`mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34023):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_async_operation_data(input_ssl input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3150)

  Source: [ssl.h:3039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3039) · [ssl.h:3050](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3050)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_edfb86301c55ae30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34052)

  Set the underlying BIO callbacks for write, read and read-with-timeout.

  **Call shape [`mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34052):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_bio(input_ssl input_p_bio input_f_send input_f_recv input_f_recv_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1700)

  Source: [ssl.h:2304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2304) · [ssl.h:2334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1d272ce0b9947dce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L33966)

  Configure the use of the Connection ID (CID) extension in subsequent handshakes.

  **Result:** `0` on success. In this case, the CID configuration
  applies to subsequent handshakes.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L33966):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_cid(input_ssl input_enable input_own_cid input_own_cid_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-100)

  Source: [ssl.h:2345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2345) · [ssl.h:2429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2429)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_14165147fe78d4fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L33900)

  Set client's transport-level identification info. (Server only. DTLS only.)

  **Result:** 0 on success,
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA if used on client,
  MBEDTLS_ERR_SSL_ALLOC_FAILED if out of memory.

  **Call shape [`mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L33900):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_client_transport_id(input_ssl input_info input_ilen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls12_server.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=en#line-48)

  Source: [ssl.h:3123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3123) · [ssl.h:3142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7a52eaa387f3e70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L34375)

  Allow or disallow packing of multiple handshake records within a single datagram.

  **Call shape [`mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L34375):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_datagram_packing(input_ssl input_allow_packing)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1655)

  Source: [ssl.h:3194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3194) · [ssl.h:3222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3222)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d2a68c5d8606f29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34205)

  Set the data required to verify peer certificate for the current handshake

  **Call shape [`mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34205):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ca_chain(input_ssl input_ca_chain input_ca_crl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1941)

  Source: [ssl.h:4189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4189) · [ssl.h:4200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4200)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0da4bfe23e3516c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34115)

  Set DN hints sent to client in CertificateRequest message

  **Call shape [`mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34115):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_dn_hints(input_ssl input_crt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1950)

  Source: [ssl.h:4205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4205) · [ssl.h:4215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_66000048fce30246).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L33930)

  Set the EC J-PAKE password for current handshake.

  **Result:** 0 on success, or a negative error code.

  **Call shape [`mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L33930):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password(input_ssl input_pw input_pw_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [ssl_tls.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2034) · [ssl_tls.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2093)

  Source: [ssl.h:4261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4261) · [ssl.h:4279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7123b2f4605509cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34010)

  Set the EC J-PAKE opaque password for current handshake.

  **Result:** 0 on success, or a negative error code.

  **Call shape [`mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34010):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password_opaque(input_ssl input_pwd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2071)

  Source: [ssl.h:4283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4283) · [ssl.h:4297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_696d0506754a164e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L34390)

  Set the Maximum Transport Unit (MTU). Special value: 0 means unset (no limit). This represents the maximum size of a datagram payload handled by the transport layer (usually UDP) as determined by the network link and stack. In practice, this controls the maximum size datagram the DTLS layer will pass to the f_send() callback set using `mbedtls_ssl_set_bio`().

  **Call shape [`mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L34390):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_mtu(input_ssl input_mtu)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1713)

  Source: [ssl.h:2512](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2512) · [ssl.h:2551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2551)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f06cf9086c412951).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34068)

  Set the timer callbacks (Mandatory for DTLS.)

  **Call shape [`mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34068):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_timer_cb(input_ssl input_p_timer input_f_set_timer input_f_get_timer)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1724)

  Source: [ssl.h:2644](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2644) · [ssl.h:2664](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2664)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5190f7ba22d80092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34402)

  Set the user data in an SSL context to an integer.

  **Call shape [`mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34402):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_n(input_ssl input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2936)

  Source: [ssl.h:2929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2929) · [ssl.h:2936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ce7b1bebd0defa8d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34034)

  Set the user data in an SSL context to a pointer.

  **Call shape [`mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34034):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_p(input_ssl input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2922)

  Source: [ssl.h:2912](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2912) · [ssl.h:2922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2922)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69508b38a00b7247).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34082)

  Set up an SSL context for use

  **Result:** 0 if successful, or MBEDTLS_ERR_SSL_ALLOC_FAILED if
  memory allocation failed

  **Call shape [`mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34082):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_setup(input_ssl input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1384)

  Source: [ssl_tls.c:1380](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1380) · [ssl.h:2062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2062)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00457f07f7cc4342).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conf`, `ctx`, and `ssl` are respectively TLS configuration, cookie context, and connection. The corresponding free function releases their owned resources.

- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L34795)

  Free an SSL configuration context

  **Call shape [`mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L34795):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_free(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-6156)

  Source: [ssl_tls.c:6153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L6153) · [ssl.h:5802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5802)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_322be2c7778cc2f9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L34942)

  Free cookie context

  **Call shape [`mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L34942):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cookie.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-85)

  Source: [ssl_cookie.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L87) · [ssl_cookie.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46d14b012a9b2b06).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L34926)

  Free referenced items in an SSL context and clear memory

  **Call shape [`mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L34926):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_free(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5616)

  Source: [ssl_tls.c:5613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5613) · [ssl.h:5596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5596)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_144d5377e6f3d506).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`conf`, `ctx`, and `ssl` are caller-allocated configuration, cookie, and connection structures. Init prepares them for subsequent setup and use.

- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L34802)

  Initialize an SSL configuration context Just makes the context ready for mbedtls_ssl_config_defaults() or mbedtls_ssl_config_free().

  **Call shape [`mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L34802):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_init(input_conf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:5691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5691)

  Source: [ssl_tls.c:5688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L5688) · [ssl.h:5772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5772)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_35bc1a3d2b1a0f1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L34948)

  Initialize cookie context

  **Call shape [`mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L34948):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cookie.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-61)

  Source: [ssl_cookie.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_cookie.c#L55) · [ssl_cookie.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cookie.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1320d2d257c02851).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L34932)

  Initialize an SSL context Just makes the context ready for mbedtls_ssl_setup() or mbedtls_ssl_free()

  **Call shape [`mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L34932):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_init(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1316)

  Source: [ssl_tls.c:1313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1313) · [ssl.h:2053](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2053)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b844e25a57e75b7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-identity"></a>
## Certificates and peer verification

Trusted certificates and the expected peer name define remote-peer requirements.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `info` | ssl is the connection to query; queries return its hostname, peer certificate, or verification flags. info selects a cipher suite whose key length is returned in bits. |
| `name_len`, `enabled`, `peer_cid`, `peer_cid_len` | Get_hs_sni returns SNI-name bytes and writes their length to name_len. Get_peer_cid fills enabled, peer_cid, and its length; buffer capacity is MBEDTLS_SSL_CID_OUT_LEN_MAX. |

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34551)

  **Call shape [`mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34551):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen(input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ciphersuites.c:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1903)

  Source: [ssl_ciphersuites.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ciphersuites.h#L476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c2247abdfd7ddbcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L34815)

  Get the hostname that checked against the received server certificate. It is used to set the ServerName TLS extension, too, if that extension is enabled. (client-side only)

  **Result:** const pointer to the hostname value

  **Call shape [`mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L34815):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hostname(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4142)

  Source: [ssl.h:4132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4132) · [ssl.h:4142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_614fe4d72c306c5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34224)

  Retrieve SNI extension value for the current handshake. Available in `f_cert_cb` of `mbedtls_ssl_conf_cert_cb`(), this is the same value passed to `f_sni` callback of mbedtls_ssl_conf_sni() and may be used instead of mbedtls_ssl_conf_sni().

  **Result:** const pointer to SNI extension value.
  - value is valid only when called in `f_cert_cb`
  registered with `mbedtls_ssl_conf_cert_cb`().
  - value is NULL if SNI extension is not present.
  - value is not '\0'-terminated. Use `name_len` for len.
  - value must not be freed.

  **Call shape [`mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34224):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hs_sni(input_ssl input_name_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1926)

  Source: [ssl.h:4149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4149) · [ssl.h:4167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4167)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7db9d97f32407e0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L34689)

  Return the peer certificate from the current connection.

  **Result:** The current peer certificate, if available.
  The returned certificate is owned by the SSL context and
  is valid only until the next call to the SSL API.
  `NULL` if no peer certificate is available. This might
  be because the chosen ciphersuite doesn't use CRTs
  (PSK-based ciphersuites, for example), or because
  #MBEDTLS_SSL_KEEP_PEER_CERTIFICATE has been disabled,
  allowing the stack to free the peer's CRT to save memory.

  **Call shape [`mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L34689):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cert(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3407)

  Source: [ssl.h:4986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4986) · [ssl.h:5016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5016)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_759374ca3404d3ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34138)

  Get information about the use of the CID extension in the current connection.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34138):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cid(input_ssl input_enabled input_peer_cid input_peer_cid_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-162)

  Source: [ssl.h:2468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2468) · [ssl.h:2505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2505)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d25abd9b26373505).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L34713)

  Return the result of the certificate verification

  **Result:** `0` if the certificate verification was successful.
  \c -1u if the result is not available. This may happen
  e.g. if the handshake aborts early, or a verification
  callback returned a fatal error.
  A bitwise combination of `MBEDTLS_X509_BADCERT_XXX`
  and `MBEDTLS_X509_BADCRL_XXX` failure flags; see x509.h.

  **Call shape [`mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L34713):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_verify_result(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3162)

  Source: [ssl_tls.c:3159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L3159) · [ssl.h:4869](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4869)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d3b708c51367862).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl`, `authmode`, `profile`, `cert_req_ca_list`, `own_cert`, `pk_key`, `kex_modes` | conf/ssl selects configuration or connection. authmode selects certificate-verification requirements; profile constrains certificates and cert_req_ca_list enables the CA list. own_cert/pk_key is the local certificate/key pair; kex_modes selects TLS 1.3 exchange modes. |
| `psk`, `psk_len`, `psk_identity`, `psk_identity_len` | PSK and its identity are bytes with lengths; in conf_psk_opaque, psk is a PSA key ID rather than a byte address. |
| `f_cert_cb`, `f_psk`, `p_psk`, `f_sni`, `p_sni`, `f_vrfy`, `p_vrfy` | Callbacks select a certificate, PSK by identity, SNI-specific settings, and verification result; p_psk/p_sni/p_vrfy holds user state. |
| `out`, `key_len`, `label`, `label_len`, `context`, `context_len`, `use_context` | Export_keying_material writes key_len bytes to out. label and its length distinguish the key purpose; use_context enables additional context/context_len. |

- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33173)

  Set the certificate verification mode Default: NONE on server, REQUIRED on client

  **Call shape [`mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33173):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_authmode(input_conf input_authmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1669)

  Source: [ssl.h:2145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2145) · [ssl.h:2171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b6825a8d9244aae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L33406)

  Set the certificate selection callback (server-side only).

  **Call shape [`mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L33406):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_cb(input_conf input_f_cert_cb)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2680)

  Source: [ssl.h:2670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2670) · [ssl.h:2680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2680)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8770af14e4ebc429).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L33548)

  Set the X.509 security profile used for verification

  **Call shape [`mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L33548):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_profile(input_conf input_profile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1832)

  Source: [ssl.h:3592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3592) · [ssl.h:3602](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3602)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2a830d4dc1a740bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L32971)

  Whether to send a list of acceptable CAs in CertificateRequest messages. (Default: do send)

  **Call shape [`mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L32971):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_req_ca_list(input_conf input_cert_req_ca_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3011)

  Source: [ssl.h:4554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4554) · [ssl.h:4563](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4563)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc996aa48e9e86b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L33652)

  Set own certificate chain and private key

  **Result:** 0 on success or MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Call shape [`mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L33652):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_own_cert(input_conf input_own_cert input_pk_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1887)

  Source: [ssl.h:3697](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3697) · [ssl.h:3733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3733)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d7a6fe34ea72de88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33118)

  Configure pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE if no more PSKs
  can be configured. In this case, the old PSK(s) remain intact.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33118):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk(input_conf input_psk input_psk_len input_psk_identity input_psk_identity_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2196)

  Source: [ssl.h:3739](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3739) · [ssl.h:3771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_22dd9c17076d8f0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L33364)

  Set the PSK callback (server-side only).

  **Call shape [`mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L33364):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_cb(input_conf input_f_psk input_p_psk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2362)

  Source: [ssl.h:3864](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3864) · [ssl.h:3902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf25b9a938aa3ce6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33449)

  Configure one or more opaque pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE if no more PSKs
  can be configured. In this case, the old PSK(s) remain intact.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33449):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_opaque(input_conf input_psk input_psk_identity input_psk_identity_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2319)

  Source: [ssl.h:3776](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3776) · [ssl.h:3813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3813)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_86cda8e0f50add2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L33378)

  Set server side ServerName TLS extension callback (optional, server-side only).

  **Call shape [`mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L33378):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sni(input_conf input_f_sni input_p_sni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2884)

  Source: [ssl.h:4232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4232) · [ssl.h:4254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_191de635002098c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33040)

  Set the supported key exchange modes for TLS 1.3 connections.

  **Call shape [`mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33040):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_key_exchange_modes(input_conf input_kex_modes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1807)

  Source: [ssl.h:3506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3506) · [ssl.h:3548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3548)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_521d96346ac7d9fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L33393)

  Set the verification callback (Optional).

  **Call shape [`mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L33393):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_verify(input_conf input_f_vrfy input_p_vrfy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1675)

  Source: [ssl.h:2235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2235) · [ssl.h:2250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2250)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4b40080bc0605811).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34344)

  TLS-Exporter to derive shared symmetric keys between server and client.

  **Result:** 0 on success.
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA if the handshake is not yet completed.
  An SSL-specific error on failure.

  **Call shape [`mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34344):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_export_keying_material(input_ssl input_out input_key_len input_label input_label_len input_context input_context_len input_use_context)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-10190)

  Source: [ssl.h:5855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5855) · [ssl.h:5877](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5877)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51321357f28e9167).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `hostname`, `authmode`, `own_cert`, `pk_key` | Settings apply to one connection or its current handshake: hostname supplies the peer name, authmode verification mode, and own_cert/pk_key the certificate/key pair. |
| `psk`, `psk_len` | Set_hs_psk takes psk_len secret bytes; set_hs_psk_opaque takes a PSA key ID as psk. |
| `f_export_keys`, `p_export_keys`, `f_vrfy`, `p_vrfy` | Key-export and verification callbacks receive their respective user-state pointers. |

- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34175)

  Configure a key export callback. (Default: none.)

  **Call shape [`mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34175):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_export_keys_cb(input_ssl input_f_export_keys input_p_export_keys)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3112)

  Source: [ssl.h:2827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2827) · [ssl.h:2845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2845)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bb1d0c75f781b9a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L33808)

  Set or reset the hostname to check against the received peer certificate. On a client, this also sets the ServerName TLS extension, if that extension is enabled. On a TLS 1.3 client, this also sets the server name in the session resumption ticket, if that feature is enabled.

  **Result:** 0 if successful, #MBEDTLS_ERR_SSL_ALLOC_FAILED on
  allocation failure, #MBEDTLS_ERR_SSL_BAD_INPUT_DATA on
  too long input hostname.

  Hostname set to the one provided on success (cleared
  when NULL). On allocation failure hostname is cleared.
  On too long input failure, old hostname is unchanged.

  **Call shape [`mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L33808):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hostname(input_ssl input_hostname)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2839)

  Source: [ssl.h:4099](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4099) · [ssl.h:4130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4130)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef3fc7f8e0868f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L33942)

  Set authmode for the current handshake.

  **Call shape [`mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L33942):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_authmode(input_ssl input_authmode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1957)

  Source: [ssl.h:4219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4219) · [ssl.h:4229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4229)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d4dce6d4da36ff3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34191)

  Set own certificate and key for the current handshake

  **Result:** 0 on success or MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Call shape [`mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34191):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_own_cert(input_ssl input_own_cert input_pk_key)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1933)

  Source: [ssl.h:4170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4170) · [ssl.h:4185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07c08b398ed5ed70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L33915)

  Set the pre-shared Key (PSK) for the current handshake.

  **Result:** `0` if successful.
  An `MBEDTLS_ERR_SSL_XXX` error code on failure.

  **Call shape [`mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L33915):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk(input_ssl input_psk input_psk_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2255)

  Source: [ssl.h:3819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3819) · [ssl.h:3835](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3835)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c703521245ac206).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33997)

  Set an opaque pre-shared Key (PSK) for the current handshake.

  **Result:** `0` if successful.
  An `MBEDTLS_ERR_SSL_XXX` error code on failure.

  **Call shape [`mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L33997):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk_opaque(input_ssl input_psk)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2347)

  Source: [ssl.h:3839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3839) · [ssl.h:3859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3859)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fd684eab918b6822).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L33981)

  Set a connection-specific verification callback (optional).

  **Call shape [`mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L33981):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_verify(input_ssl input_f_vrfy input_p_vrfy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1965)

  Source: [ssl.h:2555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2555) · [ssl.h:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_de0a20a80d83050f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-handshake"></a>
## Secure connection establishment

The handshake negotiates parameters and verifies peers; continue it as transport reads or writes are requested.

| Arguments | Purpose and use |
| --- | --- |
| `conf`, `ssl` | conf configures negotiation; ssl holds handshake/renegotiation progress. Handshake_step performs one step and is_handshake_over checks completion. |
| `min`, `max`, `allow_legacy`, `renegotiation`, `max_records`, `period` | min/max are DTLS timeout bounds in milliseconds. Flags control renegotiation; max_records limits waiting for the peer response. period is a record-counter threshold encoded as a big-endian 64-bit integer, not a time interval. |
| `dtls_srtp_info` | Output structure receiving the negotiated DTLS-SRTP profile and related parameters. |

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L33778)

  Set retransmit timeout values for the DTLS handshake. (DTLS only, no effect on TLS.)

  **Call shape [`mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L33778):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_handshake_timeout(input_conf input_min input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1661)

  Source: [ssl.h:3225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3225) · [ssl.h:3256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3256)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5cce765a69ec5b16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33158)

  Prevent or allow legacy renegotiation. (Default: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)

  **Call shape [`mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33158):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_legacy_renegotiation(input_conf input_allow_legacy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3046)

  Source: [ssl.h:4714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4714) · [ssl.h:4741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4741)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_557c9f02c85d8a28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33242)

  Enable / Disable renegotiation support for connection when initiated by peer (Default: MBEDTLS_SSL_RENEGOTIATION_DISABLED)

  **Call shape [`mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33242):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation(input_conf input_renegotiation)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3052)

  Source: [ssl.h:4694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4694) · [ssl.h:4711](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4711)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46fe76af87eaed95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33216)

  Enforce renegotiation requests. (Default: enforced, max_records = 16)

  **Call shape [`mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33216):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_enforced(input_conf input_max_records)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3057)

  Source: [ssl.h:4744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4744) · [ssl.h:4781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4781)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45c988ea5d84160b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33077)

  Set record counter threshold for periodic renegotiation. (Default: 2^48 - 1)

  **Call shape [`mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33077):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_period(input_conf input_period)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3062)

  Source: [ssl.h:4783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4783) · [ssl.h:4808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4808)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e0fca0091589b19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L32894)

  Get the negotiated DTLS-SRTP information: Protection profile and MKI value.

  **Call shape [`mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L32894):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_dtls_srtp_negotiation_result(input_ssl input_dtls_srtp_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2983)

  Source: [ssl.h:4404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4404) · [ssl.h:4422](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4422)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9ccc437a7b7e35df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L34862)

  Perform the SSL handshake

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_WANT_READ or #MBEDTLS_ERR_SSL_WANT_WRITE
  if the handshake is incomplete and waiting for data to
  be available for reading from or writing to the underlying
  transport - in this case you must call this function again
  when the underlying transport is ready for the operation.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS if an asynchronous
  operation is in progress (see
  mbedtls_ssl_conf_async_private_cb()) - in this case you
  must call this function again when the operation is ready.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS if a cryptographic
  operation is in progress (see mbedtls_ecp_set_max_ops()) -
  in this case you must call this function again to complete
  the handshake when you're done attending other tasks.
  #MBEDTLS_ERR_SSL_HELLO_VERIFY_REQUIRED if DTLS is in use
  and the client did not demonstrate reachability yet - in
  this case you must stop using the context (see below).
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET if a TLS 1.3
  NewSessionTicket message has been received. See the
  documentation of mbedtls_ssl_read() for more information
  about this error code.
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA if early data, as
  defined in RFC 8446 (TLS 1.3 specification), has been
  received as part of the handshake. This is server specific
  and may occur only if the early data feature has been
  enabled on server (see mbedtls_ssl_conf_early_data()
  documentation). You must call mbedtls_ssl_read_early_data()
  to read the early data before resuming the handshake.
  Another SSL error code - in this case you must stop using
  the context (see below).

  **Call shape [`mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L34862):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4677)

  Source: [ssl_tls.c:4674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4674) · [ssl.h:5051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5051)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f26d693f39a2ab5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L34869)

  Perform a single step of the SSL handshake

  **Result:** See mbedtls_ssl_handshake().

  **Call shape [`mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L34869):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake_step(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4588)

  Source: [ssl.h:5151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5151) · [ssl.h:5186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5186)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9b59fe02771060d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L34878)

  After calling mbedtls_ssl_handshake() to start the SSL handshake you can call this function to check whether the handshake is over for a given SSL context. This function should be also used to determine when to stop calling mbedtls_handshake_step() for that context.

  **Result:** `1` if handshake is over, `0` if it is still ongoing.

  **Call shape [`mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L34878):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_is_handshake_over(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5146)

  Source: [ssl.h:5135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5135) · [ssl.h:5146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5287956b5db49442).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L34887)

  Initiate an SSL renegotiation on the running connection. Client: perform the renegotiation right now. Server: request renegotiation, which will be performed during the next call to mbedtls_ssl_read() if honored by client.

  **Result:** 0 if successful, or any mbedtls_ssl_handshake() return
  value except #MBEDTLS_ERR_SSL_CLIENT_RECONNECT that can't
  happen during a renegotiation.

  **Call shape [`mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L34887):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_renegotiate(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4788)

  Source: [ssl_tls.c:4784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4784) · [ssl.h:5189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5189)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd50ad5e9fb2bb40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-sessions"></a>
## Sessions and resumption

Saved session data supports permitted resumption of a protected connection.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`cache`, `ctx`, and `session` are the session cache, ticket context, and saved session to release, respectively.

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L34757)

  Free referenced items in a cache context and clear memory

  **Call shape [`mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L34757):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_free(input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-390)

  Source: [ssl_cache.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L176) · [ssl_cache.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_795ffe3e44f5d086).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L34958)

  Free referenced items in an SSL session including the peer certificate and clear memory

  **Call shape [`mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L34958):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_free(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5011)

  Source: [ssl.h:5816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5816) · [ssl.h:5825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5825)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51219455e6be4ce9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L34974)

  Free a context's content and zeroize it.

  **Call shape [`mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L34974):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ticket.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-535)

  Source: [ssl_ticket.c:532](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_ticket.c#L532) · [ssl_ticket.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ade087c28481a06).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `cache`, `data`, `session_id`, `session_id_len` | cache/data selects the cache; cache_get looks up session_id of session_id_len bytes. Get_timeout returns cache lifetime in seconds. |
| `ssl`, `session`, `ticket_creation_time` | Get_session copies connection ssl’s session into session; cache_get also fills session. Other queries read it; ticket_creation_time receives ticket creation time in milliseconds. |

- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L32879)

  Cache get callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** `0` on success.
  #MBEDTLS_ERR_SSL_CACHE_ENTRY_NOT_FOUND if there is
  no cache entry with specified session ID found, or
  any other negative error code for other failures.

  **Call shape [`mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L32879):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get(input_data input_session_id input_session_id_len input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-74)

  Source: [ssl_cache.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L83) · [ssl_cache.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b801434d69547ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L34748)

  Get the cache timeout

  **Result:** cache entry timeout in seconds

  **Call shape [`mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L34748):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get_timeout(input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl_cache.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-161)

  Source: [ssl_cache.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L152) · [ssl_cache.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ed315a64c0c37275).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L32912)

  Export a session in order to resume it later.

  **Result:** `0` if successful. In this case, `session` can be used for
  session resumption by passing it to mbedtls_ssl_set_session(),
  and serialized for storage via mbedtls_ssl_session_save().
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L32912):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_session(input_ssl input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3422)

  Source: [ssl.h:5020](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5020) · [ssl.h:5047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5047)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16a88148c20e61af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L34725)

  Get the ciphersuite-id.

  **Result:** int represetation for ciphersuite.

  **Call shape [`mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L34725):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ciphersuite_id(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2822)

  Source: [ssl.h:2815](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2815) · [ssl.h:2822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2822)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_621c7744588a72c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L34736)

  Get the size of the session-id.

  **Result:** size_t size of session-id buffer.

  **Call shape [`mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L34736):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_id_len(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2810)

  Source: [ssl.h:2803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2803) · [ssl.h:2810](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2810)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef1f92a96f78ef03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L34467)

  Get the creation time of a session ticket.

  **Result:** 0 on success,
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA if an input is not valid.

  **Call shape [`mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L34467):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ticket_creation_time(input_session input_ticket_creation_time)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [ssl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2775)

  Source: [ssl.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2762) · [ssl.h:2775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2775)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0a43f64786f0690).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `cache`, `ctx`, `session`, `ssl` | Init prepares cache, ticket, or session structures. Session_reset clears connection ssl for reuse while retaining application-set variables and callbacks. |
| `conf`, `num_tickets`, `signal_new_session_tickets` | In the configuration, num_tickets sets the number of new TLS 1.3 tickets; signal_new_session_tickets enables notifying the application when they arrive. |

- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L34763)

  Initialize an SSL cache context

  **Call shape [`mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L34763):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_init(input_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-24)

  Source: [ssl_cache.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_cache.c#L7) · [ssl_cache.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3774247418e53f58).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33741)

  Number of NewSessionTicket messages for the server to send after handshake completion.

  **Call shape [`mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33741):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_new_session_tickets(input_conf input_num_tickets)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3093)

  Source: [ssl.h:4670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4670) · [ssl.h:4687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4687)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25e68b32fc89861d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33254)

  Enable / Disable handling of TLS 1.3 NewSessionTicket messages (client only, TLS 1.3 only).

  **Call shape [`mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33254):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets(input_conf input_signal_new_session_tickets)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3080)

  Source: [ssl.h:4636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4636) · [ssl.h:4661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4661)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97edd31bdd160c62).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L34964)

  Initialize SSL session structure

  **Call shape [`mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L34964):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_init(input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1054)

  Source: [ssl.h:5809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5809) · [ssl.h:5814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5814)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f99d2d402dc93103).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L34895)

  Reset an already initialized SSL context for re-use while retaining application-set variables, function pointers and data.

  **Result:** 0 if successful, or MBEDTLS_ERR_SSL_ALLOC_FAILED or
  MBEDTLS_ERR_SSL_HW_ACCEL_FAILED

  **Call shape [`mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L34895):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_reset(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1623)

  Source: [ssl_tls.c:1619](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L1619) · [ssl.h:2097](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2097)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_947631777c9cecc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L34980)

  Initialize a ticket context. (Just make it ready for mbedtls_ssl_ticket_setup() or mbedtls_ssl_ticket_free().)

  **Call shape [`mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L34980):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ticket.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-36)

  Source: [ssl_ticket.c:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_ticket.c#L33) · [ssl_ticket.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L87)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00b9df1e1a7d7dd1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `conf`, `use_tickets` | data selects the cache and session_id with byte length the record to remove. conf/use_tickets enables tickets in connection settings. |
| `p_cache`, `f_get_cache`, `f_set_cache`, `p_ticket`, `f_ticket_write`, `f_ticket_parse` | Callbacks read/write the cache or create/parse tickets; p_cache/p_ticket holds their user state. |
| `session`, `buf`, `len`, `buf_len`, `olen` | Session_load reads len bytes from buf into session; save writes it to buf of capacity buf_len and reports required/written length through olen. |
| `ctx`, `name`, `nlength`, `k`, `klength`, `lifetime` | Ticket_rotate changes context ctx’s key: name/nlength is the key name and k/klength its bytes. lifetime is ticket lifetime in seconds. |

- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L32841)

  Remove the cache entry by the session ID (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** `0` on success. This indicates the cache entry for
  the session with provided ID is removed or does not
  exist.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L32841):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_remove(input_data input_session_id input_session_id_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-321)

  Source: [ssl_cache.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L122) · [ssl_cache.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L136)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_162ac2f2b9b4b41d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L33492)

  Set the session cache callbacks (server-side only) If not set, no session resuming is done (except if session tickets are enabled too).

  **Call shape [`mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L33492):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_cache(input_conf input_p_cache input_f_get_cache input_f_set_cache)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1738)

  Source: [ssl.h:3260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3260) · [ssl.h:3297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3297)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_239c49c960ed4308).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33292)

  Enable / Disable TLS 1.2 session tickets (client only, TLS 1.2 only). Enabled by default.

  **Call shape [`mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33292):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets(input_conf input_use_tickets)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3072)

  Source: [ssl.h:4623](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4623) · [ssl.h:4633](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4633)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3bcb30552182a80f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L33636)

  Configure SSL session ticket callbacks (server only). (Default: none.)

  **Call shape [`mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L33636):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets_cb(input_conf input_f_ticket_write input_f_ticket_parse input_p_ticket)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3100)

  Source: [ssl.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2742) · [ssl.h:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90356865043fcfd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L34453)

  Load serialized session data into a session structure. On client, this can be used for loading saved sessions before resuming them with mbedtls_ssl_set_session(). On server, this can be used for alternative implementations of session cache or session tickets.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if input data is invalid.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH if the serialized data
  was generated in a different version or configuration of
  Mbed TLS.
  Another negative value for other kinds of errors (for
  example, unsupported features in the embedded certificate).

  **Call shape [`mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L34453):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_load(input_session input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:4536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4536)

  Source: [ssl_tls.c:4533](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4533) · [ssl.h:3353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3353)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_682fff43be86772f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L32936)

  Save session structure as serialized data in a buffer. On client, this can be used for saving session data, potentially in non-volatile storage, for resuming later. On server, this can be used for alternative implementations of session cache or session tickets.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL if `buf` is too small.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE if the
  MBEDTLS_SSL_SESSION_TICKETS configuration option is disabled
  and the session is a TLS 1.3 session.

  **Call shape [`mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L32936):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_save(input_session input_buf input_buf_len input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4459)

  Source: [ssl_tls.c:4456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_tls.c#L4456) · [ssl.h:3410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3410)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0645b3c25608b8d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L34492)

  Rotate session ticket encryption key to new specified key. Provides for external control of session ticket encryption key rotation, e.g. for synchronization between different machines. If this function is not used, or if not called before ticket lifetime expires, then a new session ticket encryption key is generated internally in order to avoid unbounded session ticket encryption key lifetimes.

  **Result:** 0 if successful,
  or a specific MBEDTLS_ERR_XXX error code

  **Call shape [`mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L34492):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_rotate(input_ctx input_name input_nlength input_k input_klength input_lifetime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ticket.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-154)

  Source: [ssl_ticket.c:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_ticket.c#L151) · [ssl_ticket.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_38a897fd3d13785c).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `session`, `ssl` | Cache_set stores session under session_id of the supplied length in cache data. Set_session supplies a saved session for ssl to resume. |
| `cache`, `max`, `timeout` | max limits cache entries; timeout supplies cache lifetime in seconds. |
| `ctx`, `f_rng`, `p_rng`, `cipher`, `lifetime` | Ticket_setup takes a random-byte generator and its state, ticket-protection cipher, and lifetime in seconds. |

- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L32859)

  Cache set callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L32859):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set(input_data input_session_id input_session_id_len input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-246)

  Source: [ssl_cache.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L104) · [ssl_cache.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_84d2646f16f8e5af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L32948)

  Set the maximum number of cache entries (Default: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))

  **Call shape [`mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L32948):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_max_entries(input_cache input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-381)

  Source: [ssl_cache.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L167) · [ssl_cache.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da91bcd33e2bf95e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L32959)

  Set the cache timeout (Default: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))

  **Call shape [`mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L32959):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_timeout(input_cache input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_cache.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-371)

  Source: [ssl_cache.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L141) · [ssl_cache.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_cache.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfa84f879f80a18e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34102)

  Load a session for session resumption.

  **Result:** `0` if successful.
  `MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE` if the session
  could not be loaded because one session has already been
  loaded. This error is non-fatal, and has no observable
  effect on the SSL context or the session that was attempted
  to be loaded.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34102):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_session(input_ssl input_session)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1750)

  Source: [ssl.h:3304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3304) · [ssl.h:3350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L3350)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b5c6e7cc0487f26a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L34514)

  Prepare context to be actually used

  **Result:** 0 if successful,
  or a specific MBEDTLS_ERR_XXX error code

  **Call shape [`mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L34514):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_setup(input_ctx input_f_rng input_p_rng input_cipher input_lifetime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_ticket.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-214)

  Source: [ssl_ticket.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L96) · [ssl_ticket.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl_ticket.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef3a85f25783b92b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-io"></a>
## Secure data transfer

Read and write process application bytes through an established TLS session.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `conf`, `etm`, `timeout` | ssl is the connection and conf its settings. etm selects Encrypt-then-MAC; timeout supplies the read timeout in milliseconds. |
| `buf`, `len`, `buflen` | Read fills buf of capacity len; write reads len bytes; a successful result reports the actual byte count. Check_record checks the first DTLS record in a buflen-byte buffer and modifies that buffer. |
| `level`, `message` | Level and code of the TLS alert to send to the peer; close_notify sends the connection-close notification. |

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L34612)

  Check if there is data already read from the underlying transport but not yet processed.

  **Result:** 0 if nothing's pending, 1 otherwise.

  **Call shape [`mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L34612):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_pending(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5593)

  Source: [ssl.h:4812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4812) · [ssl.h:4850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4850)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8fa7b1f1b08677fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L33830)

  Check whether a buffer contains a valid and authentic record that has not been seen before. (DTLS only).

  **Result:** `0` if the record is valid and authentic and has not been
  seen before.
  MBEDTLS_ERR_SSL_INVALID_MAC if the check completed
  successfully but the record was found to be not authentic.
  MBEDTLS_ERR_SSL_INVALID_RECORD if the check completed
  successfully but the record was found to be invalid for
  a reason different from authenticity checking.
  MBEDTLS_ERR_SSL_UNEXPECTED_RECORD if the check completed
  successfully but the record was found to be unexpected
  in the state of the SSL context, including replayed records.
  Another negative error code on different kinds of failure.
  In this case, the SSL context becomes unusable and needs
  to be freed or reset before reuse.

  **Call shape [`mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L33830):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_record(input_ssl input_buf input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-320)

  Source: [ssl.h:2596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2596) · [ssl.h:2640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_23c458326d72f4b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L34826)

  Notify the peer that the connection is being closed

  **Result:** 0 if successful, or a specific SSL error code.

  **Call shape [`mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L34826):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_close_notify(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6394)

  Source: [ssl.h:5408](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5408) · [ssl.h:5421](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5421)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52e3d2c9f9f76d64).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L32993)

  Enable or disable Encrypt-then-MAC (Default: MBEDTLS_SSL_ETM_ENABLED)

  **Call shape [`mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L32993):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_encrypt_then_mac(input_conf input_etm)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3019)

  Source: [ssl.h:4524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4524) · [ssl.h:4535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4535)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5a501fe645e0815c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L33764)

  Set the timeout period for mbedtls_ssl_read() (Default: no timeout.)

  **Call shape [`mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L33764):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_read_timeout(input_conf input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1719)

  Source: [ssl.h:2578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2578) · [ssl.h:2594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L2594)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4a957069c7ee4e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34626)

  Return the current maximum incoming record payload in bytes.

  **Result:** Current maximum payload for an incoming record,
  or a negative error code.

  **Call shape [`mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34626):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_in_record_payload(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3387)

  Source: [ssl.h:4965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4965) · [ssl.h:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4983)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e33f031aa69524f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34633)

  Return the current maximum outgoing record payload in bytes.

  **Result:** Current maximum payload for an outgoing record,
  or a negative error code.

  **Call shape [`mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L34633):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_out_record_payload(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_tls.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3315)

  Source: [ssl.h:4938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4938) · [ssl.h:4963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4963)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2fbdc3f591a2ed36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L34640)

  Return the (maximum) number of bytes added by the record layer: header + encryption/MAC overhead (inc. padding)

  **Result:** Current maximum record expansion in bytes

  **Call shape [`mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L34640):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_record_expansion(input_ssl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:5646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5646)

  Source: [ssl.h:4928](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4928) · [ssl.h:4936](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L4936)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9b59591795aeb7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34262)

  Read at most 'len' application data bytes

  **Result:** The (positive) number of bytes read if successful.
  `0` if the read end of the underlying transport was closed
  without sending a CloseNotify beforehand, which might happen
  because of various reasons (internal error of an underlying
  stack, non-conformant peer not sending a CloseNotify and
  such) - in this case you must stop using the context
  (see below).
  #MBEDTLS_ERR_SSL_PEER_CLOSE_NOTIFY if the underlying
  transport is still functional, but the peer has
  acknowledged to not send anything anymore.
  #MBEDTLS_ERR_SSL_WANT_READ or #MBEDTLS_ERR_SSL_WANT_WRITE
  if the handshake is incomplete and waiting for data to
  be available for reading from or writing to the underlying
  transport - in this case you must call this function again
  when the underlying transport is ready for the operation.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS if an asynchronous
  operation is in progress (see
  mbedtls_ssl_conf_async_private_cb()) - in this case you
  must call this function again when the operation is ready.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS if a cryptographic
  operation is in progress (see mbedtls_ecp_set_max_ops()) -
  in this case you must call this function again to complete
  the handshake when you're done attending other tasks.
  #MBEDTLS_ERR_SSL_CLIENT_RECONNECT if we're at the server
  side of a DTLS connection and the client is initiating a
  new connection using the same source port. See below.
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET if a TLS 1.3
  NewSessionTicket message has been received.
  This error code is only returned on the client side. It is
  only returned if handling of TLS 1.3 NewSessionTicket
  messages has been enabled through
  mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets().
  This error code indicates that a TLS 1.3 NewSessionTicket
  message has been received and parsed successfully by the
  client. The ticket data can be retrieved from the SSL
  context by calling mbedtls_ssl_get_session(). It remains
  available until the next call to mbedtls_ssl_read().
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA if early data, as
  defined in RFC 8446 (TLS 1.3 specification), has been
  received as part of the handshake. This is server specific
  and may occur only if the early data feature has been
  enabled on server (see mbedtls_ssl_conf_early_data()
  documentation). You must call mbedtls_ssl_read_early_data()
  to read the early data before resuming the handshake.
  Another SSL error code - in this case you must stop using
  the context (see below).

  **Call shape [`mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34262):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read(input_ssl input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5989)

  Source: [ssl_msg.c:5986](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_msg.c#L5986) · [ssl.h:5215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5215)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b9e14ce70bc29964).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34275)

  Read at most 'len' bytes of early data

  **Result:** The (positive) number of bytes read if successful.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if input data is invalid.
  #MBEDTLS_ERR_SSL_CANNOT_READ_EARLY_DATA if it is not
  possible to read early data for the SSL context `ssl.` Note
  that this function is intended to be called for an SSL
  context `ssl` only after a call to mbedtls_ssl_handshake(),
  mbedtls_ssl_handshake_step(), mbedtls_ssl_read() or
  mbedtls_ssl_write() for `ssl` that has returned
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA.

  **Call shape [`mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34275):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read_early_data(input_ssl input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:6163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6163)

  Source: [ssl.h:5426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5426) · [ssl.h:5473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_89b2578404f024d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L34361)

  Send an alert message

  **Result:** 0 if successful, or a specific SSL error code.

  **Call shape [`mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L34361):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_send_alert_message(input_ssl input_level input_message)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:5344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5344)

  Source: [ssl.h:5389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5389) · [ssl.h:5405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_23c0f54abfb64c04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L33872)

  Try to write exactly 'len' application data bytes

  **Result:** The (non-negative) number of bytes actually written if
  successful (may be less than `len`).
  #MBEDTLS_ERR_SSL_WANT_READ or #MBEDTLS_ERR_SSL_WANT_WRITE
  if the handshake is incomplete and waiting for data to
  be available for reading from or writing to the underlying
  transport - in this case you must call this function again
  when the underlying transport is ready for the operation.
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS if an asynchronous
  operation is in progress (see
  mbedtls_ssl_conf_async_private_cb()) - in this case you
  must call this function again when the operation is ready.
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS if a cryptographic
  operation is in progress (see mbedtls_ecp_set_max_ops()) -
  in this case you must call this function again to complete
  the handshake when you're done attending other tasks.
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET if a TLS 1.3
  NewSessionTicket message has been received. See the
  documentation of mbedtls_ssl_read() for more information
  about this error code.
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA if early data, as
  defined in RFC 8446 (TLS 1.3 specification), has been
  received as part of the handshake. This is server specific
  and may occur only if the early data feature has been
  enabled on server (see mbedtls_ssl_conf_early_data()
  documentation). You must call mbedtls_ssl_read_early_data()
  to read the early data before resuming the handshake.
  Another SSL error code - in this case you must stop using
  the context (see below).

  **Call shape [`mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L33872):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write(input_ssl input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6255)

  Source: [ssl_msg.c:6252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/ssl_msg.c#L6252) · [ssl.h:5314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5314)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da5046946eac0683).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L33884)

  Try to write exactly 'len' application data bytes while performing the handshake (early data).

  **Result:** The (non-negative) number of bytes actually written if
  successful (may be less than `len`).

  One additional specific error code compared to
  mbedtls_ssl_write():
  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA.

  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA is returned when it
  is not possible to write early data for the SSL context

  **Call shape [`mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L33884):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write_early_data(input_ssl input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ssl_msg.c:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6287)

  Source: [ssl.h:5478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5478) · [ssl.h:5562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/ssl.h#L5562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6405ca305e26891b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md)
