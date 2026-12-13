# TLS connections

TLS connections — the Mbed TLS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\tls`.

TLS protects an underlying transport connection. Prepare settings and trusted certificates, create a session, perform the handshake and then exchange data. Session reuse allows negotiated parameters to be resumed.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L32866) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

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

- [`net\tls\mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32907)

  **Call shape [`mbedtls_ssl_ciphersuite_from_id`](../../docs/core_catalog/bindings/net.lm2#L32907):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_id(input_ciphersuite_id)
  ```

  **C implementation:** [ssl_ciphersuites.c:1862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1862)

  Source: [ssl_ciphersuites.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-464) · [LMX adapter: net.lm2:32902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-32902)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3338ccb25d7041a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32885)

  **Call shape [`mbedtls_ssl_ciphersuite_from_string`](../../docs/core_catalog/bindings/net.lm2#L32885):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_from_string(input_ciphersuite_name)
  ```

  **C implementation:** [ssl_ciphersuites.c:1842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1842)

  Source: [ssl_ciphersuites.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-463) · [LMX adapter: net.lm2:32880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-32880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_935e8501d1dce361).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33667)

  Set the supported Application Layer Protocols.

  **Result:** 0 on success, or MBEDTLS_ERR_SSL_BAD_INPUT_DATA.

  **Call shape [`mbedtls_ssl_conf_alpn_protocols`](../../docs/core_catalog/bindings/net.lm2#L33667):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_alpn_protocols(input_conf input_protos)
  ```

  **C implementation:** [ssl_tls.c:2895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2895)

  Source: [ssl.h:4302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4302) · [LMX adapter: net.lm2:33656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33656) · [ssl.h:4314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4314) · [LMX adapter: net.lm2:33656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33656)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_83efa9ea40a5edff).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L34248)

  Configure asynchronous private key operation callbacks.

  **Call shape [`mbedtls_ssl_conf_async_private_cb`](../../docs/core_catalog/bindings/net.lm2#L34248):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_async_private_cb(input_conf input_f_async_sign input_f_async_decrypt input_f_async_resume input_f_async_cancel input_config_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  f_async_sign and `f_async_decrypt` are both
  NULL.

  </details>

  **C implementation:** [ssl_tls.c:3121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3121)

  Source: [ssl.h:2976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2976) · [LMX adapter: net.lm2:34225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34225) · [ssl.h:3006](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3006) · [LMX adapter: net.lm2:34225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9edee5b021cad9a7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L34107)

  Set the trusted certificate callback.

  **Call shape [`mbedtls_ssl_conf_ca_cb`](../../docs/core_catalog/bindings/net.lm2#L34107):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_cb(input_conf input_f_ca_cb input_p_ca_cb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This API allows to register the set of trusted certificates
  through a callback, instead of a linked list as configured
  by mbedtls_ssl_conf_ca_chain().

  This is useful for example in contexts where a large number
  of CAs are used, and the inefficiency of maintaining them
  in a linked list cannot be tolerated. It is also useful when
  the set of trusted CAs needs to be modified frequently.

  See the documentation of `mbedtls_x509_crt_ca_cb_t` for
  more information.

  note: This API is incompatible with mbedtls_ssl_conf_ca_chain():
  Any call to this function overwrites the values set through
  earlier calls to mbedtls_ssl_conf_ca_chain() or
  mbedtls_ssl_conf_ca_cb().

  note: This API is incompatible with CA indication in
  CertificateRequest messages: A server-side SSL context which
  is bound to an SSL configuration that uses a CA callback
  configured via mbedtls_ssl_conf_ca_cb(), and which requires
  client authentication, will send an empty CA list in the
  corresponding CertificateRequest message.

  note: This API is incompatible with mbedtls_ssl_set_hs_ca_chain():
  If an SSL context is bound to an SSL configuration which uses
  CA callbacks configured via mbedtls_ssl_conf_ca_cb(), then
  calls to mbedtls_ssl_set_hs_ca_chain() have no effect.

  note: The use of this API disables the use of restartable ECC
  during X.509 CRT signature verification (but doesn't affect
  other uses).

  warning: This API is incompatible with the use of CRLs. Any call to
  mbedtls_ssl_conf_ca_cb() unsets CRLs configured through
  earlier calls to mbedtls_ssl_conf_ca_chain().

  warning: In multi-threaded environments, the callback `f_ca_cb`
  must be thread-safe, and it is the user's responsibility
  to guarantee this (for example through a mutex
  contained in the callback context pointed to by `p_ca_cb`).

  </details>

  **C implementation:** [ssl_tls.c:1910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1910)

  Source: [ssl.h:3641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3641) · [LMX adapter: net.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34098) · [ssl.h:3692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3692) · [LMX adapter: net.lm2:34098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_636168f3d6784d04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34310)

  Set the data required to verify peer certificate

  **Call shape [`mbedtls_ssl_conf_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34310):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ca_chain(input_conf input_ca_chain input_ca_crl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: See `mbedtls_x509_crt_verify`() for notes regarding the
  parameters ca_chain (maps to trust_ca for that function)
  and ca_crl.

  </details>

  **C implementation:** [ssl_tls.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1894)

  Source: [ssl.h:3605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3605) · [LMX adapter: net.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34301) · [ssl.h:3616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3616) · [LMX adapter: net.lm2:34301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_99e0bffd0e9bad2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L34331)

  Specify the length of Connection IDs for incoming encrypted DTLS records, as well as the behaviour on unexpected CIDs.

  **Result:** `0` on success.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if `len`
  is too large.

  **Call shape [`mbedtls_ssl_conf_cid`](../../docs/core_catalog/bindings/net.lm2#L34331):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cid(input_conf input_len input_ignore_other_cids)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default, the CID length is set to `0`,
  and unexpected CIDs are silently ignored.

  Top-level Connection ID API

  note: The CID specification allows implementations to either
  use a common length for all incoming connection IDs or
  allow variable-length incoming IDs. Mbed TLS currently
  requires a common length for all connections sharing the
  same SSL configuration; this allows simpler parsing of
  record headers.

  </details>

  **C implementation:** [ssl_tls.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-82)

  Source: [ssl_tls.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-80) · [ssl.h:3555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3555) · [LMX adapter: net.lm2:34315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_beea4094105e208d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33700)

  Set the list of allowed ciphersuites and the preference order. First in the list has the highest preference.

  **Call shape [`mbedtls_ssl_conf_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L33700):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_ciphersuites(input_conf input_ciphersuites)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For TLS 1.2, the notion of ciphersuite determines both
  the key exchange mechanism and the suite of symmetric
  algorithms to be used during and after the handshake.

  For TLS 1.3 (in development), the notion of ciphersuite
  only determines the suite of symmetric algorithms to be
  used during and after the handshake, while key exchange
  mechanisms are configured separately.

  In Mbed TLS, ciphersuites for both TLS 1.2 and TLS 1.3
  are configured via this function. For users of TLS 1.3,
  there will be separate API for the configuration of key
  exchange mechanisms.

  The list of ciphersuites passed to this function may
  contain a mixture of TLS 1.2 and TLS 1.3 ciphersuite
  identifiers. This is useful if negotiation of TLS 1.3
  should be attempted, but a fallback to TLS 1.2 would
  be tolerated.

  note: By default, the server chooses its preferred
  ciphersuite among those that the client supports. If
  mbedtls_ssl_conf_preference_order() is called to prefer
  the client's preferences, the server instead chooses
  the client's preferred ciphersuite among those that
  the server supports.

  warning: The ciphersuites array `ciphersuites` is not copied.
  It must remain valid for the lifetime of the SSL
  configuration `conf.`

  </details>

  **C implementation:** [ssl_tls.c:1800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1800)

  Source: [ssl.h:3461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3461) · [LMX adapter: net.lm2:33692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33692) · [ssl.h:3502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3502) · [LMX adapter: net.lm2:33692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33692)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_575a324f28f19b2b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L34149)

  Set the allowed curves in order of preference.

  **Call shape [`mbedtls_ssl_conf_curves`](../../docs/core_catalog/bindings/net.lm2#L34149):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_curves(input_conf input_curves)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On server: this only affects selection of the ECDHE curve;
  the curves used for ECDH and ECDSA are determined by the
  list of available certificates instead.

  On client: this affects the list of curves offered for any
  use. The server can override our preference order.

  Both sides: limits the set of curves accepted for use in
  ECDHE and in the peer's end-entity certificate.

  Set the allowed elliptic curves

  mbedtls_ssl_setup() takes the provided list
  and translates it to a list of IANA TLS group identifiers,
  stored in ssl->handshake->group_list.

  deprecated: Superseded by mbedtls_ssl_conf_groups().

  note: This has no influence on which curves are allowed inside the
  certificate chains, see `mbedtls_ssl_conf_cert_profile`()
  for that. For the end-entity certificate however, the key
  will be accepted only if it is allowed both by this list
  and by the cert profile.

  note: This list should be ordered by decreasing preference
  (preferred curve first).

  note: The default list is the same set of curves that
  #mbedtls_x509_crt_profile_default allows, plus
  ECDHE-only curves selected according to the same criteria.
  The order favors curves with the lowest resource usage.

  note: New minor versions of Mbed TLS may extend this list,
  for example if new curves are added to the library.
  New minor versions of Mbed TLS will not remove items
  from this list unless serious security concerns require it.
  New minor versions of Mbed TLS may change the order in
  keeping with the general principle of favoring the lowest
  resource usage.

  </details>

  **C implementation:** [ssl_tls.c:2765](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2765)

  Source: [ssl_tls.c:2757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2757) · [ssl.h:3954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3954) · [LMX adapter: net.lm2:34141](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34141)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_28875745a6781058).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33993)

  Set the debug callback

  **Call shape [`mbedtls_ssl_conf_dbg`](../../docs/core_catalog/bindings/net.lm2#L33993):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dbg(input_conf input_f_dbg input_p_dbg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The callback has the following argument:
  void *           opaque context for the callback
  int              debug level
  const char *     file name
  int              line number
  const char *     message

  </details>

  **C implementation:** [ssl_tls.c:1692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1692)

  Source: [ssl.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2270) · [LMX adapter: net.lm2:33984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33984) · [ssl.h:2284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2284) · [LMX adapter: net.lm2:33984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33984)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f251fdbbd8f9ebf1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33745)

  Set the Diffie-Hellman public P and G values from big-endian binary presentations. (Default values: MBEDTLS_DHM_RFC3526_MODP_2048_[PG]_BIN)

  **Result:** 0 if successful

  **Call shape [`mbedtls_ssl_conf_dh_param_bin`](../../docs/core_catalog/bindings/net.lm2#L33745):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_bin(input_conf input_dhm_P input_P_len input_dhm_G input_G_len)
  ```

  **C implementation:** [ssl_tls.c:2682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2682)

  Source: [ssl.h:3910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3910) · [LMX adapter: net.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33729) · [ssl.h:3923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3923) · [LMX adapter: net.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33729)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_456cdf4bbaeb4793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L34206)

  Set the Diffie-Hellman public P and G values, read from existing context (server-side only)

  **Result:** 0 if successful

  **Call shape [`mbedtls_ssl_conf_dh_param_ctx`](../../docs/core_catalog/bindings/net.lm2#L34206):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dh_param_ctx(input_conf input_dhm_ctx)
  ```

  **C implementation:** [ssl_tls.c:2701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2701)

  Source: [ssl.h:3927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3927) · [LMX adapter: net.lm2:34197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34197) · [ssl.h:3936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3936) · [LMX adapter: net.lm2:34197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34197)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d8d62ef6d03e5580).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34361)

  Set the minimum length for Diffie-Hellman parameters. (Client-side only.) (Default: 1024 bits.)

  **Call shape [`mbedtls_ssl_conf_dhm_min_bitlen`](../../docs/core_catalog/bindings/net.lm2#L34361):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dhm_min_bitlen(input_conf input_bitlen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set the minimum length for Diffie-Hellman parameters

  </details>

  **C implementation:** [ssl_tls.c:2725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2725)

  Source: [ssl_tls.c:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2722) · [ssl.h:3940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3940) · [LMX adapter: net.lm2:34354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fc09e4af65bfeac0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34180)

  Set DN hints sent to client in CertificateRequest message

  **Call shape [`mbedtls_ssl_conf_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34180):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dn_hints(input_conf input_crt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If not set, subject distinguished names (DNs) are taken
  from `mbedtls_ssl_conf_ca_chain`()
  or `mbedtls_ssl_set_hs_ca_chain`())

  </details>

  **Implementation in header:** [ssl.h:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3633) · [LMX adapter: net.lm2:34172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34172)

  Source: [ssl.h:3621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3621) · [LMX adapter: net.lm2:34172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34172) · [ssl.h:3633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3633) · [LMX adapter: net.lm2:34172](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34172)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_95ffe9d92893b6e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33651)

  Enable or disable anti-replay protection for DTLS. (DTLS only, no effect on TLS.) Default: enabled.

  **Call shape [`mbedtls_ssl_conf_dtls_anti_replay`](../../docs/core_catalog/bindings/net.lm2#L33651):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_anti_replay(input_conf input_mode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Disabling this is a security risk unless the application
  protocol handles duplicated packets in a safe way. You
  should not disable this without careful consideration.
  However, if your application already detects duplicated
  packets and needs information about them to adjust its
  transmission strategy, then you'll want to disable this.

  </details>

  **C implementation:** [ssl_tls.c:1642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1642)

  Source: [ssl.h:3149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3149) · [LMX adapter: net.lm2:33644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33644) · [ssl.h:3164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3164) · [LMX adapter: net.lm2:33644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33644)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0e91d0d2ca784c53).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L34373)

  Set a limit on the number of records with a bad MAC before terminating the connection. (DTLS only, no effect on TLS.) Default: 0 (disabled).

  **Call shape [`mbedtls_ssl_conf_dtls_badmac_limit`](../../docs/core_catalog/bindings/net.lm2#L34373):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_badmac_limit(input_conf input_limit)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If the limit is N, then the connection is terminated when
  the Nth non-authentic record is seen.

  note: Records with an invalid header are not counted, only the
  ones going through the authentication-decryption phase.

  note: This is a security trade-off related to the fact that it's
  often relatively easy for an active attacker to inject UDP
  datagrams. On one hand, setting a low limit here makes it
  easier for such an attacker to forcibly terminated a
  connection. On the other hand, a high limit or no limit
  might make us waste resources checking authentication on
  many bogus packets.

  </details>

  **C implementation:** [ssl_tls.c:1648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1648)

  Source: [ssl.h:3167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3167) · [LMX adapter: net.lm2:34365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34365) · [ssl.h:3190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3190) · [LMX adapter: net.lm2:34365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34365)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d244d84ae50caae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L34264)

  Register callbacks for DTLS cookies (Server only. DTLS only.)

  **Call shape [`mbedtls_ssl_conf_dtls_cookies`](../../docs/core_catalog/bindings/net.lm2#L34264):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_cookies(input_conf input_f_cookie_write input_f_cookie_check input_p_cookie)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Default: dummy callbacks that fail, in order to force you to
  register working callbacks (and initialize their context).

  To disable HelloVerifyRequest, register NULL callbacks.

  warning: Disabling hello verification allows your server to be used
  for amplification in DoS attacks against other hosts.
  Only disable if you known this can't happen in your
  particular environment.

  note: See comments on `mbedtls_ssl_handshake`() about handling
  the MBEDTLS_ERR_SSL_HELLO_VERIFY_REQUIRED that is expected
  on the first handshake attempt when this is enabled.

  note: This is also necessary to handle client reconnection from
  the same port as described in RFC 6347 section 4.2.8 (only
  the variant with cookies is supported currently). See
  comments on `mbedtls_ssl_read`() for details.

  </details>

  **C implementation:** [ssl_tls12_server.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=en#line-68)

  Source: [ssl.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3090) · [LMX adapter: net.lm2:34253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34253) · [ssl.h:3118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3118) · [LMX adapter: net.lm2:34253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34253)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_035ba72b033d8629).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L34167)

  Set the supported DTLS-SRTP protection profiles.

  **Result:** 0 on success
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA when the list of
  protection profiles is incorrect.

  **Call shape [`mbedtls_ssl_conf_dtls_srtp_protection_profiles`](../../docs/core_catalog/bindings/net.lm2#L34167):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_dtls_srtp_protection_profiles(input_conf input_profiles)
  ```

  **C implementation:** [ssl_tls.c:2952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2952)

  Source: [ssl.h:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4362) · [LMX adapter: net.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34154) · [ssl.h:4381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4381) · [LMX adapter: net.lm2:34154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34154)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_236598e8b073a198).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33840)

  Set the early data mode Default: disabled on server and client

  **Call shape [`mbedtls_ssl_conf_early_data`](../../docs/core_catalog/bindings/net.lm2#L33840):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_early_data(input_conf input_early_data_enabled)
  ```

  **C implementation:** [ssl_tls.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1814)

  Source: [ssl.h:2174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2174) · [LMX adapter: net.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33824) · [ssl.h:2200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2200) · [LMX adapter: net.lm2:33824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33824)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d4b3d70f72276dfa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33851)

  Set the current endpoint type

  **Call shape [`mbedtls_ssl_conf_endpoint`](../../docs/core_catalog/bindings/net.lm2#L33851):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_endpoint(input_conf input_endpoint)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SSL set accessors

  </details>

  **C implementation:** [ssl_tls.c:1631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1631)

  Source: [ssl_tls.c:1628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1628) · [ssl.h:2108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2108) · [LMX adapter: net.lm2:33844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33844)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b70d269742e02fdc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L33629)

  Enable or disable Extended Master Secret negotiation. (Default: MBEDTLS_SSL_EXTENDED_MS_ENABLED)

  **Call shape [`mbedtls_ssl_conf_extended_master_secret`](../../docs/core_catalog/bindings/net.lm2#L33629):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_extended_master_secret(input_conf input_ems)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This should always be enabled, it is a security fix to the
  protocol, and should not cause any interoperability issue
  (used only if the peer supports it too).

  </details>

  **C implementation:** [ssl_tls.c:3026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3026)

  Source: [ssl.h:4539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4539) · [LMX adapter: net.lm2:33622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33622) · [ssl.h:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4550) · [LMX adapter: net.lm2:33622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33622)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5686907876a2099b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33778)

  Set the allowed groups in order of preference.

  **Call shape [`mbedtls_ssl_conf_groups`](../../docs/core_catalog/bindings/net.lm2#L33778):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_groups(input_conf input_groups)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  On server: This only affects the choice of key agreement mechanism

  On client: this affects the list of groups offered for any
  use. The server can override our preference order.

  Both sides: limits the set of groups accepted for use in
  key sharing.

  Set the allowed groups

  note: This function replaces the deprecated mbedtls_ssl_conf_curves(),
  which only allows ECP curves to be configured.

  note: The most recent invocation of either mbedtls_ssl_conf_curves()
  or mbedtls_ssl_conf_groups() nullifies all previous invocations
  of both.

  note: This list should be ordered by decreasing preference
  (preferred group first).

  note: When this function is not called, a default list is used,
  consisting of all supported curves at 255 bits and above,
  and all supported finite fields at 2048 bits and above.
  The order favors groups with the lowest resource usage.

  note: New minor versions of Mbed TLS will not remove items
  from the default list unless serious security concerns require it.
  New minor versions of Mbed TLS may change the order in
  keeping with the general principle of favoring the lowest
  resource usage.

  </details>

  **C implementation:** [ssl_tls.c:2777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2777)

  Source: [ssl_tls.c:2774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2774) · [ssl.h:4000](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4000) · [LMX adapter: net.lm2:33770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33770)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_76a7427e60b16453).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L34349)

  Set the maximum fragment length to emit and/or negotiate. (Typical: the smaller of #MBEDTLS_SSL_IN_CONTENT_LEN and #MBEDTLS_SSL_OUT_CONTENT_LEN, usually `2^14` bytes) (Server: set maximum fragment length to emit, usually negotiated by the client during handshake) (Client: set maximum fragment length to emit *and* negotiate with the server during handshake) (Default: #MBEDTLS_SSL_MAX_FRAG_LEN_NONE)

  **Result:** 0 if successful or MBEDTLS_ERR_SSL_BAD_INPUT_DATA

  **Call shape [`mbedtls_ssl_conf_max_frag_len`](../../docs/core_catalog/bindings/net.lm2#L34349):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_frag_len(input_conf input_mfl_code)
  ```

  <a id="worked-capi_045f75a2976a6e08"></a>
  **LMX example · `mbedtls_ssl_conf_max_frag_len`**

  Check whether `mbedtls_ssl_conf_max_frag_len` succeeded.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_conf_max_frag_len(conf mfl_code)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_get_record_expansion().

  note: On the client side, the maximum fragment length extension
  *will not* be used, unless the maximum fragment length has
  been set via this function to a value different than
  #MBEDTLS_SSL_MAX_FRAG_LEN_NONE.

  note: With TLS, this currently only affects ApplicationData (sent
  with `mbedtls_ssl_read`()), not handshake messages.
  With DTLS, this affects both ApplicationData and handshake.

  note: Defragmentation of TLS handshake messages is supported
  with some limitations. See the documentation of
  mbedtls_ssl_handshake() for details.

  note: This sets the maximum length for a record's payload,
  excluding record overhead that will be added to it, see
  note: For DTLS, it is also possible to set a limit for the total
  size of datagrams passed to the transport layer, including
  record overhead, see `mbedtls_ssl_set_mtu`().

  </details>

  **C implementation:** [ssl_tls.c:3033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3033)

  Source: [ssl.h:4568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4568) · [LMX adapter: net.lm2:34336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34336) · [ssl.h:4606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4606) · [LMX adapter: net.lm2:34336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_045f75a2976a6e08).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33876)

  Pick the ciphersuites order according to the second parameter in the SSL Server module (MBEDTLS_SSL_SRV_C). (Default, if never called: MBEDTLS_SSL_SRV_CIPHERSUITE_ORDER_SERVER)

  **Call shape [`mbedtls_ssl_conf_preference_order`](../../docs/core_catalog/bindings/net.lm2#L33876):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_preference_order(input_conf input_order)
  ```

  **C implementation:** [ssl_tls12_server.c:4306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=en#line-4306)

  Source: [ssl.h:4610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4610) · [LMX adapter: net.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33867) · [ssl.h:4619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4619) · [LMX adapter: net.lm2:33867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33867)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4dcd35d4717429d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L34220)

  Set the random number generator callback

  **Call shape [`mbedtls_ssl_conf_rng`](../../docs/core_catalog/bindings/net.lm2#L34220):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_rng(input_conf input_f_rng input_p_rng)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The callback with its parameter must remain valid as
  long as there is an SSL context that uses the
  SSL configuration.

  </details>

  **C implementation:** [ssl_tls.c:1684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1684)

  Source: [ssl.h:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2255) · [LMX adapter: net.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34211) · [ssl.h:2266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2266) · [LMX adapter: net.lm2:34211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34211)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c4441e224880d7ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33792)

  Configure allowed signature algorithms for use in TLS key exchange.

  **Call shape [`mbedtls_ssl_conf_sig_algs`](../../docs/core_catalog/bindings/net.lm2#L33792):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_algs(input_conf input_sig_algs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Configure allowed signature algorithms for handshake

  note: This only covers signature algorithms used in the key
  exchange. To also enforce restrictions in certificate verification
  refer to `mbedtls_ssl_conf_cert_profile`().

  </details>

  **C implementation:** [ssl_tls.c:2745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2745)

  Source: [ssl_tls.c:2744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2744) · [ssl.h:4077](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4077) · [LMX adapter: net.lm2:33782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33782)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_56116e47fd87ab04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33712)

  Set the allowed hashes for signatures during the handshake.

  **Call shape [`mbedtls_ssl_conf_sig_hashes`](../../docs/core_catalog/bindings/net.lm2#L33712):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sig_hashes(input_conf input_hashes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Set allowed/preferred hashes for handshake signatures

  note: This only affects which hashes are offered and can be used
  for signatures during the handshake. Hashes for message
  authentication and the TLS PRF are controlled by the
  ciphersuite, see `mbedtls_ssl_conf_ciphersuites`(). Hashes
  used for certificate signature are controlled by the
  verification profile, see `mbedtls_ssl_conf_cert_profile`().

  deprecated: Superseded by mbedtls_ssl_conf_sig_algs().

  note: This list should be ordered by decreasing preference
  (preferred hash first).

  note: By default, all supported hashes whose length is at least
  256 bits are allowed. This is the same set as the default
  for certificate verification
  (#mbedtls_x509_crt_profile_default).
  The preference order is currently unspecified and may
  change in future versions.

  note: New minor versions of Mbed TLS may extend this list,
  for example if new curves are added to the library.
  New minor versions of Mbed TLS will not remove items
  from this list unless serious security concerns require it.

  </details>

  **C implementation:** [ssl_tls.c:2737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2737)

  Source: [ssl_tls.c:2734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2734) · [ssl.h:4042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4042) · [LMX adapter: net.lm2:33704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33704)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dc2280a87ea9452a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33927)

  Set the transport type (TLS or DTLS). Default: TLS

  **Call shape [`mbedtls_ssl_conf_transport`](../../docs/core_catalog/bindings/net.lm2#L33927):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_transport(input_conf input_transport)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_set_bio(). You also need to provide timer
  callbacks with `mbedtls_ssl_set_timer_cb`().

  note: For DTLS, you must either provide a recv callback that
  doesn't block, or one that handles timeouts, see

  </details>

  **C implementation:** [ssl_tls.c:1636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1636)

  Source: [ssl.h:2129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2129) · [LMX adapter: net.lm2:33919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33919) · [ssl.h:2143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2143) · [LMX adapter: net.lm2:33919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33919)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a9686cb055999dbb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L34493)

  Load serialized connection data to an SSL context.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH if the serialized data
  comes from a different Mbed TLS version or build.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if input data is invalid.

  **Call shape [`mbedtls_ssl_context_load`](../../docs/core_catalog/bindings/net.lm2#L34493):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_load(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Deserialize context: public wrapper for error cleaning

  see: mbedtls_ssl_context_save()

  warning: The same serialized data must never be loaded into more
  that one context. In order to ensure that, after
  successfully loading serialized data to an SSL context, you
  should immediately destroy or invalidate all copies of the
  serialized data that was loaded. Loading the same data in
  more than one context would cause severe security failures
  including but not limited to loss of confidentiality.

  warning: The serialized data contains highly sensitive material,
  including the master secret from which the session's traffic
  keys are derived.

  The serialized data is not cryptographically protected.
  It is the responsibility of the user of the
  mbedtls_ssl_context_save() and
  mbedtls_ssl_context_load() APIs to ensure both its
  confidentiality and integrity while stored or transported.

  A breach of confidentiality could result in full compromise
  of the associated TLS session, including loss of
  confidentiality and integrity of past and future
  application data protected under that session.

  A breach of integrity may allow modification of the
  serialized data prior to restoration. As it represents
  trusted internal context, tampering could potentially result
  in arbitrary code execution or other severe compromise of
  the hosting process.

  note: Before calling this function, the SSL context must be
  prepared in one of the two following ways. The first way is
  to take a context freshly initialised with
  mbedtls_ssl_init() and call mbedtls_ssl_setup() on it with
  the same ::mbedtls_ssl_config structure that was used in
  the original connection. The second way is to
  call mbedtls_ssl_session_reset() on a context that was
  previously prepared as above but used in the meantime.
  Either way, you must not use the context to perform a
  handshake between calling mbedtls_ssl_setup() or
  mbedtls_ssl_session_reset() and calling this function. You
  may however call other setter functions in that time frame
  as indicated in the note below.

  note: Before or after calling this function successfully, you
  also need to configure some connection-specific callbacks
  and settings before you can use the connection again
  (unless they were already set before calling
  mbedtls_ssl_session_reset() and the values are suitable for
  the present connection). Specifically, you want to call
  at least mbedtls_ssl_set_bio(),
  mbedtls_ssl_set_timer_cb(), and
  mbedtls_ssl_set_user_data_n() or
  mbedtls_ssl_set_user_data_p() if they were set originally.

  All other SSL setter functions
  are not necessary to call, either because they're only used
  in handshakes, or because the setting is already saved. You
  might choose to call them anyway, for example in order to
  share code between the cases of establishing a new
  connection and the case of loading an already-established
  connection.

  note: If you have new information about the path MTU, you want to
  call mbedtls_ssl_set_mtu() after calling this function, as
  otherwise this function would overwrite your
  newly-configured value with the value that was active when
  the context was saved.

  note: When this function returns an error code, it calls
  mbedtls_ssl_free() on `ssl.` In this case, you need to
  prepare the context with the usual sequence starting with a
  call to mbedtls_ssl_init() if you want to use it again.

  </details>

  **C implementation:** [ssl_tls.c:5599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5599)

  Source: [ssl_tls.c:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5596) · [ssl.h:5678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5678) · [LMX adapter: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b740677474e23180).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34943)

  Save an active connection as serialized data in a buffer. This allows the freeing or re-using of the SSL context while still picking up the connection later in a way that it entirely transparent to the peer.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL if `buf` is too small.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED if memory allocation failed
  while resetting the context.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if a handshake is in
  progress, or there is pending data for reading or sending,
  or the connection does not use DTLS 1.2 with an AEAD
  ciphersuite, or renegotiation is enabled.

  **Call shape [`mbedtls_ssl_context_save`](../../docs/core_catalog/bindings/net.lm2#L34943):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_save(input_ssl input_buf input_buf_len input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  0. If the return value is different, then the value of
  olen is undefined.

  Serialize a full SSL context

  The format of the serialized data is:
  (in the presentation language of TLS, RFC 8446 section 3)

  // header
  opaque mbedtls_version[3];   // major, minor, patch
  opaque context_format[5];    // version-specific field determining
  // the format of the remaining
  // serialized data.

  Note: When updating the format, remember to keep these
  version+format bytes. (We may make their size part of the API.)

  // session sub-structure
  opaque session<1..2^32-1>;  // see mbedtls_ssl_session_save()
  // transform sub-structure
  uint8 random[64];           // ServerHello.random+ClientHello.random
  uint8 in_cid<0..2^8-1>      // Connection ID: expected incoming value
  uint8 out_cid<0..2^8-1>     // Connection ID: outgoing value to use
  // fields from ssl_context
  uint32 badmac_seen_or_in_hsfraglen;         // DTLS: number of records with failing MAC
  uint64 in_window_top;       // DTLS: last validated record seq_num
  uint64 in_window;           // DTLS: bitmask for replay protection
  uint8 disable_datagram_packing; // DTLS: only one record per datagram
  uint64 cur_out_ctr;         // Record layer: outgoing sequence number
  uint16 mtu;                 // DTLS: path mtu (max outgoing fragment size)
  uint8 alpn_chosen<0..2^8-1> // ALPN: negotiated application protocol

  Note that many fields of the ssl_context or sub-structures are not
  serialized, as they fall in one of the following categories:

  1. forced value (eg in_left must be 0)
  2. pointer to dynamically-allocated memory (eg session, transform)
  3. value can be re-derived from other data (eg session keys from MS)
  4. value was temporary (eg content of input buffer)
  5. value will be provided by the user again (eg I/O callbacks and context)

  see: mbedtls_ssl_context_load()

  warning: The serialized data contains highly sensitive material,
  including the master secret from which the session's traffic
  keys are derived.

  The serialized data is not cryptographically protected.
  It is the responsibility of the user of the
  mbedtls_ssl_context_save() and
  mbedtls_ssl_context_load() APIs to ensure both its
  confidentiality and integrity while stored or transported.

  See the mbedtls_ssl_context_load() documentation for
  additional information.

  note: The serialized data only contains the data that is
  necessary to resume the connection: negotiated protocol
  options, session identifier, keys, etc.
  Loading a saved SSL context does not restore settings and
  state related to how the application accesses the context,
  such as configured callback functions, user data, pending
  incoming or outgoing data, etc.

  note: This feature is currently only available under certain
  conditions, see the documentation of the return value
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA for details.

  note: When this function succeeds, it calls
  mbedtls_ssl_session_reset() on `ssl` which as a result is
  no longer associated with the connection that has been
  serialized. This avoids creating copies of the connection
  state. You're then free to either re-use the context
  structure for a different connection, or call
  mbedtls_ssl_free() on it. See the documentation of
  mbedtls_ssl_session_reset() for more details.

  note: `olen` is updated to the correct value regardless of
  whether `buf_len` was large enough. This makes it possible
  to determine the necessary size by calling this function
  with `buf` set to `NULL` and `buf_len` to `0.` However,
  the value of `olen` is only guaranteed to be correct when
  the function returns #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL or

  </details>

  **C implementation:** [ssl_tls.c:5127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5127)

  Source: [ssl_tls.c:5089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5089) · [ssl.h:5604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5604) · [LMX adapter: net.lm2:34923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34923)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d355874ce8776f86).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L35166)

  **Call shape [`mbedtls_ssl_list_ciphersuites`](../../docs/core_catalog/bindings/net.lm2#L35166):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_list_ciphersuites()
  ```

  **C implementation — source variants:** [ssl_ciphersuites.c:1796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1796) · [ssl_ciphersuites.c:1814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1814)

  Source: [ssl_ciphersuites.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-461) · [LMX adapter: net.lm2:35161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35161)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf03703c910fc4c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L33471)

  TLS-PRF function for key derivation.

  **Result:** 0 on success. An SSL specific error on failure.

  **Call shape [`mbedtls_ssl_tls_prf`](../../docs/core_catalog/bindings/net.lm2#L33471):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_tls_prf(input_prf input_secret input_slen input_label input_random input_rlen input_dstbuf input_dlen)
  ```

  **C implementation:** [ssl_tls.c:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-469)

  Source: [ssl.h:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5827) · [LMX adapter: net.lm2:33450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33450) · [ssl.h:5842](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5842) · [LMX adapter: net.lm2:33450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33450)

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

- [`net\tls\mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L35187)

  **Call shape [`mbedtls_ssl_ciphersuite_get_id`](../../docs/core_catalog/bindings/net.lm2#L35187):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_id(input_info)
  ```

  **Implementation in header:** [ssl_ciphersuites.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-471) · [LMX adapter: net.lm2:35181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35181)

  Source: [ssl_ciphersuites.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-471) · [LMX adapter: net.lm2:35181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35181)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1c862de0c6bdf45a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L35177)

  **Call shape [`mbedtls_ssl_ciphersuite_get_name`](../../docs/core_catalog/bindings/net.lm2#L35177):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_name(input_info)
  ```

  **Implementation in header:** [ssl_ciphersuites.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-466) · [LMX adapter: net.lm2:35171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35171)

  Source: [ssl_ciphersuites.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-466) · [LMX adapter: net.lm2:35171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9f976055b824ec16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L35220)

  Retrieve the configuration data set by mbedtls_ssl_conf_async_private_cb().

  **Result:** The configuration data set by
  mbedtls_ssl_conf_async_private_cb().

  **Call shape [`mbedtls_ssl_conf_get_async_config_data`](../../docs/core_catalog/bindings/net.lm2#L35220):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_async_config_data(input_conf)
  ```

  **C implementation:** [ssl_tls.c:3136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3136)

  Source: [ssl.h:3013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3013) · [LMX adapter: net.lm2:35213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35213) · [ssl.h:3021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3021) · [LMX adapter: net.lm2:35213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fef002cc15ab010a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L35209)

  Get the current endpoint type

  **Result:** Endpoint type, either MBEDTLS_SSL_IS_CLIENT
  or MBEDTLS_SSL_IS_SERVER

  **Call shape [`mbedtls_ssl_conf_get_endpoint`](../../docs/core_catalog/bindings/net.lm2#L35209):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_endpoint(input_conf)
  ```

  **Implementation in header:** [ssl.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2124) · [LMX adapter: net.lm2:35202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35202)

  Source: [ssl.h:2116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2116) · [LMX adapter: net.lm2:35202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35202) · [ssl.h:2124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2124) · [LMX adapter: net.lm2:35202](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6b9ebe2a57d44dcc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35432)

  Retrieve the user data in an SSL configuration as an integer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_conf_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35432):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_n(input_conf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the value last set with mbedtls_ssl_conf_set_user_data_n(), or
  0 if mbedtls_ssl_conf_set_user_data_n() has not previously been
  called. The value is undefined if mbedtls_ssl_conf_set_user_data_p() has
  been called without a subsequent call to mbedtls_ssl_conf_set_user_data_n().

  </details>

  **Implementation in header:** [ssl.h:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2906) · [LMX adapter: net.lm2:35425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35425)

  Source: [ssl.h:2896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2896) · [LMX adapter: net.lm2:35425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35425) · [ssl.h:2906](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2906) · [LMX adapter: net.lm2:35425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35425)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6978dad60671b81e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35421)

  Retrieve the user data in an SSL configuration as a pointer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_conf_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35421):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_get_user_data_p(input_conf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the value last set with mbedtls_ssl_conf_set_user_data_p(), or
  NULL if mbedtls_ssl_conf_set_user_data_p() has not previously been
  called. The value is undefined if mbedtls_ssl_conf_set_user_data_n() has
  been called without a subsequent call to mbedtls_ssl_conf_set_user_data_p().

  </details>

  **Implementation in header:** [ssl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2890) · [LMX adapter: net.lm2:35414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35414)

  Source: [ssl.h:2880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2880) · [LMX adapter: net.lm2:35414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35414) · [ssl.h:2890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2890) · [LMX adapter: net.lm2:35414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35414)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8b056455ebcbac4f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L34397)

  Set the maximum amount of 0-RTT data in bytes Default: #MBEDTLS_SSL_MAX_EARLY_DATA_SIZE

  **Call shape [`mbedtls_ssl_conf_max_early_data_size`](../../docs/core_catalog/bindings/net.lm2#L34397):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_early_data_size(input_conf input_max_early_data_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function sets the value of the max_early_data_size
  field of the early data indication extension included in
  the NewSessionTicket messages that the server may send.

  The value defines the maximum amount of 0-RTT data
  in bytes that a client will be allowed to send when using
  one of the tickets defined by the NewSessionTicket messages.

  note: When resuming a session using a ticket, if the server receives more
  early data than allowed for the ticket, it terminates the connection.
  The maximum amount of 0-RTT data should thus be large enough
  to allow a minimum of early data to be exchanged.

  warning: This interface DOES NOT influence/limit the amount of early data
  that can be received through previously created and issued tickets,
  which clients may have stored.

  </details>

  **C implementation:** [ssl_tls.c:1821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1821)

  Source: [ssl.h:2204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2204) · [LMX adapter: net.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34390) · [ssl.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2228) · [LMX adapter: net.lm2:34390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34390)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d1ac4a11c210731).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34063)

  Set the maximum supported version sent from the client side and/or accepted at the server side.

  **Call shape [`mbedtls_ssl_conf_max_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34063):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_tls_version(input_conf input_tls_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: After the handshake, you can call
  mbedtls_ssl_get_version_number() to see what version was
  negotiated.

  </details>

  **Implementation in header:** [ssl.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4460) · [LMX adapter: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34055)

  Source: [ssl.h:4448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4448) · [LMX adapter: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34055) · [ssl.h:4460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4460) · [LMX adapter: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5ad3b61b879d62d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33954)

  Set the maximum supported version sent from the client side and/or accepted at the server side.

  **Call shape [`mbedtls_ssl_conf_max_version`](../../docs/core_catalog/bindings/net.lm2#L33954):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_max_version(input_conf input_major input_minor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  See also the documentation of mbedtls_ssl_conf_min_version().

  mbedtls_ssl_conf_max_tls_version().

  note: This ignores ciphersuites from higher versions.

  note: This function is deprecated and has been replaced by

  </details>

  **C implementation:** [ssl_tls.c:2999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2999)

  Source: [ssl.h:4427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4427) · [LMX adapter: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33944) · [ssl.h:4444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4444) · [LMX adapter: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2bf02a9c1d512f2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34071)

  Set the minimum supported version sent from the client side and/or accepted at the server side.

  **Call shape [`mbedtls_ssl_conf_min_tls_version`](../../docs/core_catalog/bindings/net.lm2#L34071):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_tls_version(input_conf input_tls_version)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: After the handshake, you can call
  mbedtls_ssl_get_version_number() to see what version was
  negotiated.

  </details>

  **Implementation in header:** [ssl.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4517) · [LMX adapter: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34055)

  Source: [ssl.h:4505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4505) · [LMX adapter: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34055) · [ssl.h:4517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4517) · [LMX adapter: net.lm2:34055](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34055)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_850a5aa1e4685be1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33963)

  Set the minimum accepted SSL/TLS protocol version

  **Call shape [`mbedtls_ssl_conf_min_version`](../../docs/core_catalog/bindings/net.lm2#L33963):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_min_version(input_conf input_major input_minor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  minor = #MBEDTLS_SSL_MINOR_VERSION_3
  - TLS 1.3: `major` = #MBEDTLS_SSL_MAJOR_VERSION_3,
  minor = #MBEDTLS_SSL_MINOR_VERSION_4

  Note that the numbers in the constant names are the
  TLS internal protocol numbers, and the minor versions
  differ by one from the human-readable versions!

  mbedtls_ssl_conf_min_tls_version().

  note: By default, all supported versions are accepted.
  Future versions of the library may disable older
  protocol versions by default if they become deprecated.

  note: The following versions are supported (if enabled at
  compile time):
  - (D)TLS 1.2: `major` = #MBEDTLS_SSL_MAJOR_VERSION_3,
  note: Input outside of the SSL_MAX_XXXXX_VERSION and
  SSL_MIN_XXXXX_VERSION range is ignored.

  note: After the handshake, you can call
  mbedtls_ssl_get_version_number() to see what version was
  negotiated.

  note: This function is deprecated and has been replaced by

  </details>

  **C implementation:** [ssl_tls.c:3004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3004)

  Source: [ssl.h:4467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4467) · [LMX adapter: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33944) · [ssl.h:4501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4501) · [LMX adapter: net.lm2:33944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33944)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0718942e0dc46e19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33915)

  Manage support for mki(master key id) value in use_srtp extension. MKI is an optional part of SRTP used for key management and re-keying. See RFC3711 section 3.1 for details. The default value is #MBEDTLS_SSL_DTLS_SRTP_MKI_UNSUPPORTED.

  **Call shape [`mbedtls_ssl_conf_srtp_mki_value_supported`](../../docs/core_catalog/bindings/net.lm2#L33915):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_srtp_mki_value_supported(input_conf input_support_mki_value)
  ```

  **C implementation:** [ssl_tls.c:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2929)

  Source: [ssl.h:4346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4346) · [LMX adapter: net.lm2:33905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33905) · [ssl.h:4359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4359) · [LMX adapter: net.lm2:33905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33905)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_74e5bd03726241c8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L35321)

  Return the SSL configuration structure associated with the given SSL context.

  **Result:** Pointer to the SSL configuration associated with `ssl.`

  **Call shape [`mbedtls_ssl_context_get_config`](../../docs/core_catalog/bindings/net.lm2#L35321):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_context_get_config(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The pointer returned by this function is guaranteed to
  remain valid until the context is freed.

  </details>

  **Implementation in header:** [ssl.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2298) · [LMX adapter: net.lm2:35314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35314)

  Source: [ssl.h:2288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2288) · [LMX adapter: net.lm2:35314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35314) · [ssl.h:2298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2298) · [LMX adapter: net.lm2:35314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35314)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a383c763e28b1a0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34959)

  Set the mki_value for the current DTLS-SRTP session.

  **Result:** 0 on success
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE

  **Call shape [`mbedtls_ssl_dtls_srtp_set_mki_value`](../../docs/core_catalog/bindings/net.lm2#L34959):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_dtls_srtp_set_mki_value(input_ssl input_mki_value input_mki_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function is relevant on client side only.
  The server discovers the mki value during handshake.
  A mki value set on server side using this function
  is ignored.

  </details>

  **C implementation:** [ssl_tls.c:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2935)

  Source: [ssl.h:4385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4385) · [LMX adapter: net.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34948) · [ssl.h:4401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4401) · [LMX adapter: net.lm2:34948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34948)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_746d5dc7eeae7f45).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L35233)

  Get the name of the negotiated Application Layer Protocol. This function should be called after the handshake is completed.

  **Result:** Protocol name, or NULL if no protocol was negotiated.

  **Call shape [`mbedtls_ssl_get_alpn_protocol`](../../docs/core_catalog/bindings/net.lm2#L35233):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_alpn_protocol(input_ssl)
  ```

  **C implementation:** [ssl_tls.c:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2922)

  Source: [ssl.h:4316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4316) · [LMX adapter: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35225) · [ssl.h:4325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4325) · [LMX adapter: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_50148febf4a6ceb3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L35310)

  Retrieve the asynchronous operation user context.

  **Result:** The asynchronous operation user context that was last
  set during the current handshake. If
  mbedtls_ssl_set_async_operation_data() has not yet been
  called during the current handshake, this function returns

  **Call shape [`mbedtls_ssl_get_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L35310):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_async_operation_data(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL.

  note: This function may only be called while a handshake
  is in progress.

  </details>

  **C implementation:** [ssl_tls.c:3141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3141)

  Source: [ssl.h:3023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3023) · [LMX adapter: net.lm2:35301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35301) · [ssl.h:3037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3037) · [LMX adapter: net.lm2:35301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_23eb3b692f81f948).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L35346)

  Return the number of application data bytes remaining to be read from the current record.

  **Result:** How many bytes are available in the application
  data record read buffer.

  **Call shape [`mbedtls_ssl_get_bytes_avail`](../../docs/core_catalog/bindings/net.lm2#L35346):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_bytes_avail(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SSL get accessors

  note: When working over a datagram transport, this is
  useful to detect the current datagram's boundary
  in case `mbedtls_ssl_read` has written the maximal
  amount of data fitting into the input buffer.

  </details>

  **C implementation:** [ssl_msg.c:5588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5588)

  Source: [ssl_msg.c:5585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5585) · [ssl.h:4852](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4852) · [LMX adapter: net.lm2:35339](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35339)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6172b6075fb989a5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L35240)

  Return the name of the current ciphersuite

  **Result:** a string containing the ciphersuite name

  **Call shape [`mbedtls_ssl_get_ciphersuite`](../../docs/core_catalog/bindings/net.lm2#L35240):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite(input_ssl)
  ```

  **C implementation:** [ssl_tls.c:3184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3184)

  Source: [ssl.h:4892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4892) · [LMX adapter: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35225) · [ssl.h:4899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4899) · [LMX adapter: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2d5fd9f597860cbd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32876)

  Return the ID of the ciphersuite associated with the given name

  **Result:** the ID with the ciphersuite or 0 if not found

  **Call shape [`mbedtls_ssl_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L32876):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id(input_ciphersuite_name)
  ```

  **C implementation:** [ssl_ciphersuites.c:1890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1890)

  Source: [ssl.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2043) · [LMX adapter: net.lm2:32869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-32869) · [ssl.h:2051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2051) · [LMX adapter: net.lm2:32869](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-32869)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91a400a77cbc5c84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L35265)

  Return the id of the current ciphersuite

  **Result:** a ciphersuite id

  **Call shape [`mbedtls_ssl_get_ciphersuite_id_from_ssl`](../../docs/core_catalog/bindings/net.lm2#L35265):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_id_from_ssl(input_ssl)
  ```

  **C implementation:** [ssl_tls.c:3175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3175)

  Source: [ssl.h:4883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4883) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251) · [ssl.h:4890](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4890) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d35309cea96c41a1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32897)

  Return the name of the ciphersuite associated with the given ID

  **Result:** a string containing the ciphersuite name

  **Call shape [`mbedtls_ssl_get_ciphersuite_name`](../../docs/core_catalog/bindings/net.lm2#L32897):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_ciphersuite_name(input_ciphersuite_id)
  ```

  **C implementation:** [ssl_ciphersuites.c:1877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1877)

  Source: [ssl.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2033) · [LMX adapter: net.lm2:32890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-32890) · [ssl.h:2041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2041) · [LMX adapter: net.lm2:32890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-32890)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4ffa4f0e043501b9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L35486)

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

  **Call shape [`mbedtls_ssl_get_early_data_status`](../../docs/core_catalog/bindings/net.lm2#L35486):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_early_data_status(input_ssl)
  ```

  **C implementation:** [ssl_tls13_client.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls13_client.c&lang=en#line-2347)

  Source: [ssl.h:5565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5565) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465) · [ssl.h:5591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5591) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0100501611ea13cf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34804)

  Get information about our request for usage of the CID extension in the current connection.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_get_own_cid`](../../docs/core_catalog/bindings/net.lm2#L34804):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_own_cid(input_ssl input_enabled input_own_cid input_own_cid_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL in case the value of our CID isn't needed. If
  it is not `NULL`, `own_cid_len` must not be `NULL.`
  NULL, too.

  note: If we are requesting an empty CID this function sets
  `*enabled` to #MBEDTLS_SSL_CID_DISABLED (the rationale
  for this is that the resulting outcome is the
  same as if the CID extensions wasn't requested).

  </details>

  **C implementation:** [ssl_tls.c:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-132)

  Source: [ssl.h:2434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2434) · [LMX adapter: net.lm2:34786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34786) · [ssl.h:2463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2463) · [LMX adapter: net.lm2:34786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34786)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d765d7283e12cfd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L33337)

  **Call shape [`mbedtls_ssl_get_srtp_profile_as_string`](../../docs/core_catalog/bindings/net.lm2#L33337):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_srtp_profile_as_string(input_profile)
  ```

  **Implementation in header:** [ssl.h:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4330) · [LMX adapter: net.lm2:33332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33332)

  Source: [ssl.h:4330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4330) · [LMX adapter: net.lm2:33332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4dee9d12cbe5c8c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35563)

  Retrieve the user data in an SSL context as an integer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_get_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35563):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_n(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the value last set with mbedtls_ssl_set_user_data_n(), or
  0 if mbedtls_ssl_set_user_data_n() has not previously been
  called. The value is undefined if mbedtls_ssl_set_user_data_p() has
  been called without a subsequent call to mbedtls_ssl_set_user_data_n().

  </details>

  **Implementation in header:** [ssl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2969) · [LMX adapter: net.lm2:35556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35556)

  Source: [ssl.h:2959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2959) · [LMX adapter: net.lm2:35556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35556) · [ssl.h:2969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2969) · [LMX adapter: net.lm2:35556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35556)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5a1425638fdc2ff2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35552)

  Retrieve the user data in an SSL context as a pointer.

  **Result:** The current value of the user data.

  **Call shape [`mbedtls_ssl_get_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L35552):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_user_data_p(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the value last set with mbedtls_ssl_set_user_data_p(), or
  NULL if mbedtls_ssl_set_user_data_p() has not previously been
  called. The value is undefined if mbedtls_ssl_set_user_data_n() has
  been called without a subsequent call to mbedtls_ssl_set_user_data_p().

  </details>

  **Implementation in header:** [ssl.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2953) · [LMX adapter: net.lm2:35545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35545)

  Source: [ssl.h:2943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2943) · [LMX adapter: net.lm2:35545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35545) · [ssl.h:2953](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2953) · [LMX adapter: net.lm2:35545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35545)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3da6c841da593ff3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L35247)

  Return the current TLS version

  **Result:** a string containing the TLS version

  **Call shape [`mbedtls_ssl_get_version`](../../docs/core_catalog/bindings/net.lm2#L35247):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version(input_ssl)
  ```

  <a id="worked-capi_02859286543d80c9"></a>
  **LMX example · `mbedtls_ssl_get_version`**

  Save the address returned by `mbedtls_ssl_get_version` and check it before accessing the data.

  ```lm2
  const: @char: address := net\tls\mbedtls\mbedtls_ssl_get_version(ssl)
  int: hasAddress := address != 0
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [ssl_tls.c:3193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3193)

  Source: [ssl.h:4919](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4919) · [LMX adapter: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35225) · [ssl.h:4926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4926) · [LMX adapter: net.lm2:35225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35225)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02859286543d80c9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L35297)

  Return the (D)TLS protocol version negotiated in the given connection.

  **Result:** The negotiated protocol version.

  **Call shape [`mbedtls_ssl_get_version_number`](../../docs/core_catalog/bindings/net.lm2#L35297):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_version_number(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If you call this function too early during the initial
  handshake, before the two sides have agreed on a version,
  this function returns #MBEDTLS_SSL_VERSION_UNKNOWN.

  </details>

  **Implementation in header:** [ssl.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4913) · [LMX adapter: net.lm2:35290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35290)

  Source: [ssl.h:4902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4902) · [LMX adapter: net.lm2:35290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35290) · [ssl.h:4913](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4913) · [LMX adapter: net.lm2:35290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35290)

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

- [`net\tls\mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34433)

  Set the user data in an SSL configuration to an integer.

  **Call shape [`mbedtls_ssl_conf_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L34433):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_n(input_conf input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can retrieve this value later with mbedtls_ssl_conf_get_user_data_n().

  </details>

  **Implementation in header:** [ssl.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2873) · [LMX adapter: net.lm2:34426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34426)

  Source: [ssl.h:2866](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2866) · [LMX adapter: net.lm2:34426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34426) · [ssl.h:2873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2873) · [LMX adapter: net.lm2:34426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34426)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ab04621720bcbf2c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34119)

  Set the user data in an SSL configuration to a pointer.

  **Call shape [`mbedtls_ssl_conf_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34119):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_set_user_data_p(input_conf input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can retrieve this value later with mbedtls_ssl_conf_get_user_data_p().

  note: The library stores `p` without accessing it. It is the responsibility
  of the caller to ensure that the pointer remains valid.

  </details>

  **Implementation in header:** [ssl.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2859) · [LMX adapter: net.lm2:34112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34112)

  Source: [ssl.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2849) · [LMX adapter: net.lm2:34112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34112) · [ssl.h:2859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2859) · [LMX adapter: net.lm2:34112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34112)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_27e770f665a69aae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33979)

  Load reasonable default SSL configuration values. (You need to call mbedtls_ssl_config_init() first.)

  **Result:** 0 if successful, or
  MBEDTLS_ERR_XXX_ALLOC_FAILED on memory allocation error.

  **Call shape [`mbedtls_ssl_config_defaults`](../../docs/core_catalog/bindings/net.lm2#L33979):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_defaults(input_conf input_endpoint input_transport input_preset)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Load default in mbedtls_ssl_config

  note: See `mbedtls_ssl_conf_transport`() for notes on DTLS.

  </details>

  **C implementation:** [ssl_tls.c:5927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5927)

  Source: [ssl_tls.c:5924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5924) · [ssl.h:5784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5784) · [LMX adapter: net.lm2:33968](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33968)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c557f7a29541c419).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L35073)

  Set expiration delay for cookies (Default MBEDTLS_SSL_COOKIE_TIMEOUT)

  **Call shape [`mbedtls_ssl_cookie_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L35073):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_set_timeout(input_ctx input_delay)
  ```

  **C implementation:** [ssl_cookie.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-80)

  Source: [ssl_cookie.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-76) · [LMX adapter: net.lm2:35065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35065) · [ssl_cookie.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-85) · [LMX adapter: net.lm2:35065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35065)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ff3bc3e9556d562f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L35060)

  Setup cookie context (generate keys)

  **Call shape [`mbedtls_ssl_cookie_setup`](../../docs/core_catalog/bindings/net.lm2#L35060):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_setup(input_ctx input_f_rng input_p_rng)
  ```

  **C implementation:** [ssl_cookie.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-104)

  Source: [ssl_cookie.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-69) · [LMX adapter: net.lm2:35049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35049) · [ssl_cookie.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-72) · [LMX adapter: net.lm2:35049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35049)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52882d721535dfaa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34666)

  Retrieve the asynchronous operation user context.

  **Call shape [`mbedtls_ssl_set_async_operation_data`](../../docs/core_catalog/bindings/net.lm2#L34666):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_async_operation_data(input_ssl input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function may only be called while a handshake
  is in progress.

  </details>

  **C implementation:** [ssl_tls.c:3150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3150)

  Source: [ssl.h:3039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3039) · [LMX adapter: net.lm2:34658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34658) · [ssl.h:3050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3050) · [LMX adapter: net.lm2:34658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34658)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_edfb86301c55ae30).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34695)

  Set the underlying BIO callbacks for write, read and read-with-timeout.

  **Call shape [`mbedtls_ssl_set_bio`](../../docs/core_catalog/bindings/net.lm2#L34695):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_bio(input_ssl input_p_bio input_f_send input_f_recv input_f_recv_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_recv_t and `mbedtls_ssl_recv_timeout_t` for
  the conventions those callbacks must follow.

  mbedtls_net_send(), `mbedtls_net_recv`() and
  mbedtls_net_recv_timeout() that are suitable to be used
  here.

  note: One of f_recv or f_recv_timeout can be NULL, in which case
  the other is used. If both are non-NULL, f_recv_timeout is
  used and f_recv is ignored (as if it were NULL).

  note: The two most common use cases are:
  - non-blocking I/O, f_recv != NULL, f_recv_timeout == NULL
  - blocking I/O, f_recv == NULL, f_recv_timeout != NULL

  note: For DTLS, you need to provide either a non-NULL
  f_recv_timeout callback, or a f_recv that doesn't block.

  note: See the documentations of `mbedtls_ssl_send_t`,
  note: On some platforms, net_sockets.c provides

  </details>

  **C implementation:** [ssl_tls.c:1700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1700)

  Source: [ssl.h:2304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2304) · [LMX adapter: net.lm2:34682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34682) · [ssl.h:2334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2334) · [LMX adapter: net.lm2:34682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34682)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1d272ce0b9947dce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L34609)

  Configure the use of the Connection ID (CID) extension in subsequent handshakes.

  **Result:** `0` on success. In this case, the CID configuration
  applies to subsequent handshakes.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_set_cid`](../../docs/core_catalog/bindings/net.lm2#L34609):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_cid(input_ssl input_enable input_own_cid input_own_cid_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Reference: RFC 9146 (or draft-ietf-tls-dtls-connection-id-05
  https://tools.ietf.org/html/draft-ietf-tls-dtls-connection-id-05
  for legacy version)

  The DTLS CID extension allows the reliable association of
  DTLS records to DTLS connections across changes in the
  underlying transport (changed IP and Port metadata) by
  adding explicit connection identifiers (CIDs) to the
  headers of encrypted DTLS records. The desired CIDs are
  configured by the application layer and are exchanged in
  new `ClientHello` / `ServerHello` extensions during the
  handshake, where each side indicates the CID it wants the
  peer to use when writing encrypted messages.

  The CIDs are
  put to use once records get encrypted: the stack discards
  any incoming records that don't include the configured CID
  in their header, and adds the peer's requested CID to the
  headers of outgoing messages.

  This API enables or disables the use of the CID extension
  in subsequent handshakes and sets the value of the CID to
  be used for incoming messages.

  len parameter passed to mbedtls_ssl_conf_cid()
  when configuring the ::mbedtls_ssl_config that `ssl`
  is bound to.

  note: The value of `own_cid_len` must match the value of the
  note: This CID configuration applies to subsequent handshakes
  performed on the SSL context `ssl`, but does not trigger
  one. You still have to call `mbedtls_ssl_handshake()`
  (for the initial handshake) or `mbedtls_ssl_renegotiate()`
  (for a renegotiation handshake) explicitly after a
  successful call to this function to run the handshake.

  note: This call cannot guarantee that the use of the CID
  will be successfully negotiated in subsequent handshakes,
  because the peer might not support it. Specifically:
  - On the Client, enabling the use of the CID through
  this call implies that the `ClientHello` in subsequent
  handshakes will include the CID extension, thereby
  offering the use of the CID to the server. Only if
  the `ServerHello` contains the CID extension, too,
  the CID extension will actually be put to use.
  - On the Server, enabling the use of the CID through
  this call implies that the server will look for
  the CID extension in a `ClientHello` from the client,
  and, if present, reply with a CID extension in its
  `ServerHello`.

  note: To check whether the use of the CID was negotiated
  after the subsequent handshake has completed, please
  use the API mbedtls_ssl_get_peer_cid().

  warning: If the use of the CID extension is enabled in this call
  and the subsequent handshake negotiates its use, Mbed TLS
  will silently drop every packet whose CID does not match
  the CID configured in `own_cid.` It is the responsibility
  of the user to adapt the underlying transport to take care
  of CID-based demultiplexing before handing datagrams to
  Mbed TLS.

  </details>

  **C implementation:** [ssl_tls.c:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-100)

  Source: [ssl.h:2345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2345) · [LMX adapter: net.lm2:34590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34590) · [ssl.h:2429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2429) · [LMX adapter: net.lm2:34590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34590)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_14165147fe78d4fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L34543)

  Set client's transport-level identification info. (Server only. DTLS only.)

  **Result:** 0 on success,
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA if used on client,
  MBEDTLS_ERR_SSL_ALLOC_FAILED if out of memory.

  **Call shape [`mbedtls_ssl_set_client_transport_id`](../../docs/core_catalog/bindings/net.lm2#L34543):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_client_transport_id(input_ssl input_info input_ilen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is usually the IP address (and port), but could be
  anything identify the client depending on the underlying
  network stack. Used for HelloVerifyRequest with DTLS.
  This is *not* used to route the actual packets.

  note: An internal copy is made, so the info buffer can be reused.

  </details>

  **C implementation:** [ssl_tls12_server.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls12_server.c&lang=en#line-48)

  Source: [ssl.h:3123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3123) · [LMX adapter: net.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34531) · [ssl.h:3142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3142) · [LMX adapter: net.lm2:34531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f7a52eaa387f3e70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L35017)

  Allow or disallow packing of multiple handshake records within a single datagram.

  **Call shape [`mbedtls_ssl_set_datagram_packing`](../../docs/core_catalog/bindings/net.lm2#L35017):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_datagram_packing(input_ssl input_allow_packing)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This is enabled by default and should only be disabled
  for test purposes, or if datagram packing causes
  interoperability issues with peers that don't support it.

  note: Allowing datagram packing reduces the network load since
  there's less overhead if multiple messages share the same
  datagram. Also, it increases the handshake efficiency
  since messages belonging to a single datagram will not
  be reordered in transit, and so future message buffering
  or flight retransmission (if no buffering is used) as
  means to deal with reordering are needed less frequently.

  note: Application records are not affected by this option and
  are currently always sent in separate datagrams.

  </details>

  **C implementation:** [ssl_tls.c:1655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1655)

  Source: [ssl.h:3194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3194) · [LMX adapter: net.lm2:35008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35008) · [ssl.h:3222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3222) · [LMX adapter: net.lm2:35008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35008)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d2a68c5d8606f29).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34848)

  Set the data required to verify peer certificate for the current handshake

  **Call shape [`mbedtls_ssl_set_hs_ca_chain`](../../docs/core_catalog/bindings/net.lm2#L34848):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ca_chain(input_ssl input_ca_chain input_ca_crl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Same as `mbedtls_ssl_conf_ca_chain`() but for use within
  the SNI callback or the certificate selection callback.

  </details>

  **C implementation:** [ssl_tls.c:1941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1941)

  Source: [ssl.h:4189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4189) · [LMX adapter: net.lm2:34839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34839) · [ssl.h:4200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4200) · [LMX adapter: net.lm2:34839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34839)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0da4bfe23e3516c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34758)

  Set DN hints sent to client in CertificateRequest message

  **Call shape [`mbedtls_ssl_set_hs_dn_hints`](../../docs/core_catalog/bindings/net.lm2#L34758):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_dn_hints(input_ssl input_crt)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Same as `mbedtls_ssl_conf_dn_hints`() but for use within
  the SNI callback or the certificate selection callback.

  </details>

  **C implementation:** [ssl_tls.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1950)

  Source: [ssl.h:4205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4205) · [LMX adapter: net.lm2:34750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34750) · [ssl.h:4215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4215) · [LMX adapter: net.lm2:34750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34750)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_66000048fce30246).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L34573)

  Set the EC J-PAKE password for current handshake.

  **Result:** 0 on success, or a negative error code.

  **Call shape [`mbedtls_ssl_set_hs_ecjpake_password`](../../docs/core_catalog/bindings/net.lm2#L34573):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password(input_ssl input_pw input_pw_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_reset() and `mbedtls_ssl_handshake`().
  Password cannot be empty (see RFC 8236).

  note: An internal copy is made, and destroyed as soon as the
  handshake is completed, or when the SSL context is reset or
  freed.

  note: The SSL context needs to be already set up. The right place
  to call this function is between `mbedtls_ssl_setup`() or

  </details>

  **C implementation — source variants:** [ssl_tls.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2034) · [ssl_tls.c:2093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2093)

  Source: [ssl.h:4261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4261) · [LMX adapter: net.lm2:34562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34562) · [ssl.h:4279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4279) · [LMX adapter: net.lm2:34562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7123b2f4605509cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34653)

  Set the EC J-PAKE opaque password for current handshake.

  **Result:** 0 on success, or a negative error code.

  **Call shape [`mbedtls_ssl_set_hs_ecjpake_password_opaque`](../../docs/core_catalog/bindings/net.lm2#L34653):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password_opaque(input_ssl input_pwd)
  ```

  <a id="worked-capi_696d0506754a164e"></a>
  **LMX example · `mbedtls_ssl_set_hs_ecjpake_password_opaque`**

  Check whether `mbedtls_ssl_set_hs_ecjpake_password_opaque` succeeded.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_set_hs_ecjpake_password_opaque(ssl pwd)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_reset() and `mbedtls_ssl_handshake`().

  note: The key must remain valid until the handshake is over.

  note: The SSL context needs to be already set up. The right place
  to call this function is between `mbedtls_ssl_setup`() or

  </details>

  **C implementation:** [ssl_tls.c:2071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2071)

  Source: [ssl.h:4283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4283) · [LMX adapter: net.lm2:34644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34644) · [ssl.h:4297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4297) · [LMX adapter: net.lm2:34644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34644)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_696d0506754a164e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L35032)

  Set the Maximum Transport Unit (MTU). Special value: 0 means unset (no limit). This represents the maximum size of a datagram payload handled by the transport layer (usually UDP) as determined by the network link and stack. In practice, this controls the maximum size datagram the DTLS layer will pass to the f_send() callback set using `mbedtls_ssl_set_bio`().

  **Call shape [`mbedtls_ssl_set_mtu`](../../docs/core_catalog/bindings/net.lm2#L35032):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_mtu(input_ssl input_mtu)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The limit on datagram size is converted to a limit on
  record payload by subtracting the current overhead of
  encapsulation and encryption/authentication if any.

  note: This can be called at any point during the connection, for
  example when a Path Maximum Transfer Unit (PMTU)
  estimate becomes available from other sources,
  such as lower (or higher) protocol layers.

  note: This setting only controls the size of the packets we send,
  and does not restrict the size of the datagrams we're
  willing to receive. Client-side, you can request the
  server to use smaller records with \c
  mbedtls_ssl_conf_max_frag_len().

  note: If both a MTU and a maximum fragment length have been
  configured (or negotiated with the peer), the resulting
  lower limit on record payload (see first note) is used.

  note: This can only be used to decrease the maximum size
  of datagrams (hence records, see first note) sent. It
  cannot be used to increase the maximum size of records over
  the limit set by #MBEDTLS_SSL_OUT_CONTENT_LEN.

  note: Values lower than the current record layer expansion will
  result in an error when trying to send data.

  </details>

  **C implementation:** [ssl_tls.c:1713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1713)

  Source: [ssl.h:2512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2512) · [LMX adapter: net.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35022) · [ssl.h:2551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2551) · [LMX adapter: net.lm2:35022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35022)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f06cf9086c412951).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34711)

  Set the timer callbacks (Mandatory for DTLS.)

  **Call shape [`mbedtls_ssl_set_timer_cb`](../../docs/core_catalog/bindings/net.lm2#L34711):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_timer_cb(input_ssl input_p_timer input_f_set_timer input_f_get_timer)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_get_timer_t for the conventions this pair of
  callbacks must follow.

  mbedtls_timing_set_delay() and
  mbedtls_timing_get_delay() that are suitable for using
  here, except if using an event-driven style.

  note: See the documentation of `mbedtls_ssl_set_timer_t` and
  note: On some platforms, timing.c provides
  note: See also the "DTLS tutorial" article in our knowledge base.
  https://mbed-tls.readthedocs.io/en/latest/kb/how-to/dtls-tutorial

  </details>

  **C implementation:** [ssl_tls.c:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1724)

  Source: [ssl.h:2644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2644) · [LMX adapter: net.lm2:34700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34700) · [ssl.h:2664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2664) · [LMX adapter: net.lm2:34700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34700)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5190f7ba22d80092).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35044)

  Set the user data in an SSL context to an integer.

  **Call shape [`mbedtls_ssl_set_user_data_n`](../../docs/core_catalog/bindings/net.lm2#L35044):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_n(input_ssl input_n)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can retrieve this value later with mbedtls_ssl_get_user_data_n().

  </details>

  **Implementation in header:** [ssl.h:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2936) · [LMX adapter: net.lm2:35037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35037)

  Source: [ssl.h:2929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2929) · [LMX adapter: net.lm2:35037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35037) · [ssl.h:2936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2936) · [LMX adapter: net.lm2:35037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35037)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ce7b1bebd0defa8d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34677)

  Set the user data in an SSL context to a pointer.

  **Call shape [`mbedtls_ssl_set_user_data_p`](../../docs/core_catalog/bindings/net.lm2#L34677):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_user_data_p(input_ssl input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can retrieve this value later with mbedtls_ssl_get_user_data_p().

  note: The library stores `p` without accessing it. It is the responsibility
  of the caller to ensure that the pointer remains valid.

  </details>

  **Implementation in header:** [ssl.h:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2922) · [LMX adapter: net.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34670)

  Source: [ssl.h:2912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2912) · [LMX adapter: net.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34670) · [ssl.h:2922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2922) · [LMX adapter: net.lm2:34670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34670)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_69508b38a00b7247).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34725)

  Set up an SSL context for use

  **Result:** 0 if successful, or MBEDTLS_ERR_SSL_ALLOC_FAILED if
  memory allocation failed

  **Call shape [`mbedtls_ssl_setup`](../../docs/core_catalog/bindings/net.lm2#L34725):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_setup(input_ssl input_conf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Setup an SSL context

  note: No copy of the configuration context is made, it can be
  shared by many mbedtls_ssl_context structures.

  warning: The conf structure will be accessed during the session.
  It must not be modified or freed as long as the session
  is active.

  warning: This function must be called exactly once per context.
  Calling mbedtls_ssl_setup again is not supported, even
  if no session is active.

  warning: After setting up a client context, if certificate-based
  authentication is enabled, you should call
  mbedtls_ssl_set_hostname() to specifiy the expected
  name of the server. Without this, in most scenarios,
  the TLS connection is insecure. See
  #MBEDTLS_ERR_SSL_CERTIFICATE_VERIFICATION_WITHOUT_HOSTNAME
  for more information.

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.

  </details>

  **C implementation:** [ssl_tls.c:1384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1384)

  Source: [ssl_tls.c:1380](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1380) · [ssl.h:2062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2062) · [LMX adapter: net.lm2:34716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34716)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_00457f07f7cc4342).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`conf`, `ctx`, and `ssl` are respectively TLS configuration, cookie context, and connection. The corresponding free function releases their owned resources.

- [`net\tls\mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L35441)

  Free an SSL configuration context

  **Call shape [`mbedtls_ssl_config_free`](../../docs/core_catalog/bindings/net.lm2#L35441):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_free(input_conf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free mbedtls_ssl_config

  </details>

  **C implementation:** [ssl_tls.c:6156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-6156)

  Source: [ssl_tls.c:6153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-6153) · [ssl.h:5802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5802) · [LMX adapter: net.lm2:35436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_322be2c7778cc2f9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L35589)

  Free cookie context

  **Call shape [`mbedtls_ssl_cookie_free`](../../docs/core_catalog/bindings/net.lm2#L35589):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_free(input_ctx)
  ```

  **C implementation:** [ssl_cookie.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-85)

  Source: [ssl_cookie.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-87) · [LMX adapter: net.lm2:35583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35583) · [ssl_cookie.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-90) · [LMX adapter: net.lm2:35583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35583)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46d14b012a9b2b06).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L35572)

  Free referenced items in an SSL context and clear memory

  **Call shape [`mbedtls_ssl_free`](../../docs/core_catalog/bindings/net.lm2#L35572):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_free(input_ssl)
  ```

  <a id="worked-capi_144d5377e6f3d506"></a>
  **LMX example · `mbedtls_ssl_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\tls\mbedtls\mbedtls_ssl_free(ssl)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mbedtls_ssl_free`.

  <details>
  <summary>Details from the library documentation</summary>

  Free an SSL context

  </details>

  **C implementation:** [ssl_tls.c:5616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5616)

  Source: [ssl_tls.c:5613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5613) · [ssl.h:5596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5596) · [LMX adapter: net.lm2:35567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35567)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_144d5377e6f3d506).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`conf`, `ctx`, and `ssl` are caller-allocated configuration, cookie, and connection structures. Init prepares them for subsequent setup and use.

- [`net\tls\mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L35448)

  Initialize an SSL configuration context Just makes the context ready for mbedtls_ssl_config_defaults() or mbedtls_ssl_config_free().

  **Call shape [`mbedtls_ssl_config_init`](../../docs/core_catalog/bindings/net.lm2#L35448):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_config_init(input_conf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize mbedtls_ssl_config

  note: You need to call mbedtls_ssl_config_defaults() unless you
  manually set all of the relevant fields yourself.

  </details>

  **C implementation:** [ssl_tls.c:5691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5691)

  Source: [ssl_tls.c:5688](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5688) · [ssl.h:5772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5772) · [LMX adapter: net.lm2:35436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_35bc1a3d2b1a0f1a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L35596)

  Initialize cookie context

  **Call shape [`mbedtls_ssl_cookie_init`](../../docs/core_catalog/bindings/net.lm2#L35596):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cookie_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Cookies are formed of a 4-bytes timestamp (or serial number) and
  an HMAC of timestamp and client ID.

  </details>

  **C implementation:** [ssl_cookie.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-61)

  Source: [ssl_cookie.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cookie.c&lang=en#line-55) · [ssl_cookie.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cookie.h&lang=en#line-64) · [LMX adapter: net.lm2:35583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35583)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1320d2d257c02851).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L35578)

  Initialize an SSL context Just makes the context ready for mbedtls_ssl_setup() or mbedtls_ssl_free()

  **Call shape [`mbedtls_ssl_init`](../../docs/core_catalog/bindings/net.lm2#L35578):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_init(input_ssl)
  ```

  <a id="worked-capi_3b844e25a57e75b7"></a>
  **LMX example · `mbedtls_ssl_init`**

  Call `mbedtls_ssl_init` only after a settings change.

  ```lm2
  if: settingsChanged
      net\tls\mbedtls\mbedtls_ssl_init(ssl)
      settingsChanged := 0
  ```

  The next pass skips the call. Set the flag again when the settings change.

  <details>
  <summary>Details from the library documentation</summary>

  Initialize an SSL context

  </details>

  **C implementation:** [ssl_tls.c:1316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1316)

  Source: [ssl_tls.c:1313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1313) · [ssl.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2053) · [LMX adapter: net.lm2:35567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35567)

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

- [`net\tls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L35197)

  **Call shape [`mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`](../../docs/core_catalog/bindings/net.lm2#L35197):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen(input_info)
  ```

  <a id="worked-capi_c2247abdfd7ddbcf"></a>
  **LMX example · `mbedtls_ssl_ciphersuite_get_cipher_key_bitlen`**

  Compare the result of `mbedtls_ssl_ciphersuite_get_cipher_key_bitlen` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := net\tls\mbedtls\mbedtls_ssl_ciphersuite_get_cipher_key_bitlen(info)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **C implementation:** [ssl_ciphersuites.c:1903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ciphersuites.c&lang=en#line-1903)

  Source: [ssl_ciphersuites.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ciphersuites.h&lang=en#line-476) · [LMX adapter: net.lm2:35191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35191)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c2247abdfd7ddbcf).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L35461)

  Get the hostname that checked against the received server certificate. It is used to set the ServerName TLS extension, too, if that extension is enabled. (client-side only)

  **Result:** const pointer to the hostname value

  **Call shape [`mbedtls_ssl_get_hostname`](../../docs/core_catalog/bindings/net.lm2#L35461):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hostname(input_ssl)
  ```

  **Implementation in header:** [ssl.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4142) · [LMX adapter: net.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35453)

  Source: [ssl.h:4132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4132) · [LMX adapter: net.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35453) · [ssl.h:4142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4142) · [LMX adapter: net.lm2:35453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35453)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_614fe4d72c306c5e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34867)

  Retrieve SNI extension value for the current handshake. Available in `f_cert_cb` of `mbedtls_ssl_conf_cert_cb`(), this is the same value passed to `f_sni` callback of mbedtls_ssl_conf_sni() and may be used instead of mbedtls_ssl_conf_sni().

  **Result:** const pointer to SNI extension value.
  - value is valid only when called in `f_cert_cb`
  registered with `mbedtls_ssl_conf_cert_cb`().
  - value is NULL if SNI extension is not present.
  - value is not '\0'-terminated. Use `name_len` for len.
  - value must not be freed.

  **Call shape [`mbedtls_ssl_get_hs_sni`](../../docs/core_catalog/bindings/net.lm2#L34867):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_hs_sni(input_ssl input_name_len)
  ```

  **C implementation:** [ssl_tls.c:1926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1926)

  Source: [ssl.h:4149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4149) · [LMX adapter: net.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34853) · [ssl.h:4167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4167) · [LMX adapter: net.lm2:34853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34853)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7db9d97f32407e0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L35335)

  Return the peer certificate from the current connection.

  **Result:** The current peer certificate, if available.
  The returned certificate is owned by the SSL context and
  is valid only until the next call to the SSL API.
  `NULL` if no peer certificate is available. This might
  be because the chosen ciphersuite doesn't use CRTs
  (PSK-based ciphersuites, for example), or because
  #MBEDTLS_SSL_KEEP_PEER_CERTIFICATE has been disabled,
  allowing the stack to free the peer's CRT to save memory.

  **Call shape [`mbedtls_ssl_get_peer_cert`](../../docs/core_catalog/bindings/net.lm2#L35335):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cert(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: For one-time inspection of the peer's certificate during
  the handshake, consider registering an X.509 CRT verification
  callback through mbedtls_ssl_conf_verify() instead of calling
  this function. Using mbedtls_ssl_conf_verify() also comes at
  the benefit of allowing you to influence the verification
  process, for example by masking expected and tolerated
  verification failures.

  warning: You must not use the pointer returned by this function
  after any further call to the SSL API, including
  mbedtls_ssl_read() and mbedtls_ssl_write(); this is
  because the pointer might change during renegotiation,
  which happens transparently to the user.
  If you want to use the certificate across API calls,
  you must make a copy.

  </details>

  **C implementation:** [ssl_tls.c:3407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3407)

  Source: [ssl.h:4986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4986) · [LMX adapter: net.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35325) · [ssl.h:5016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5016) · [LMX adapter: net.lm2:35325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_759374ca3404d3ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34781)

  Get information about the use of the CID extension in the current connection.

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_get_peer_cid`](../../docs/core_catalog/bindings/net.lm2#L34781):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_peer_cid(input_ssl input_enabled input_peer_cid input_peer_cid_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NULL, too.

  note: This applies to the state of the CID negotiated in
  the last complete handshake. If a handshake is in
  progress, this function will attempt to complete
  the handshake first.

  note: If CID extensions have been exchanged but both client
  and server chose to use an empty CID, this function
  sets `*enabled` to #MBEDTLS_SSL_CID_DISABLED
  (the rationale for this is that the resulting
  communication is the same as if the CID extensions
  hadn't been used).

  </details>

  **C implementation:** [ssl_tls.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-162)

  Source: [ssl.h:2468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2468) · [LMX adapter: net.lm2:34763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34763) · [ssl.h:2505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2505) · [LMX adapter: net.lm2:34763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34763)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d25abd9b26373505).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L35359)

  Return the result of the certificate verification

  **Result:** `0` if the certificate verification was successful.
  \c -1u if the result is not available. This may happen
  e.g. if the handshake aborts early, or a verification
  callback returned a fatal error.
  A bitwise combination of `MBEDTLS_X509_BADCERT_XXX`
  and `MBEDTLS_X509_BADCRL_XXX` failure flags; see x509.h.

  **Call shape [`mbedtls_ssl_get_verify_result`](../../docs/core_catalog/bindings/net.lm2#L35359):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_verify_result(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SSL get accessors

  </details>

  **C implementation:** [ssl_tls.c:3162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3162)

  Source: [ssl_tls.c:3159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3159) · [ssl.h:4869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4869) · [LMX adapter: net.lm2:35350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35350)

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

- [`net\tls\mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33820)

  Set the certificate verification mode Default: NONE on server, REQUIRED on client

  **Call shape [`mbedtls_ssl_conf_authmode`](../../docs/core_catalog/bindings/net.lm2#L33820):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_authmode(input_conf input_authmode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: On client, MBEDTLS_SSL_VERIFY_REQUIRED is the recommended mode.
  With MBEDTLS_SSL_VERIFY_OPTIONAL, the user needs to call mbedtls_ssl_get_verify_result() at
  the right time(s), which may not be obvious, while REQUIRED always perform
  the verification as soon as possible. For example, REQUIRED was protecting
  against the "triple handshake" attack even before it was found.

  </details>

  **C implementation:** [ssl_tls.c:1669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1669)

  Source: [ssl.h:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2145) · [LMX adapter: net.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33809) · [ssl.h:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2171) · [LMX adapter: net.lm2:33809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33809)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b6825a8d9244aae).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L34050)

  Set the certificate selection callback (server-side only).

  **Call shape [`mbedtls_ssl_conf_cert_cb`](../../docs/core_catalog/bindings/net.lm2#L34050):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_cb(input_conf input_f_cert_cb)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If set, the callback is always called for each handshake,
  after `ClientHello` processing has finished.

  </details>

  **Implementation in header:** [ssl.h:2680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2680) · [LMX adapter: net.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34042)

  Source: [ssl.h:2670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2670) · [LMX adapter: net.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34042) · [ssl.h:2680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2680) · [LMX adapter: net.lm2:34042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34042)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8770af14e4ebc429).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L34192)

  Set the X.509 security profile used for verification

  **Call shape [`mbedtls_ssl_conf_cert_profile`](../../docs/core_catalog/bindings/net.lm2#L34192):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_profile(input_conf input_profile)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The restrictions are enforced for all certificates in the
  chain. However, signatures in the handshake are not covered
  by this setting but by `mbedtls_ssl_conf_sig_hashes`().

  </details>

  **C implementation:** [ssl_tls.c:1832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1832)

  Source: [ssl.h:3592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3592) · [LMX adapter: net.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34185) · [ssl.h:3602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3602) · [LMX adapter: net.lm2:34185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2a830d4dc1a740bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L33618)

  Whether to send a list of acceptable CAs in CertificateRequest messages. (Default: do send)

  **Call shape [`mbedtls_ssl_conf_cert_req_ca_list`](../../docs/core_catalog/bindings/net.lm2#L33618):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_cert_req_ca_list(input_conf input_cert_req_ca_list)
  ```

  **C implementation:** [ssl_tls.c:3011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3011)

  Source: [ssl.h:4554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4554) · [LMX adapter: net.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33611) · [ssl.h:4563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4563) · [LMX adapter: net.lm2:33611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33611)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cc996aa48e9e86b8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34296)

  Set own certificate chain and private key

  **Result:** 0 on success or MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Call shape [`mbedtls_ssl_conf_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34296):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_own_cert(input_conf input_own_cert input_pk_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: own_cert should contain in order from the bottom up your
  certificate chain. The top certificate (self-signed)
  can be omitted.

  note: On server, this function can be called multiple times to
  provision more than one cert/key pair (eg one ECDSA, one
  RSA with SHA-256, one RSA with SHA-1). An adequate
  certificate will be selected according to the client's
  advertised capabilities. In case multiple certificates are
  adequate, preference is given to the one set by the first
  call to this function, then second, etc.

  note: On client, only the first call has any effect. That is,
  only one client certificate can be provisioned. The
  server's preferences in its CertificateRequest message will
  be ignored and our only cert will be sent regardless of
  whether it matches those preferences - the server can then
  decide what it wants to do with it.

  note: The provided `pk_key` needs to match the public key in the
  first certificate in `own_cert`, or all handshakes using
  that certificate will fail. It is your responsibility
  to ensure that; this function will not perform any check.
  You may use mbedtls_pk_check_pair() in order to perform
  this check yourself, but be aware that this function can
  be computationally expensive on some key types.

  </details>

  **C implementation:** [ssl_tls.c:1887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1887)

  Source: [ssl.h:3697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3697) · [LMX adapter: net.lm2:34285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34285) · [ssl.h:3733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3733) · [LMX adapter: net.lm2:34285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d7a6fe34ea72de88).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33765)

  Configure pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE if no more PSKs
  can be configured. In this case, the old PSK(s) remain intact.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_conf_psk`](../../docs/core_catalog/bindings/net.lm2#L33765):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk(input_conf input_psk input_psk_len input_psk_identity input_psk_identity_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Only one PSK can be registered, through either
  mbedtls_ssl_conf_psk() or mbedtls_ssl_conf_psk_opaque().
  If you attempt to register more than one PSK, this function
  fails, though this may change in future versions, which
  may add support for multiple PSKs.

  note: This is mainly useful for clients. Servers will usually
  want to use `mbedtls_ssl_conf_psk_cb`() instead.

  note: A PSK set by `mbedtls_ssl_set_hs_psk`() in the PSK callback
  takes precedence over a PSK configured by this function.

  note: The PSK and its identity are copied internally and
  hence need not be preserved by the caller for the lifetime
  of the SSL configuration.

  </details>

  **C implementation:** [ssl_tls.c:2196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2196)

  Source: [ssl.h:3739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3739) · [LMX adapter: net.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33749) · [ssl.h:3771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3771) · [LMX adapter: net.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33749)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_22dd9c17076d8f0b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L34008)

  Set the PSK callback (server-side only).

  **Call shape [`mbedtls_ssl_conf_psk_cb`](../../docs/core_catalog/bindings/net.lm2#L34008):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_cb(input_conf input_f_psk input_p_psk)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If set, the PSK callback is called for each
  handshake where a PSK-based ciphersuite was negotiated.
  The caller provides the identity received and wants to
  receive the actual PSK data and length.

  The callback has the following parameters:
  - `void*`: The opaque pointer `p_psk.`
  - `mbedtls_ssl_context*`: The SSL context to which
  the operation applies.
  - `const` unsigned char*: The PSK identity
  selected by the client.
  - `size_t`: The length of the PSK identity
  selected by the client.

  If a valid PSK identity is found, the callback should use
  mbedtls_ssl_set_hs_psk() or
  mbedtls_ssl_set_hs_psk_opaque()
  on the SSL context to set the correct PSK and return `0.`
  Any other return value will result in a denied PSK identity.

  mbedtls_ssl_conf_psk() or
  mbedtls_ssl_conf_psk_opaque()).
  This means that if you set a PSK callback using this
  function, you don't need to set a PSK using
  mbedtls_ssl_conf_psk() or
  mbedtls_ssl_conf_psk_opaque()).

  note: A dynamic PSK (i.e. set by the PSK callback) takes
  precedence over a static PSK (i.e. set by

  </details>

  **C implementation:** [ssl_tls.c:2362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2362)

  Source: [ssl.h:3864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3864) · [LMX adapter: net.lm2:33998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33998) · [ssl.h:3902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3902) · [LMX adapter: net.lm2:33998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33998)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_cf25b9a938aa3ce6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34093)

  Configure one or more opaque pre-shared keys (PSKs) and their identities to be used in PSK-based ciphersuites.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE if no more PSKs
  can be configured. In this case, the old PSK(s) remain intact.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_conf_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34093):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_psk_opaque(input_conf input_psk input_psk_identity input_psk_identity_len)
  ```

  <a id="worked-capi_86cda8e0f50add2e"></a>
  **LMX example · `mbedtls_ssl_conf_psk_opaque`**

  Check whether `mbedtls_ssl_conf_psk_opaque` succeeded.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_conf_psk_opaque(conf psk psk_identity psk_identity_len)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Only one PSK can be registered, through either
  mbedtls_ssl_conf_psk() or mbedtls_ssl_conf_psk_opaque().
  If you attempt to register more than one PSK, this function
  fails, though this may change in future versions, which
  may add support for multiple PSKs.

  note: This is mainly useful for clients. Servers will usually
  want to use `mbedtls_ssl_conf_psk_cb`() instead.

  note: An opaque PSK set by `mbedtls_ssl_set_hs_psk_opaque`() in
  the PSK callback takes precedence over an opaque PSK
  configured by this function.

  note: The PSK identity hint is copied internally and hence need
  not be preserved by the caller for the lifetime of the
  SSL configuration.

  </details>

  **C implementation:** [ssl_tls.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2319)

  Source: [ssl.h:3776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3776) · [LMX adapter: net.lm2:34076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34076) · [ssl.h:3813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3813) · [LMX adapter: net.lm2:34076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34076)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_86cda8e0f50add2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L34022)

  Set server side ServerName TLS extension callback (optional, server-side only).

  **Call shape [`mbedtls_ssl_conf_sni`](../../docs/core_catalog/bindings/net.lm2#L34022):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_sni(input_conf input_f_sni input_p_sni)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If set, the ServerName callback is called whenever the
  server receives a ServerName TLS extension from the client
  during a handshake. The ServerName callback has the
  following parameters: (void *parameter, mbedtls_ssl_context *ssl,
  const unsigned char *hostname, size_t len).

  If a suitable
  certificate is found, the callback must set the
  certificate(s) and key(s) to use with \c
  mbedtls_ssl_set_hs_own_cert() (can be called repeatedly),
  and may optionally adjust the CA and associated CRL with \c
  mbedtls_ssl_set_hs_ca_chain() as well as the client
  authentication mode with `mbedtls_ssl_set_hs_authmode`(),
  then must return 0. If no matching name is found, the
  callback may return non-zero to abort the handshake.

  </details>

  **C implementation:** [ssl_tls.c:2884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2884)

  Source: [ssl.h:4232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4232) · [LMX adapter: net.lm2:34013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34013) · [ssl.h:4254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4254) · [LMX adapter: net.lm2:34013](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34013)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_191de635002098c2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33687)

  Set the supported key exchange modes for TLS 1.3 connections.

  **Call shape [`mbedtls_ssl_conf_tls13_key_exchange_modes`](../../docs/core_catalog/bindings/net.lm2#L33687):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_key_exchange_modes(input_conf input_kex_modes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  In contrast to TLS 1.2, the ciphersuite concept in TLS 1.3 does not
  include the choice of key exchange mechanism. It is therefore not
  covered by the API mbedtls_ssl_conf_ciphersuites(). See the
  documentation of mbedtls_ssl_conf_ciphersuites() for more
  information on the ciphersuite concept in TLS 1.2 and TLS 1.3.

  The present function is specific to TLS 1.3 and allows users to
  configure the set of supported key exchange mechanisms in TLS 1.3.

  note: If a PSK-based key exchange mode shall be supported, applications
  must also use the APIs mbedtls_ssl_conf_psk() or
  mbedtls_ssl_conf_psk_cb() or mbedtls_ssl_conf_psk_opaque()
  to configure the PSKs to be used.

  note: If a pure-ephemeral key exchange mode shall be supported,
  server-side applications must also provide a certificate via
  mbedtls_ssl_conf_own_cert().

  </details>

  **C implementation:** [ssl_tls.c:1807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1807)

  Source: [ssl.h:3506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3506) · [LMX adapter: net.lm2:33672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33672) · [ssl.h:3548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3548) · [LMX adapter: net.lm2:33672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33672)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_521d96346ac7d9fd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L34037)

  Set the verification callback (Optional).

  **Call shape [`mbedtls_ssl_conf_verify`](../../docs/core_catalog/bindings/net.lm2#L34037):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_verify(input_conf input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If set, the provided verify callback is called for each
  certificate in the peer's CRT chain, including the trusted
  root. For more information, please see the documentation of
  mbedtls_x509_crt_verify().

  note: For per context callbacks and contexts, please use
  mbedtls_ssl_set_verify() instead.

  </details>

  **C implementation:** [ssl_tls.c:1675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1675)

  Source: [ssl.h:2235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2235) · [LMX adapter: net.lm2:34027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34027) · [ssl.h:2250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2250) · [LMX adapter: net.lm2:34027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34027)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4b40080bc0605811).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34987)

  TLS-Exporter to derive shared symmetric keys between server and client.

  **Result:** 0 on success.
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA if the handshake is not yet completed.
  An SSL-specific error on failure.

  **Call shape [`mbedtls_ssl_export_keying_material`](../../docs/core_catalog/bindings/net.lm2#L34987):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_export_keying_material(input_ssl input_out input_key_len input_label input_label_len input_context input_context_len input_use_context)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: TLS 1.2 makes a distinction between a 0-length context and no context.
  This is why the use_context argument exists. TLS 1.3 does not make
  this distinction. If use_context is 0 and TLS 1.3 is used, context and
  context_len are ignored and a 0-length context is used.

  </details>

  **C implementation:** [ssl_tls.c:10190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-10190)

  Source: [ssl.h:5855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5855) · [LMX adapter: net.lm2:34964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34964) · [ssl.h:5877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5877) · [LMX adapter: net.lm2:34964](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34964)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51321357f28e9167).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `ssl`, `hostname`, `authmode`, `own_cert`, `pk_key` | Settings apply to one connection or its current handshake: hostname supplies the peer name, authmode verification mode, and own_cert/pk_key the certificate/key pair. |
| `psk`, `psk_len` | Set_hs_psk takes psk_len secret bytes; set_hs_psk_opaque takes a PSA key ID as psk. |
| `f_export_keys`, `p_export_keys`, `f_vrfy`, `p_vrfy` | Key-export and verification callbacks receive their respective user-state pointers. |

- [`net\tls\mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34818)

  Configure a key export callback. (Default: none.)

  **Call shape [`mbedtls_ssl_set_export_keys_cb`](../../docs/core_catalog/bindings/net.lm2#L34818):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_export_keys_cb(input_ssl input_f_export_keys input_p_export_keys)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This API can be used for two purposes:
  - Debugging: Use this API to e.g. generate an NSSKeylog
  file and use it to inspect encrypted traffic in tools
  such as Wireshark.
  - Application-specific export: Use this API to implement
  key exporters, e.g. for EAP-TLS or DTLS-SRTP.

  </details>

  **C implementation:** [ssl_tls.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3112)

  Source: [ssl.h:2827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2827) · [LMX adapter: net.lm2:34809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34809) · [ssl.h:2845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2845) · [LMX adapter: net.lm2:34809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34809)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bb1d0c75f781b9a2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L34451)

  Set or reset the hostname to check against the received peer certificate. On a client, this also sets the ServerName TLS extension, if that extension is enabled. On a TLS 1.3 client, this also sets the server name in the session resumption ticket, if that feature is enabled.

  **Result:** 0 if successful, #MBEDTLS_ERR_SSL_ALLOC_FAILED on
  allocation failure, #MBEDTLS_ERR_SSL_BAD_INPUT_DATA on
  too long input hostname.

  Hostname set to the one provided on success (cleared
  when NULL). On allocation failure hostname is cleared.
  On too long input failure, old hostname is unchanged.

  **Call shape [`mbedtls_ssl_set_hostname`](../../docs/core_catalog/bindings/net.lm2#L34451):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hostname(input_ssl input_hostname)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Maximum hostname length #MBEDTLS_SSL_MAX_HOST_NAME_LEN.

  note: If the hostname is `NULL` on a client, then the server
  is not authenticated: it only needs to have a valid
  certificate, not a certificate matching its name.
  Therefore you should always call this function on a client,
  unless the connection is set up to only allow
  pre-shared keys, or in scenarios where server
  impersonation is not a concern. See the documentation of
  #MBEDTLS_ERR_SSL_CERTIFICATE_VERIFICATION_WITHOUT_HOSTNAME
  for more details.

  </details>

  **C implementation:** [ssl_tls.c:2839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2839)

  Source: [ssl.h:4099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4099) · [LMX adapter: net.lm2:34438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34438) · [ssl.h:4130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4130) · [LMX adapter: net.lm2:34438](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef3fc7f8e0868f6a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L34585)

  Set authmode for the current handshake.

  **Call shape [`mbedtls_ssl_set_hs_authmode`](../../docs/core_catalog/bindings/net.lm2#L34585):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_authmode(input_ssl input_authmode)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Same as `mbedtls_ssl_conf_authmode`() but for use within
  the SNI callback or the certificate selection callback.

  </details>

  **C implementation:** [ssl_tls.c:1957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1957)

  Source: [ssl.h:4219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4219) · [LMX adapter: net.lm2:34578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34578) · [ssl.h:4229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4229) · [LMX adapter: net.lm2:34578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34578)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d4dce6d4da36ff3e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34834)

  Set own certificate and key for the current handshake

  **Result:** 0 on success or MBEDTLS_ERR_SSL_ALLOC_FAILED

  **Call shape [`mbedtls_ssl_set_hs_own_cert`](../../docs/core_catalog/bindings/net.lm2#L34834):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_own_cert(input_ssl input_own_cert input_pk_key)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Same as `mbedtls_ssl_conf_own_cert`() but for use within
  the SNI callback or the certificate selection callback.

  note: Passing null `own_cert` clears the certificate list for
  the current handshake.

  </details>

  **C implementation:** [ssl_tls.c:1933](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1933)

  Source: [ssl.h:4170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4170) · [LMX adapter: net.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34823) · [ssl.h:4185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4185) · [LMX adapter: net.lm2:34823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34823)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_07c08b398ed5ed70).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L34558)

  Set the pre-shared Key (PSK) for the current handshake.

  **Result:** `0` if successful.
  An `MBEDTLS_ERR_SSL_XXX` error code on failure.

  **Call shape [`mbedtls_ssl_set_hs_psk`](../../docs/core_catalog/bindings/net.lm2#L34558):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk(input_ssl input_psk input_psk_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This should only be called inside the PSK callback,
  i.e. the function passed to `mbedtls_ssl_conf_psk_cb`().

  note: A PSK set by this function takes precedence over a PSK
  configured by `mbedtls_ssl_conf_psk`().

  </details>

  **C implementation:** [ssl_tls.c:2255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2255)

  Source: [ssl.h:3819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3819) · [LMX adapter: net.lm2:34547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34547) · [ssl.h:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3835) · [LMX adapter: net.lm2:34547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34547)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7c703521245ac206).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34640)

  Set an opaque pre-shared Key (PSK) for the current handshake.

  **Result:** `0` if successful.
  An `MBEDTLS_ERR_SSL_XXX` error code on failure.

  **Call shape [`mbedtls_ssl_set_hs_psk_opaque`](../../docs/core_catalog/bindings/net.lm2#L34640):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_hs_psk_opaque(input_ssl input_psk)
  ```

  <a id="worked-capi_fd684eab918b6822"></a>
  **LMX example · `mbedtls_ssl_set_hs_psk_opaque`**

  Check whether `mbedtls_ssl_set_hs_psk_opaque` succeeded.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_set_hs_psk_opaque(ssl psk)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  note: This should only be called inside the PSK callback,
  i.e. the function passed to `mbedtls_ssl_conf_psk_cb`().

  note: An opaque PSK set by this function takes precedence over an
  opaque PSK configured by `mbedtls_ssl_conf_psk_opaque`().

  </details>

  **C implementation:** [ssl_tls.c:2347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2347)

  Source: [ssl.h:3839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3839) · [LMX adapter: net.lm2:34629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34629) · [ssl.h:3859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3859) · [LMX adapter: net.lm2:34629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34629)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_fd684eab918b6822).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L34624)

  Set a connection-specific verification callback (optional).

  **Call shape [`mbedtls_ssl_set_verify`](../../docs/core_catalog/bindings/net.lm2#L34624):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_verify(input_ssl input_f_vrfy input_p_vrfy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If set, the provided verify callback is called for each
  certificate in the peer's CRT chain, including the trusted
  root. For more information, please see the documentation of
  mbedtls_x509_crt_verify().

  note: This call is analogous to mbedtls_ssl_conf_verify() but
  binds the verification callback and context to an SSL context
  as opposed to an SSL configuration.
  If mbedtls_ssl_conf_verify() and mbedtls_ssl_set_verify()
  are both used, mbedtls_ssl_set_verify() takes precedence.

  </details>

  **C implementation:** [ssl_tls.c:1965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1965)

  Source: [ssl.h:2555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2555) · [LMX adapter: net.lm2:34614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34614) · [ssl.h:2573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2573) · [LMX adapter: net.lm2:34614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34614)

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

- [`net\tls\mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L34421)

  Set retransmit timeout values for the DTLS handshake. (DTLS only, no effect on TLS.)

  **Call shape [`mbedtls_ssl_conf_handshake_timeout`](../../docs/core_catalog/bindings/net.lm2#L34421):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_handshake_timeout(input_conf input_min input_max)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Default values are from RFC 6347 section 4.2.4.1.

  note: The 'min' value should typically be slightly above the
  expected round-trip time to your peer, plus whatever time
  it takes for the peer to process the message. For example,
  if your RTT is about 600ms and you peer needs up to 1s to
  do the cryptographic operations in the handshake, then you
  should set 'min' slightly above 1600. Lower values of 'min'
  might cause spurious resends which waste network resources,
  while larger value of 'min' will increase overall latency
  on unreliable network links.

  note: The more unreliable your network connection is, the larger
  your max / min ratio needs to be in order to achieve
  reliable handshakes.

  note: Messages are retransmitted up to log2(ceil(max/min)) times.
  For example, if min = 1s and max = 5s, the retransmit plan
  goes: send ... 1s -> resend ... 2s -> resend ... 4s ->
  resend ... 5s -> give up and return a timeout error.

  </details>

  **C implementation:** [ssl_tls.c:1661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1661)

  Source: [ssl.h:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3225) · [LMX adapter: net.lm2:34413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34413) · [ssl.h:3256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3256) · [LMX adapter: net.lm2:34413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34413)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5cce765a69ec5b16).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33805)

  Prevent or allow legacy renegotiation. (Default: MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION)

  **Call shape [`mbedtls_ssl_conf_legacy_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33805):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_legacy_renegotiation(input_conf input_allow_legacy)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MBEDTLS_SSL_LEGACY_NO_RENEGOTIATION allows connections to
  be established even if the peer does not support
  secure renegotiation, but does not allow renegotiation
  to take place if not secure.
  (Interoperable and secure option)

  MBEDTLS_SSL_LEGACY_ALLOW_RENEGOTIATION allows renegotiations
  with non-upgraded peers. Allowing legacy renegotiation
  makes the connection vulnerable to specific man in the
  middle attacks. (See RFC 5746)
  (Most interoperable and least secure option)

  MBEDTLS_SSL_LEGACY_BREAK_HANDSHAKE breaks off connections
  if peer does not support secure renegotiation. Results
  in interoperability issues with non-upgraded peers
  that do not support renegotiation altogether.
  (Most secure option, interoperability issues)

  </details>

  **C implementation:** [ssl_tls.c:3046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3046)

  Source: [ssl.h:4714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4714) · [LMX adapter: net.lm2:33797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33797) · [ssl.h:4741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4741) · [LMX adapter: net.lm2:33797](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33797)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_557c9f02c85d8a28).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33889)

  Enable / Disable renegotiation support for connection when initiated by peer (Default: MBEDTLS_SSL_RENEGOTIATION_DISABLED)

  **Call shape [`mbedtls_ssl_conf_renegotiation`](../../docs/core_catalog/bindings/net.lm2#L33889):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation(input_conf input_renegotiation)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: It is recommended to always disable renegotiation unless you
  know you need it and you know what you're doing. In the
  past, there have been several issues associated with
  renegotiation or a poor understanding of its properties.

  note: Server-side, enabling renegotiation also makes the server
  susceptible to a resource DoS by a malicious client.

  </details>

  **C implementation:** [ssl_tls.c:3052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3052)

  Source: [ssl.h:4694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4694) · [LMX adapter: net.lm2:33880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33880) · [ssl.h:4711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4711) · [LMX adapter: net.lm2:33880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33880)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_46fe76af87eaed95).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33863)

  Enforce renegotiation requests. (Default: enforced, max_records = 16)

  **Call shape [`mbedtls_ssl_conf_renegotiation_enforced`](../../docs/core_catalog/bindings/net.lm2#L33863):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_enforced(input_conf input_max_records)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  When we request a renegotiation, the peer can comply or
  ignore the request. This function allows us to decide
  whether to enforce our renegotiation requests by closing
  the connection if the peer doesn't comply.

  However, records could already be in transit from the peer
  when the request is emitted. In order to increase
  reliability, we can accept a number of records before the
  expected handshake records.

  The optimal value is highly dependent on the specific usage
  scenario.

  note: With DTLS and server-initiated renegotiation, the
  HelloRequest is retransmitted every time mbedtls_ssl_read() times
  out or receives Application Data, until:
  - max_records records have beens seen, if it is >= 0, or
  - the number of retransmits that would happen during an
  actual handshake has been reached.
  Please remember the request might be lost a few times
  if you consider setting max_records to a really low value.

  warning: On client, the grace period can only happen during
  mbedtls_ssl_read(), as opposed to mbedtls_ssl_write() and mbedtls_ssl_renegotiate()
  which always behave as if max_record was 0. The reason is,
  if we receive application data from the server, we need a
  place to write it, which only happens during mbedtls_ssl_read().

  </details>

  **C implementation:** [ssl_tls.c:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3057)

  Source: [ssl.h:4744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4744) · [LMX adapter: net.lm2:33855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33855) · [ssl.h:4781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4781) · [LMX adapter: net.lm2:33855](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33855)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_45c988ea5d84160b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33724)

  Set record counter threshold for periodic renegotiation. (Default: 2^48 - 1)

  **Call shape [`mbedtls_ssl_conf_renegotiation_period`](../../docs/core_catalog/bindings/net.lm2#L33724):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_renegotiation_period(input_conf input_period)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Renegotiation is automatically triggered when a record
  counter (outgoing or incoming) crosses the defined
  threshold. The default value is meant to prevent the
  connection from being closed when the counter is about to
  reached its maximal value (it is not allowed to wrap).

  Lower values can be used to enforce policies such as "keys
  must be refreshed every N packets with cipher X".

  The renegotiation period can be disabled by setting
  conf->disable_renegotiation to
  MBEDTLS_SSL_RENEGOTIATION_DISABLED.

  note: When the configured transport is
  MBEDTLS_SSL_TRANSPORT_DATAGRAM the maximum renegotiation
  period is 2^48 - 1, and for MBEDTLS_SSL_TRANSPORT_STREAM,
  the maximum renegotiation period is 2^64 - 1.

  </details>

  **C implementation:** [ssl_tls.c:3062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3062)

  Source: [ssl.h:4783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4783) · [LMX adapter: net.lm2:33717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33717) · [ssl.h:4808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4808) · [LMX adapter: net.lm2:33717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33717)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_4e0fca0091589b19).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L33541)

  Get the negotiated DTLS-SRTP information: Protection profile and MKI value.

  **Call shape [`mbedtls_ssl_get_dtls_srtp_negotiation_result`](../../docs/core_catalog/bindings/net.lm2#L33541):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_dtls_srtp_negotiation_result(input_ssl input_dtls_srtp_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: This function must be called after the handshake is
  completed. The value returned by this function must
  not be trusted or acted upon before the handshake completes.

  </details>

  **C implementation:** [ssl_tls.c:2983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-2983)

  Source: [ssl.h:4404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4404) · [LMX adapter: net.lm2:33531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33531) · [ssl.h:4422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4422) · [LMX adapter: net.lm2:33531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9ccc437a7b7e35df).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L35508)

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

  **Call shape [`mbedtls_ssl_handshake`](../../docs/core_catalog/bindings/net.lm2#L35508):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  0,
  #MBEDTLS_ERR_SSL_WANT_READ,
  #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS or
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS or
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET or
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA,
  you must stop using the SSL context for reading or writing,
  and either free it or call `mbedtls_ssl_session_reset`()
  on it before re-using it for a new connection; the current
  connection must be closed.

  Perform the SSL handshake

  warning: If this function returns something other than
  note: If DTLS is in use, then you may choose to handle
  #MBEDTLS_ERR_SSL_HELLO_VERIFY_REQUIRED specially for logging
  purposes, as it is an expected return value rather than an
  actual error, but you still need to reset/free the context.

  note: Remarks regarding event-driven DTLS:
  If the function returns #MBEDTLS_ERR_SSL_WANT_READ, no datagram
  from the underlying transport layer is currently being processed,
  and it is safe to idle until the timer or the underlying transport
  signal a new event. This is not true for a successful handshake,
  in which case the datagram of the underlying transport that is
  currently being processed might or might not contain further
  DTLS records.

  note: If #MBEDTLS_USE_PSA_CRYPTO is enabled, the PSA crypto
  subsystem must have been initialized by calling
  psa_crypto_init() before calling this function.
  Otherwise, the handshake may call psa_crypto_init()
  if a negotiation involving TLS 1.3 takes place (this may
  be the case even if TLS 1.3 is offered but eventually
  not selected).

  note: In TLS, reception of fragmented handshake messages is
  supported with some limitations (those limitations do
  not apply to DTLS, where defragmentation is fully
  supported):
  - The first fragment of a handshake message must be
  at least 4 bytes long.
  - Non-handshake records must not be interleaved between
  the fragments of a handshake message. (This is permitted
  in TLS 1.2 but not in TLS 1.3, but Mbed TLS rejects it
  even in TLS 1.2.)

  </details>

  **C implementation:** [ssl_tls.c:4677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4677)

  Source: [ssl_tls.c:4674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4674) · [ssl.h:5051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5051) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f26d693f39a2ab5d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L35515)

  Perform a single step of the SSL handshake

  **Result:** See mbedtls_ssl_handshake().

  **Call shape [`mbedtls_ssl_handshake_step`](../../docs/core_catalog/bindings/net.lm2#L35515):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_handshake_step(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The state of the context (ssl->state) will be at
  the next state after this function returns `0.` Do not
  call this function if mbedtls_ssl_is_handshake_over()
  returns `1.`

  warning: Whilst in the past you may have used direct access to the
  context state (ssl->state) in order to ascertain when to
  stop calling this function and although you can still do
  so with something like ssl->MBEDTLS_PRIVATE(state) or by
  defining MBEDTLS_ALLOW_PRIVATE_ACCESS, this is now
  considered deprecated and could be broken in any future
  release. If you still find you have good reason for such
  direct access, then please do contact the team to explain
  this (raise an issue or post to the mailing list), so that
  we can add a solution to your problem that will be
  guaranteed to work in the future.

  warning: If this function returns something other than `0`,
  #MBEDTLS_ERR_SSL_WANT_READ, #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS or
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET or
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA, you must stop using
  the SSL context for reading or writing, and either free it
  or call `mbedtls_ssl_session_reset`() on it before
  re-using it for a new connection; the current connection
  must be closed.

  </details>

  **C implementation:** [ssl_tls.c:4588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4588)

  Source: [ssl.h:5151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5151) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465) · [ssl.h:5186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5186) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9b59fe02771060d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L35524)

  After calling mbedtls_ssl_handshake() to start the SSL handshake you can call this function to check whether the handshake is over for a given SSL context. This function should be also used to determine when to stop calling mbedtls_handshake_step() for that context.

  **Result:** `1` if handshake is over, `0` if it is still ongoing.

  **Call shape [`mbedtls_ssl_is_handshake_over`](../../docs/core_catalog/bindings/net.lm2#L35524):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_is_handshake_over(input_ssl)
  ```

  <a id="worked-capi_5287956b5db49442"></a>
  **LMX example · `mbedtls_ssl_is_handshake_over`**

  Record the answer from `mbedtls_ssl_is_handshake_over` and count true results.

  ```lm2
  int: matches := 0, flag := net\tls\mbedtls\mbedtls_ssl_is_handshake_over(ssl)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  **Implementation in header:** [ssl.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5146) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  Source: [ssl.h:5135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5135) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465) · [ssl.h:5146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5146) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5287956b5db49442).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L35533)

  Initiate an SSL renegotiation on the running connection. Client: perform the renegotiation right now. Server: request renegotiation, which will be performed during the next call to mbedtls_ssl_read() if honored by client.

  **Result:** 0 if successful, or any mbedtls_ssl_handshake() return
  value except #MBEDTLS_ERR_SSL_CLIENT_RECONNECT that can't
  happen during a renegotiation.

  **Call shape [`mbedtls_ssl_renegotiate`](../../docs/core_catalog/bindings/net.lm2#L35533):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_renegotiate(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Renegotiate current connection on client,
  or request renegotiation on server

  warning: If this function returns something other than `0`,
  #MBEDTLS_ERR_SSL_WANT_READ, #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS or
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS, you must stop using
  the SSL context for reading or writing, and either free it
  or call `mbedtls_ssl_session_reset`() on it before
  re-using it for a new connection; the current connection
  must be closed.

  </details>

  **C implementation:** [ssl_tls.c:4788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4788)

  Source: [ssl_tls.c:4784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4784) · [ssl.h:5189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5189) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bd50ad5e9fb2bb40).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

<a id="purpose-sessions"></a>
## Sessions and resumption

Saved session data supports permitted resumption of a protected connection.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`cache`, `ctx`, and `session` are the session cache, ticket context, and saved session to release, respectively.

- [`net\tls\mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L35403)

  Free referenced items in a cache context and clear memory

  **Call shape [`mbedtls_ssl_cache_free`](../../docs/core_catalog/bindings/net.lm2#L35403):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_free(input_cache)
  ```

  <a id="worked-capi_795ffe3e44f5d086"></a>
  **LMX example · `mbedtls_ssl_cache_free`**

  Finish using the resource once, even when control reaches this code repeatedly.

  ```lm2
  if: releasePending
      net\tls\mbedtls\mbedtls_ssl_cache_free(cache)
      releasePending := 0
  ```

  The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mbedtls_ssl_cache_free`.

  **C implementation:** [ssl_cache.c:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-390)

  Source: [ssl_cache.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-176) · [LMX adapter: net.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35398) · [ssl_cache.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-181) · [LMX adapter: net.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_795ffe3e44f5d086).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L35606)

  Free referenced items in an SSL session including the peer certificate and clear memory

  **Call shape [`mbedtls_ssl_session_free`](../../docs/core_catalog/bindings/net.lm2#L35606):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_free(input_session)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: A session object can be freed even if the SSL context
  that was used to retrieve the session is still in use.

  </details>

  **C implementation:** [ssl_tls.c:5011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-5011)

  Source: [ssl.h:5816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5816) · [LMX adapter: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35601) · [ssl.h:5825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5825) · [LMX adapter: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35601)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_51219455e6be4ce9).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L35622)

  Free a context's content and zeroize it.

  **Call shape [`mbedtls_ssl_ticket_free`](../../docs/core_catalog/bindings/net.lm2#L35622):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_free(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Free context

  </details>

  **C implementation:** [ssl_ticket.c:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-535)

  Source: [ssl_ticket.c:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-532) · [ssl_ticket.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=en#line-188) · [LMX adapter: net.lm2:35617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ade087c28481a06).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `cache`, `data`, `session_id`, `session_id_len` | cache/data selects the cache; cache_get looks up session_id of session_id_len bytes. Get_timeout returns cache lifetime in seconds. |
| `ssl`, `session`, `ticket_creation_time` | Get_session copies connection ssl’s session into session; cache_get also fills session. Other queries read it; ticket_creation_time receives ticket creation time in milliseconds. |

- [`net\tls\mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L33526)

  Cache get callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** `0` on success.
  #MBEDTLS_ERR_SSL_CACHE_ENTRY_NOT_FOUND if there is
  no cache entry with specified session ID found, or
  any other negative error code for other failures.

  **Call shape [`mbedtls_ssl_cache_get`](../../docs/core_catalog/bindings/net.lm2#L33526):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get(input_data input_session_id input_session_id_len input_session)
  ```

  **C implementation:** [ssl_cache.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-74)

  Source: [ssl_cache.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-83) · [LMX adapter: net.lm2:33511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33511) · [ssl_cache.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-99) · [LMX adapter: net.lm2:33511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3b801434d69547ce).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L35394)

  Get the cache timeout

  **Result:** cache entry timeout in seconds

  **Call shape [`mbedtls_ssl_cache_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L35394):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_get_timeout(input_cache)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A timeout of 0 indicates no timeout.

  </details>

  **Implementation in header:** [ssl_cache.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-161) · [LMX adapter: net.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35387)

  Source: [ssl_cache.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-152) · [LMX adapter: net.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35387) · [ssl_cache.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-161) · [LMX adapter: net.lm2:35387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ed315a64c0c37275).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L33559)

  Export a session in order to resume it later.

  **Result:** `0` if successful. In this case, `session` can be used for
  session resumption by passing it to mbedtls_ssl_set_session(),
  and serialized for storage via mbedtls_ssl_session_save().
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_get_session`](../../docs/core_catalog/bindings/net.lm2#L33559):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_session(input_ssl input_session)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function can handle a variety of mechanisms for session
  resumption: For TLS 1.2, both session ID-based resumption and
  ticket-based resumption will be considered. For TLS 1.3,
  sessions equate to tickets, and if session tickets are
  enabled (see #MBEDTLS_SSL_SESSION_TICKETS configuration
  option), this function exports the last received ticket and
  the exported session may be used to resume the TLS 1.3
  session. If session tickets are disabled, exported sessions
  cannot be used to resume a TLS 1.3 session.

  sa: mbedtls_ssl_set_session()
  sa: mbedtls_ssl_session_save()

  </details>

  **C implementation:** [ssl_tls.c:3422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3422)

  Source: [ssl.h:5020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5020) · [LMX adapter: net.lm2:33546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33546) · [ssl.h:5047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5047) · [LMX adapter: net.lm2:33546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_16a88148c20e61af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L35371)

  Get the ciphersuite-id.

  **Result:** int represetation for ciphersuite.

  **Call shape [`mbedtls_ssl_session_get_ciphersuite_id`](../../docs/core_catalog/bindings/net.lm2#L35371):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ciphersuite_id(input_session)
  ```

  **Implementation in header:** [ssl.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2822) · [LMX adapter: net.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35364)

  Source: [ssl.h:2815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2815) · [LMX adapter: net.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35364) · [ssl.h:2822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2822) · [LMX adapter: net.lm2:35364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35364)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_621c7744588a72c0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L35382)

  Get the size of the session-id.

  **Result:** size_t size of session-id buffer.

  **Call shape [`mbedtls_ssl_session_get_id_len`](../../docs/core_catalog/bindings/net.lm2#L35382):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_id_len(input_session)
  ```

  <a id="worked-capi_ef1f92a96f78ef03"></a>
  **LMX example · `mbedtls_ssl_session_get_id_len`**

  Compare the result of `mbedtls_ssl_session_get_id_len` with a reference value `expected` of the same type.

  ```lm2
  size_t: observed := net\tls\mbedtls\mbedtls_ssl_session_get_id_len(session)
  int: matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  **Implementation in header:** [ssl.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2810) · [LMX adapter: net.lm2:35375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35375)

  Source: [ssl.h:2803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2803) · [LMX adapter: net.lm2:35375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35375) · [ssl.h:2810](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2810) · [LMX adapter: net.lm2:35375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ef1f92a96f78ef03).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L35110)

  Get the creation time of a session ticket.

  **Result:** 0 on success,
  MBEDTLS_ERR_SSL_BAD_INPUT_DATA if an input is not valid.

  **Call shape [`mbedtls_ssl_session_get_ticket_creation_time`](../../docs/core_catalog/bindings/net.lm2#L35110):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_get_ticket_creation_time(input_session input_ticket_creation_time)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: See the documentation of `ticket_creation_time` for information about
  the intended usage of this function.

  </details>

  **Implementation in header:** [ssl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2775) · [LMX adapter: net.lm2:35101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35101)

  Source: [ssl.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2762) · [LMX adapter: net.lm2:35101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35101) · [ssl.h:2775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2775) · [LMX adapter: net.lm2:35101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35101)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f0a43f64786f0690).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `cache`, `ctx`, `session`, `ssl` | Init prepares cache, ticket, or session structures. Session_reset clears connection ssl for reuse while retaining application-set variables and callbacks. |
| `conf`, `num_tickets`, `signal_new_session_tickets` | In the configuration, num_tickets sets the number of new TLS 1.3 tickets; signal_new_session_tickets enables notifying the application when they arrive. |

- [`net\tls\mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L35409)

  Initialize an SSL cache context

  **Call shape [`mbedtls_ssl_cache_init`](../../docs/core_catalog/bindings/net.lm2#L35409):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_init(input_cache)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  These session callbacks use a simple chained list
  to store and retrieve the session information.

  </details>

  **C implementation:** [ssl_cache.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-24)

  Source: [ssl_cache.c:7](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-7) · [ssl_cache.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-76) · [LMX adapter: net.lm2:35398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35398)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3774247418e53f58).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L34385)

  Number of NewSessionTicket messages for the server to send after handshake completion.

  **Call shape [`mbedtls_ssl_conf_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L34385):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_new_session_tickets(input_conf input_num_tickets)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  MBEDTLS_SSL_TLS1_3_DEFAULT_NEW_SESSION_TICKETS.

  note: The default value is
  note: In case of a session resumption, this setting only partially apply.
  At most one ticket is sent in that case to just renew the pool of
  tickets of the client. The rationale is to avoid the number of
  tickets on the server to become rapidly out of control when the
  server has the same configuration for all its connection instances.

  </details>

  **C implementation:** [ssl_tls.c:3093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3093)

  Source: [ssl.h:4670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4670) · [LMX adapter: net.lm2:34378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34378) · [ssl.h:4687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4687) · [LMX adapter: net.lm2:34378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34378)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_25e68b32fc89861d).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33901)

  Enable / Disable handling of TLS 1.3 NewSessionTicket messages (client only, TLS 1.3 only).

  **Call shape [`mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33901):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_tls13_enable_signal_new_session_tickets(input_conf input_signal_new_session_tickets)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The handling of TLS 1.3 NewSessionTicket messages is disabled by
  default.

  In TLS 1.3, servers may send a NewSessionTicket message at any time,
  and may send multiple NewSessionTicket messages. By default, TLS 1.3
  clients ignore NewSessionTicket messages.

  To support session tickets in TLS 1.3 clients, call this function
  with #MBEDTLS_SSL_TLS1_3_SIGNAL_NEW_SESSION_TICKETS_ENABLED. When
  this is enabled, when a client receives a NewSessionTicket message,
  the next call to a message processing functions (notably
  mbedtls_ssl_handshake() and mbedtls_ssl_read()) will return
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET. The client should then
  call mbedtls_ssl_get_session() to retrieve the session ticket before
  calling the same message processing function again.

  </details>

  **C implementation:** [ssl_tls.c:3080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3080)

  Source: [ssl.h:4636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4636) · [LMX adapter: net.lm2:33893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33893) · [ssl.h:4661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4661) · [LMX adapter: net.lm2:33893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33893)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_97edd31bdd160c62).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L35612)

  Initialize SSL session structure

  **Call shape [`mbedtls_ssl_session_init`](../../docs/core_catalog/bindings/net.lm2#L35612):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_init(input_session)
  ```

  **C implementation:** [ssl_tls.c:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1054)

  Source: [ssl.h:5809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5809) · [LMX adapter: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35601) · [ssl.h:5814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5814) · [LMX adapter: net.lm2:35601](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35601)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f99d2d402dc93103).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L35541)

  Reset an already initialized SSL context for re-use while retaining application-set variables, function pointers and data.

  **Result:** 0 if successful, or MBEDTLS_ERR_SSL_ALLOC_FAILED or
  MBEDTLS_ERR_SSL_HW_ACCEL_FAILED

  **Call shape [`mbedtls_ssl_session_reset`](../../docs/core_catalog/bindings/net.lm2#L35541):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_reset(input_ssl)
  ```

  <a id="worked-capi_947631777c9cecc2"></a>
  **LMX example · `mbedtls_ssl_session_reset`**

  Check whether `mbedtls_ssl_session_reset` succeeded.

  ```lm2
  int: status := net\tls\mbedtls\mbedtls_ssl_session_reset(ssl), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Reset an initialized and used SSL context for re-use while retaining
  all application-set variables, function pointers and data.

  </details>

  **C implementation:** [ssl_tls.c:1623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1623)

  Source: [ssl_tls.c:1619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1619) · [ssl.h:2097](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2097) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_947631777c9cecc2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L35628)

  Initialize a ticket context. (Just make it ready for mbedtls_ssl_ticket_setup() or mbedtls_ssl_ticket_free().)

  **Call shape [`mbedtls_ssl_ticket_init`](../../docs/core_catalog/bindings/net.lm2#L35628):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_init(input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Initialize context

  </details>

  **C implementation:** [ssl_ticket.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-36)

  Source: [ssl_ticket.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-33) · [ssl_ticket.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=en#line-87) · [LMX adapter: net.lm2:35617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35617)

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

- [`net\tls\mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L33488)

  Remove the cache entry by the session ID (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** `0` on success. This indicates the cache entry for
  the session with provided ID is removed or does not
  exist.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_cache_remove`](../../docs/core_catalog/bindings/net.lm2#L33488):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_remove(input_data input_session_id input_session_id_len)
  ```

  <a id="worked-capi_162ac2f2b9b4b41d"></a>
  **LMX example · `mbedtls_ssl_cache_remove`**

  Check whether `mbedtls_ssl_cache_remove` succeeded.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_cache_remove(data session_id session_id_len)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  **C implementation:** [ssl_cache.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-321)

  Source: [ssl_cache.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-122) · [LMX adapter: net.lm2:33476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33476) · [ssl_cache.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-136) · [LMX adapter: net.lm2:33476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33476)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_162ac2f2b9b4b41d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L34136)

  Set the session cache callbacks (server-side only) If not set, no session resuming is done (except if session tickets are enabled too).

  **Call shape [`mbedtls_ssl_conf_session_cache`](../../docs/core_catalog/bindings/net.lm2#L34136):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_cache(input_conf input_p_cache input_f_get_cache input_f_set_cache)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The session cache has the responsibility to check for stale
  entries based on timeout. See RFC 5246 for recommendations.

  Warning: session.peer_cert is cleared by the SSL/TLS layer on
  connection shutdown, so do not cache the pointer! Either set
  it to NULL or make a full copy of the certificate.

  The get callback is called once during the initial handshake
  to enable session resuming. The get function has the
  following parameters: (void *parameter, mbedtls_ssl_session *session)
  If a valid entry is found, it should fill the master of
  the session object with the cached values and return 0,
  return 1 otherwise. Optionally peer_cert can be set as well
  if it is properly present in cache entry.

  The set callback is called once during the initial handshake
  to enable session resuming after the entire handshake has
  been finished. The set function has the following parameters:
  (void *parameter, const mbedtls_ssl_session *session). The function
  should create a cache entry for future retrieval based on
  the data in the session structure and should keep in mind
  that the mbedtls_ssl_session object presented (and all its referenced
  data) is cleared by the SSL/TLS layer when the connection is
  terminated. It is recommended to add metadata to determine if
  an entry is still valid in the future. Return 0 if
  successfully cached, return 1 otherwise.

  </details>

  **C implementation:** [ssl_tls.c:1738](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1738)

  Source: [ssl.h:3260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3260) · [LMX adapter: net.lm2:34124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34124) · [ssl.h:3297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3297) · [LMX adapter: net.lm2:34124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34124)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_239c49c960ed4308).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33939)

  Enable / Disable TLS 1.2 session tickets (client only, TLS 1.2 only). Enabled by default.

  **Call shape [`mbedtls_ssl_conf_session_tickets`](../../docs/core_catalog/bindings/net.lm2#L33939):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets(input_conf input_use_tickets)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: On server, use `mbedtls_ssl_conf_session_tickets_cb`().

  </details>

  **C implementation:** [ssl_tls.c:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3072)

  Source: [ssl.h:4623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4623) · [LMX adapter: net.lm2:33931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33931) · [ssl.h:4633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4633) · [LMX adapter: net.lm2:33931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33931)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_3bcb30552182a80f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L34280)

  Configure SSL session ticket callbacks (server only). (Default: none.)

  **Call shape [`mbedtls_ssl_conf_session_tickets_cb`](../../docs/core_catalog/bindings/net.lm2#L34280):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_session_tickets_cb(input_conf input_f_ticket_write input_f_ticket_parse input_p_ticket)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: On server, session tickets are enabled by providing
  non-NULL callbacks.

  note: On client, use `mbedtls_ssl_conf_session_tickets`().

  </details>

  **C implementation:** [ssl_tls.c:3100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3100)

  Source: [ssl.h:2742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2742) · [LMX adapter: net.lm2:34269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34269) · [ssl.h:2756](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2756) · [LMX adapter: net.lm2:34269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34269)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_90356865043fcfd7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L35096)

  Load serialized session data into a session structure. On client, this can be used for loading saved sessions before resuming them with mbedtls_ssl_set_session(). On server, this can be used for alternative implementations of session cache or session tickets.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_ALLOC_FAILED if memory allocation failed.
  #MBEDTLS_ERR_SSL_BAD_INPUT_DATA if input data is invalid.
  #MBEDTLS_ERR_SSL_VERSION_MISMATCH if the serialized data
  was generated in a different version or configuration of
  Mbed TLS.
  Another negative value for other kinds of errors (for
  example, unsupported features in the embedded certificate).

  **Call shape [`mbedtls_ssl_session_load`](../../docs/core_catalog/bindings/net.lm2#L35096):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_load(input_session input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Deserialize session: public wrapper for error cleaning

  warning: The serialized data contains highly sensitive material,
  including a resumption key (TLS 1.3) or the master secret
  (TLS 1.2) from which the session's traffic keys are derived.

  The serialized data is not cryptographically protected.
  It is the responsibility of the user of the
  mbedtls_ssl_session_save() and
  mbedtls_ssl_session_load() APIs to ensure both its
  confidentiality and integrity while stored or transported.

  A breach of confidentiality could result in full compromise
  of the associated TLS session, including loss of
  confidentiality and integrity of past and future
  application data protected under that session.

  A breach of integrity may allow modification of the
  serialized data prior to restoration. As it represents
  trusted internal context, tampering could potentially result
  in arbitrary code execution or other severe compromise of
  the hosting process.

  warning: If a peer certificate chain is associated with the session,
  the serialized state will only contain the peer's
  end-entity certificate and the result of the chain
  verification (unless verification was disabled), but not
  the rest of the chain.

  see: mbedtls_ssl_session_save()
  see: mbedtls_ssl_set_session()

  </details>

  **C implementation:** [ssl_tls.c:4536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4536)

  Source: [ssl_tls.c:4533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4533) · [ssl.h:3353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3353) · [LMX adapter: net.lm2:35078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35078)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_682fff43be86772f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L33583)

  Save session structure as serialized data in a buffer. On client, this can be used for saving session data, potentially in non-volatile storage, for resuming later. On server, this can be used for alternative implementations of session cache or session tickets.

  **Result:** `0` if successful.
  #MBEDTLS_ERR_SSL_BUFFER_TOO_SMALL if `buf` is too small.
  #MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE if the
  MBEDTLS_SSL_SESSION_TICKETS configuration option is disabled
  and the session is a TLS 1.3 session.

  **Call shape [`mbedtls_ssl_session_save`](../../docs/core_catalog/bindings/net.lm2#L33583):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_session_save(input_session input_buf input_buf_len input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Public wrapper for ssl_session_save()

  see: mbedtls_ssl_session_load()

  warning: The serialized data contains highly sensitive material,
  including a resumption key (TLS 1.3) or the master secret
  (TLS 1.2) from which the session's traffic keys are derived.

  The serialized data is not cryptographically protected.
  It is the responsibility of the user of the
  mbedtls_ssl_session_save() and
  mbedtls_ssl_session_load() APIs to ensure both its
  confidentiality and integrity while stored or transported.

  See the mbedtls_ssl_session_load() documentation for
  additional information.

  note: `olen` is updated to the correct value regardless of
  whether `buf_len` was large enough. This makes it possible
  to determine the necessary size by calling this function
  with `buf` set to `NULL` and `buf_len` to `0.`

  note: For TLS 1.3 sessions, this feature is supported only if the
  MBEDTLS_SSL_SESSION_TICKETS configuration option is enabled,
  as in TLS 1.3 session resumption is possible only with
  tickets.

  </details>

  **C implementation:** [ssl_tls.c:4459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4459)

  Source: [ssl_tls.c:4456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-4456) · [ssl.h:3410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3410) · [LMX adapter: net.lm2:33564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33564)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_0645b3c25608b8d4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L35135)

  Rotate session ticket encryption key to new specified key. Provides for external control of session ticket encryption key rotation, e.g. for synchronization between different machines. If this function is not used, or if not called before ticket lifetime expires, then a new session ticket encryption key is generated internally in order to avoid unbounded session ticket encryption key lifetimes.

  **Result:** 0 if successful,
  or a specific MBEDTLS_ERR_XXX error code

  **Call shape [`mbedtls_ssl_ticket_rotate`](../../docs/core_catalog/bindings/net.lm2#L35135):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_rotate(input_ctx input_name input_nlength input_k input_klength input_lifetime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Rotate active session ticket encryption key

  note: `name` and `k` are recommended to be cryptographically
  random data.

  note: `nlength` must match sizeof( ctx->name )

  note: `klength` must be sufficient for use by cipher specified
  to `mbedtls_ssl_ticket_setup`

  note: It is recommended to pick a reasonable lifetime so as not
  to negate the benefits of forward secrecy.

  note: The TLS 1.3 specification states that ticket lifetime must
  be smaller than seven days. If ticket lifetime has been
  set to a value greater than seven days in this module then
  if the TLS 1.3 is configured to send tickets after the
  handshake it will fail the connection when trying to send
  the first ticket.

  </details>

  **C implementation:** [ssl_ticket.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-154)

  Source: [ssl_ticket.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-151) · [ssl_ticket.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=en#line-131) · [LMX adapter: net.lm2:35115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35115)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_38a897fd3d13785c).

  **Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `data`, `session_id`, `session_id_len`, `session`, `ssl` | Cache_set stores session under session_id of the supplied length in cache data. Set_session supplies a saved session for ssl to resume. |
| `cache`, `max`, `timeout` | max limits cache entries; timeout supplies cache lifetime in seconds. |
| `ctx`, `f_rng`, `p_rng`, `cipher`, `lifetime` | Ticket_setup takes a random-byte generator and its state, ticket-protection cipher, and lifetime in seconds. |

- [`net\tls\mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L33506)

  Cache set callback implementation (Thread-safe if MBEDTLS_THREADING_C is enabled)

  **Result:** `0` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_ssl_cache_set`](../../docs/core_catalog/bindings/net.lm2#L33506):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set(input_data input_session_id input_session_id_len input_session)
  ```

  **C implementation:** [ssl_cache.c:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-246)

  Source: [ssl_cache.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-104) · [LMX adapter: net.lm2:33493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33493) · [ssl_cache.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-117) · [LMX adapter: net.lm2:33493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33493)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_84d2646f16f8e5af).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L33595)

  Set the maximum number of cache entries (Default: MBEDTLS_SSL_CACHE_DEFAULT_MAX_ENTRIES (50))

  **Call shape [`mbedtls_ssl_cache_set_max_entries`](../../docs/core_catalog/bindings/net.lm2#L33595):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_max_entries(input_cache input_max)
  ```

  **C implementation:** [ssl_cache.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-381)

  Source: [ssl_cache.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-167) · [LMX adapter: net.lm2:33588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33588) · [ssl_cache.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-174) · [LMX adapter: net.lm2:33588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33588)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da91bcd33e2bf95e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L33606)

  Set the cache timeout (Default: MBEDTLS_SSL_CACHE_DEFAULT_TIMEOUT (1 day))

  **Call shape [`mbedtls_ssl_cache_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L33606):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_cache_set_timeout(input_cache input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A timeout of 0 indicates no timeout.

  </details>

  **C implementation:** [ssl_cache.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_cache.c&lang=en#line-371)

  Source: [ssl_cache.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-141) · [LMX adapter: net.lm2:33599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33599) · [ssl_cache.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_cache.h&lang=en#line-150) · [LMX adapter: net.lm2:33599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33599)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_dfa84f879f80a18e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34745)

  Load a session for session resumption.

  **Result:** `0` if successful.
  `MBEDTLS_ERR_SSL_FEATURE_UNAVAILABLE` if the session
  could not be loaded because one session has already been
  loaded. This error is non-fatal, and has no observable
  effect on the SSL context or the session that was attempted
  to be loaded.
  Another negative error code on other kinds of failure.

  **Call shape [`mbedtls_ssl_set_session`](../../docs/core_catalog/bindings/net.lm2#L34745):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_set_session(input_ssl input_session)
  ```

  <a id="worked-capi_b5c6e7cc0487f26a"></a>
  **LMX example · `mbedtls_ssl_set_session`**

  Check whether `mbedtls_ssl_set_session` succeeded.

  ```lm2
  int:
      status := net\tls\mbedtls\mbedtls_ssl_set_session(ssl session)
      succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  Sessions loaded through this call will be considered
  for session resumption in the next handshake.

  note: Even if this call succeeds, it is not guaranteed that
  the next handshake will indeed be shortened through the
  use of session resumption: The server is always free
  to reject any attempt for resumption and fall back to
  a full handshake.

  note: This function can handle a variety of mechanisms for session
  resumption: For TLS 1.2, both session ID-based resumption
  and ticket-based resumption will be considered. For TLS 1.3,
  sessions equate to tickets, and loading one session by
  calling this function will lead to its corresponding ticket
  being advertised as resumption PSK by the client. This
  depends on session tickets being enabled (see
  #MBEDTLS_SSL_SESSION_TICKETS configuration option) though.
  If session tickets are disabled, a call to this function
  with a TLS 1.3 session, will not have any effect on the next
  handshake for the SSL context `ssl.`

  sa: mbedtls_ssl_get_session()
  sa: mbedtls_ssl_session_load()

  </details>

  **C implementation:** [ssl_tls.c:1750](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1750)

  Source: [ssl.h:3304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3304) · [LMX adapter: net.lm2:34730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34730) · [ssl.h:3350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-3350) · [LMX adapter: net.lm2:34730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34730)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b5c6e7cc0487f26a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L35157)

  Prepare context to be actually used

  **Result:** 0 if successful,
  or a specific MBEDTLS_ERR_XXX error code

  **Call shape [`mbedtls_ssl_ticket_setup`](../../docs/core_catalog/bindings/net.lm2#L35157):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_ticket_setup(input_ctx input_f_rng input_p_rng input_cipher input_lifetime)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: It is highly recommended to select a cipher that is at
  least as strong as the strongest ciphersuite
  supported. Usually that means a 256-bit key.

  note: It is recommended to pick a reasonable lifetime so as not
  to negate the benefits of forward secrecy.

  note: The TLS 1.3 specification states that ticket lifetime must
  be smaller than seven days. If ticket lifetime has been
  set to a value greater than seven days in this module then
  if the TLS 1.3 is configured to send tickets after the
  handshake it will fail the connection when trying to send
  the first ticket.

  </details>

  **C implementation:** [ssl_ticket.c:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_ticket.c&lang=en#line-214)

  Source: [ssl_ticket.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=en#line-96) · [LMX adapter: net.lm2:35140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35140) · [ssl_ticket.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl_ticket.h&lang=en#line-126) · [LMX adapter: net.lm2:35140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35140)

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

- [`net\tls\mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L35258)

  Check if there is data already read from the underlying transport but not yet processed.

  **Result:** 0 if nothing's pending, 1 otherwise.

  **Call shape [`mbedtls_ssl_check_pending`](../../docs/core_catalog/bindings/net.lm2#L35258):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_pending(input_ssl)
  ```

  <a id="worked-capi_8fa7b1f1b08677fa"></a>
  **LMX example · `mbedtls_ssl_check_pending`**

  Compare the result of `mbedtls_ssl_check_pending` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := net\tls\mbedtls\mbedtls_ssl_check_pending(ssl)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_get_bytes_avail in that it considers
  any kind of unprocessed data, not only unread
  application data. If `mbedtls_ssl_get_bytes`
  returns a non-zero value, this function will
  also signal pending data, but the converse does
  not hold. For example, in DTLS there might be
  further records waiting to be processed from
  the current underlying transport's datagram.

  mbedtls_ssl_read will provide any data;
  e.g., the unprocessed data might turn out
  to be an alert or a handshake message.

  note: This is different in purpose and behaviour from
  note: If this function returns 1 (data pending), this
  does not imply that a subsequent call to
  note: This function is useful in the following situation:
  If the SSL/TLS module successfully returns from an
  operation - e.g. a handshake or an application record
  read - and you're awaiting incoming data next, you
  must not immediately idle on the underlying transport
  to have data ready, but you need to check the value
  of this function first. The reason is that the desired
  data might already be read but not yet processed.

  If, in contrast, a previous call to the SSL/TLS module
  returned MBEDTLS_ERR_SSL_WANT_READ, it is not necessary
  to call this function, as the latter error code entails
  that all internal data has been processed.

  </details>

  **C implementation:** [ssl_msg.c:5593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5593)

  Source: [ssl.h:4812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4812) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251) · [ssl.h:4850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4850) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8fa7b1f1b08677fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L34473)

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

  **Call shape [`mbedtls_ssl_check_record`](../../docs/core_catalog/bindings/net.lm2#L34473):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_check_record(input_ssl input_buf input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function does not change the user-visible state
  of the SSL context. Its sole purpose is to provide
  an indication of the legitimacy of an incoming record.

  This can be useful e.g. in distributed server environments
  using the DTLS Connection ID feature, in which connections
  might need to be passed between service instances on a change
  of peer address, but where such disruptive operations should
  only happen after the validity of incoming records has been
  confirmed.

  note: This routine only checks whether the provided buffer begins
  with a valid and authentic record that has not been seen
  before, but does not check potential data following the
  initial record. In particular, it is possible to pass DTLS
  datagrams containing multiple records, in which case only
  the first record is checked.

  note: This function modifies the input buffer `buf.` If you need
  to preserve the original record, you have to maintain a copy.

  </details>

  **C implementation:** [ssl_msg.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-320)

  Source: [ssl.h:2596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2596) · [LMX adapter: net.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34456) · [ssl.h:2640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2640) · [LMX adapter: net.lm2:34456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34456)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_23c458326d72f4b2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L35472)

  Notify the peer that the connection is being closed

  **Result:** 0 if successful, or a specific SSL error code.

  **Call shape [`mbedtls_ssl_close_notify`](../../docs/core_catalog/bindings/net.lm2#L35472):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_close_notify(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If this function returns something other than 0 or
  MBEDTLS_ERR_SSL_WANT_READ/WRITE, you must stop using
  the SSL context for reading or writing, and either free it or
  call `mbedtls_ssl_session_reset`() on it before re-using it
  for a new connection; the current connection must be closed.

  </details>

  **C implementation:** [ssl_msg.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6394)

  Source: [ssl.h:5408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5408) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465) · [ssl.h:5421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5421) · [LMX adapter: net.lm2:35465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35465)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52e3d2c9f9f76d64).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L33640)

  Enable or disable Encrypt-then-MAC (Default: MBEDTLS_SSL_ETM_ENABLED)

  **Call shape [`mbedtls_ssl_conf_encrypt_then_mac`](../../docs/core_catalog/bindings/net.lm2#L33640):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_encrypt_then_mac(input_conf input_etm)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This should always be enabled, it is a security
  improvement, and should not cause any interoperability
  issue (used only if the peer supports it too).

  </details>

  **C implementation:** [ssl_tls.c:3019](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3019)

  Source: [ssl.h:4524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4524) · [LMX adapter: net.lm2:33633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33633) · [ssl.h:4535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4535) · [LMX adapter: net.lm2:33633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-33633)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_5a501fe645e0815c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L34408)

  Set the timeout period for mbedtls_ssl_read() (Default: no timeout.)

  **Call shape [`mbedtls_ssl_conf_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L34408):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_conf_read_timeout(input_conf input_timeout)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  f_recv_timeout was set with `mbedtls_ssl_set_bio`().
  With non-blocking I/O, this will only work if timer
  callbacks were set with `mbedtls_ssl_set_timer_cb`().

  note: With blocking I/O, this will only work if a non-NULL
  note: With non-blocking I/O, you may also skip this function
  altogether and handle timeouts at the application layer.

  </details>

  **C implementation:** [ssl_tls.c:1719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-1719)

  Source: [ssl.h:2578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2578) · [LMX adapter: net.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34401) · [ssl.h:2594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-2594) · [LMX adapter: net.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34401)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b4a957069c7ee4e1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35272)

  Return the current maximum incoming record payload in bytes.

  **Result:** Current maximum payload for an incoming record,
  or a negative error code.

  **Call shape [`mbedtls_ssl_get_max_in_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35272):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_in_record_payload(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The logic to determine the maximum incoming record payload is
  version-specific. It takes into account various factors, such as
  the mbedtls_config.h setting `MBEDTLS_SSL_IN_CONTENT_LEN`, extensions
  such as the max fragment length extension or record size limit
  extension if used, and the current record expansion.

  sa: mbedtls_ssl_set_mtu()
  sa: mbedtls_ssl_get_max_in_record_payload()
  sa: mbedtls_ssl_get_record_expansion()

  </details>

  **C implementation:** [ssl_tls.c:3387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3387)

  Source: [ssl.h:4965](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4965) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251) · [ssl.h:4983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4983) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e33f031aa69524f7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35279)

  Return the current maximum outgoing record payload in bytes.

  **Result:** Current maximum payload for an outgoing record,
  or a negative error code.

  **Call shape [`mbedtls_ssl_get_max_out_record_payload`](../../docs/core_catalog/bindings/net.lm2#L35279):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_max_out_record_payload(input_ssl)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The logic to determine the maximum outgoing record payload is
  version-specific. It takes into account various factors, such as
  the mbedtls_config.h setting `MBEDTLS_SSL_OUT_CONTENT_LEN`, extensions
  such as the max fragment length or record size limit extension if
  used, and for DTLS the path MTU as configured and current
  record expansion.

  note: With DTLS, `mbedtls_ssl_write`() will return an error if
  called with a larger length value.
  With TLS, `mbedtls_ssl_write`() will fragment the input if
  necessary and return the number of bytes written; it is up
  to the caller to call `mbedtls_ssl_write`() again in
  order to send the remaining bytes if any.

  sa: mbedtls_ssl_get_max_out_record_payload()
  sa: mbedtls_ssl_get_record_expansion()

  </details>

  **C implementation:** [ssl_tls.c:3315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_tls.c&lang=en#line-3315)

  Source: [ssl.h:4938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4938) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251) · [ssl.h:4963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4963) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2fbdc3f591a2ed36).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L35286)

  Return the (maximum) number of bytes added by the record layer: header + encryption/MAC overhead (inc. padding)

  **Result:** Current maximum record expansion in bytes

  **Call shape [`mbedtls_ssl_get_record_expansion`](../../docs/core_catalog/bindings/net.lm2#L35286):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_get_record_expansion(input_ssl)
  ```

  **C implementation:** [ssl_msg.c:5646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5646)

  Source: [ssl.h:4928](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4928) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251) · [ssl.h:4936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-4936) · [LMX adapter: net.lm2:35251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-35251)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f9b59591795aeb7c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34905)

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

  **Call shape [`mbedtls_ssl_read`](../../docs/core_catalog/bindings/net.lm2#L34905):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_check_pending to check for remaining records.

  Receive application data decrypted from the SSL layer

  warning: If this function returns something other than
  a positive value,
  #MBEDTLS_ERR_SSL_WANT_READ,
  #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CLIENT_RECONNECT or
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET or
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA,
  you must stop using the SSL context for reading or writing,
  and either free it or call `mbedtls_ssl_session_reset`()
  on it before re-using it for a new connection; the current
  connection must be closed.

  note: When this function returns #MBEDTLS_ERR_SSL_CLIENT_RECONNECT
  (which can only happen server-side), it means that a client
  is initiating a new connection using the same source port. You can either treat that as a connection close and wait
  for the client to resend a ClientHello, or directly
  continue with `mbedtls_ssl_handshake`() with the same
  context (as it has been reset internally). Either way, you
  must make sure this is seen by the application as a new
  connection: application state, if any, should be reset, and
  most importantly the identity of the client must be checked
  again.

  WARNING: not validating the identity of the client
  again, or not transmitting the new identity to the
  application layer, would allow authentication bypass!

  note: Remarks regarding event-driven DTLS:
  - If the function returns #MBEDTLS_ERR_SSL_WANT_READ, no datagram
  from the underlying transport layer is currently being processed,
  and it is safe to idle until the timer or the underlying transport
  signal a new event.
  - This function may return MBEDTLS_ERR_SSL_WANT_READ even if data was
  initially available on the underlying transport, as this data may have
  been only e.g. duplicated messages or a renegotiation request.
  Therefore, you must be prepared to receive MBEDTLS_ERR_SSL_WANT_READ even
  when reacting to an incoming-data event from the underlying transport.
  - On success, the datagram of the underlying transport that is currently
  being processed may contain further DTLS records. You should call

  </details>

  **C implementation:** [ssl_msg.c:5989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5989)

  Source: [ssl_msg.c:5986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5986) · [ssl.h:5215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5215) · [LMX adapter: net.lm2:34872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34872)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b9e14ce70bc29964).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34918)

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

  **Call shape [`mbedtls_ssl_read_early_data`](../../docs/core_catalog/bindings/net.lm2#L34918):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_read_early_data(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This API is server specific.

  warning: Early data is defined in the TLS 1.3 specification, RFC 8446.
  IMPORTANT NOTE from section 2.3 of the specification:

  The security properties for 0-RTT data are weaker than
  those for other kinds of TLS data. Specifically:
  - This data is not forward secret, as it is encrypted
  solely under keys derived using the offered PSK.
  - There are no guarantees of non-replay between connections.
  Protection against replay for ordinary TLS 1.3 1-RTT data
  is provided via the server's Random value, but 0-RTT data
  does not depend on the ServerHello and therefore has
  weaker guarantees. This is especially relevant if the
  data is authenticated either with TLS client
  authentication or inside the application protocol. The
  same warnings apply to any use of the
  early_exporter_master_secret.

  warning: Mbed TLS does not implement any of the anti-replay defenses
  defined in section 8 of the TLS 1.3 specification:
  single-use of tickets or ClientHello recording within a
  given time window.

  note: This function is used in conjunction with
  mbedtls_ssl_handshake(), mbedtls_ssl_handshake_step(),
  mbedtls_ssl_read() and mbedtls_ssl_write() to read early
  data when these functions return
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA.

  </details>

  **C implementation:** [ssl_msg.c:6163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6163)

  Source: [ssl.h:5426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5426) · [LMX adapter: net.lm2:34872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34872) · [ssl.h:5473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5473) · [LMX adapter: net.lm2:34872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34872)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_89b2578404f024d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L35003)

  Send an alert message

  **Result:** 0 if successful, or a specific SSL error code.

  **Call shape [`mbedtls_ssl_send_alert_message`](../../docs/core_catalog/bindings/net.lm2#L35003):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_send_alert_message(input_ssl input_level input_message)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If this function returns something other than 0 or
  MBEDTLS_ERR_SSL_WANT_READ/WRITE, you must stop using
  the SSL context for reading or writing, and either free it or
  call `mbedtls_ssl_session_reset`() on it before re-using it
  for a new connection; the current connection must be closed.

  </details>

  **C implementation:** [ssl_msg.c:5344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-5344)

  Source: [ssl.h:5389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5389) · [LMX adapter: net.lm2:34992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34992) · [ssl.h:5405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5405) · [LMX adapter: net.lm2:34992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34992)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_23c0f54abfb64c04).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L34515)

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

  **Call shape [`mbedtls_ssl_write`](../../docs/core_catalog/bindings/net.lm2#L34515):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_ssl_get_max_out_record_payload() may be used to
  query the active maximum fragment length.

  Write application data (public-facing wrapper)

  warning: This function will do partial writes in some cases. If the
  return value is non-negative but less than length, the
  function must be called again with updated arguments:
  buf + ret, len - ret (if ret is the return value) until
  it returns a value equal to the last 'len' argument.

  warning: If this function returns something other than
  a non-negative value,
  #MBEDTLS_ERR_SSL_WANT_READ,
  #MBEDTLS_ERR_SSL_WANT_WRITE,
  #MBEDTLS_ERR_SSL_ASYNC_IN_PROGRESS,
  #MBEDTLS_ERR_SSL_CRYPTO_IN_PROGRESS or
  #MBEDTLS_ERR_SSL_RECEIVED_NEW_SESSION_TICKET or
  #MBEDTLS_ERR_SSL_RECEIVED_EARLY_DATA,
  you must stop using the SSL context for reading or writing,
  and either free it or call `mbedtls_ssl_session_reset`()
  on it before re-using it for a new connection; the current
  connection must be closed.

  note: When this function returns #MBEDTLS_ERR_SSL_WANT_WRITE/READ,
  it must be called later with the *same* arguments,
  until it returns a value greater than or equal to 0. When
  the function returns #MBEDTLS_ERR_SSL_WANT_WRITE there may be
  some partial data in the output buffer, however this is not
  yet sent.

  note: If the requested length is greater than the maximum
  fragment length (either the built-in limit or the one set
  or negotiated with the peer), then:
  - with TLS, less bytes than requested are written.
  - with DTLS, MBEDTLS_ERR_SSL_BAD_INPUT_DATA is returned.
  note: Attempting to write 0 bytes will result in an empty TLS
  application record being sent.

  </details>

  **C implementation:** [ssl_msg.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6255)

  Source: [ssl_msg.c:6252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6252) · [ssl.h:5314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5314) · [LMX adapter: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_da5046946eac0683).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`net\tls\mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L34527)

  Try to write exactly 'len' application data bytes while performing the handshake (early data).

  **Result:** The (non-negative) number of bytes actually written if
  successful (may be less than `len`).

  One additional specific error code compared to
  mbedtls_ssl_write():
  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA.

  #MBEDTLS_ERR_SSL_CANNOT_WRITE_EARLY_DATA is returned when it
  is not possible to write early data for the SSL context

  **Call shape [`mbedtls_ssl_write_early_data`](../../docs/core_catalog/bindings/net.lm2#L34527):**

  ```lm2
  net\tls\mbedtls\mbedtls_ssl_write_early_data(input_ssl input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  ssl.

  It may have been possible and it is not possible
  anymore because the client received the server Finished
  message, the server rejected early data or the maximum
  number of allowed early data for the PSK in use has been
  reached.

  It may never have been possible and will never be possible
  for the SSL context `ssl` because the use of early data
  is disabled for that context or more generally the context
  is not suitably configured to enable early data or the first
  call to the function was done while the handshake was
  already completed.

  It is not possible to write early data for the SSL context
  ssl and any subsequent call to this API will return this
  error code. But this does not preclude for using it with
  mbedtls_ssl_write(), mbedtls_ssl_read() or
  mbedtls_ssl_handshake() and the handshake can be
  completed by calling one of these APIs.

  warning: Early data is defined in the TLS 1.3 specification, RFC 8446.
  IMPORTANT NOTE from section 2.3 of the specification:

  The security properties for 0-RTT data are weaker than
  those for other kinds of TLS data. Specifically:
  - This data is not forward secret, as it is encrypted
  solely under keys derived using the offered PSK.
  - There are no guarantees of non-replay between connections.
  Protection against replay for ordinary TLS 1.3 1-RTT data
  is provided via the server's Random value, but 0-RTT data
  does not depend on the ServerHello and therefore has
  weaker guarantees. This is especially relevant if the
  data is authenticated either with TLS client
  authentication or inside the application protocol. The
  same warnings apply to any use of the
  early_exporter_master_secret.

  note: This function behaves mainly as mbedtls_ssl_write(). The
  specification of mbedtls_ssl_write() relevant to TLS 1.3
  (thus not the parts specific to (D)TLS1.2) applies to this
  function and the present documentation is mainly restricted
  to the differences with mbedtls_ssl_write(). One noticeable
  difference though is that mbedtls_ssl_write() aims to
  complete the handshake before to write application data
  while mbedtls_ssl_write_early() aims to drive the handshake
  just past the point where it is not possible to send early
  data anymore.

  note: This function may write early data only if the SSL context
  has been configured for the handshake with a PSK for which
  early data is allowed.

  note: To maximize the number of early data that can be written in
  the course of the handshake, it is expected that this
  function starts the handshake for the SSL context `ssl.`
  But this is not mandatory.

  note: This function does not provide any information on whether
  the server has accepted or will accept early data or not.
  When it returns a positive value, it just means that it
  has written early data to the server. To know whether the
  server has accepted early data or not, you should call
  mbedtls_ssl_get_early_data_status() with the handshake
  completed.

  </details>

  **C implementation:** [ssl_msg.c:6287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fssl_msg.c&lang=en#line-6287)

  Source: [ssl.h:5478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5478) · [LMX adapter: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34478) · [ssl.h:5562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fssl.h&lang=en#line-5562) · [LMX adapter: net.lm2:34478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-34478)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6405ca305e26891b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

[All operator groups](../operators.en.md)
