# Encoding and parsing

Encoding and parsing — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

These methods convert representations of keys and binary data: ASN.1 describes structure, PEM adds a text envelope, and Base64 and hex encode bytes. Decoding reports the output length and any parse error.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_libsodium.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2219) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_mbedtls.md#example) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10101) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

<a id="purpose-encoding"></a>
## Encoding and parsing

### ASN.1 parsing

Parsing reads a tag and length followed by the value of the corresponding element.

| Arguments | Meaning and use |
| --- | --- |
| `p`, `end` | Current parse position and input end. On success, `*p` advances past the parsed part. |
| `alg`, `params`, `bs`, `X`, `cur` | Output algorithm, algorithm parameters, bit-string, multiprecision integer or sequence descriptors. |
| `val`, `len` | For `get_*`, output value or content length; for lookup, `len` is the OID length; for `store_named_data`, `val` supplies input bytes. |
| `list`, `head`, `entry`, `name`, `seq` | ASN.1 list or node. `store_named_data` updates the `list` head; `free_*` releases the corresponding nodes. Here `name` is a list node, not a string. |
| `oid`, `oid_len`, `val_len` | OID to find/store and its byte length; `val_len` gives the stored value length in bytes. |
| `tag`, `tag_must_mask`, `tag_must_val`, `tag_may_mask`, `tag_may_val` | Expected tag; masks and values select required and permitted tags during sequence traversal. |
| `cb`, `ctx` | Callback for matched elements and its user data. |

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L13646)

  Find a specific named_data entry in a sequence or list based on the OID.

  **Result:** NULL if not found, or a pointer to the existing entry.

  **Call shape [`mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L13646):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_find_named_data(input_list input_oid input_len)
  ```

  **C implementation:** [asn1parse.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-453)

  Source: [asn1.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-585) · [LMX adapter: crypto.lm2:13635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13635) · [asn1.h:595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-595) · [LMX adapter: crypto.lm2:13635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13635)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8fa03a87f232825).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L23556)

  Free a mbedtls_asn1_named_data entry

  **Call shape [`mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L23556):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data(input_entry)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: This function is deprecated and will be removed in a
  future version of the library.
  Please use mbedtls_asn1_free_named_data_list()
  or mbedtls_asn1_free_named_data_list_shallow().

  </details>

  **C implementation:** [asn1parse.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-420)

  Source: [asn1.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-599) · [LMX adapter: crypto.lm2:23549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23549) · [asn1.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-611) · [LMX adapter: crypto.lm2:23549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23549)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d5bea8b242b2231).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L24519)

  Free all entries in a mbedtls_asn1_named_data list.

  **Call shape [`mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L24519):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list(input_head)
  ```

  **C implementation:** [asn1parse.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-433)

  Source: [asn1.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-614) · [LMX adapter: crypto.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24512) · [asn1.h:622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-622) · [LMX adapter: crypto.lm2:24512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24512)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8c9b7fd7edc29831).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L23566)

  Free all shallow entries in a mbedtls_asn1_named_data list, but do not free internal pointer targets.

  **Call shape [`mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L23566):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list_shallow(input_name)
  ```

  **C implementation:** [asn1parse.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-445)

  Source: [asn1.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-624) · [LMX adapter: crypto.lm2:23560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23560) · [asn1.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-631) · [LMX adapter: crypto.lm2:23560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23560)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_314a74a07d10da9f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L21738)

  Retrieve an AlgorithmIdentifier ASN.1 sequence. Updates the pointer to immediately behind the full AlgorithmIdentifier.

  **Result:** 0 if successful or a specific ASN.1 or MPI error code.

  **Call shape [`mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L21738):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg(input_p input_end input_alg input_params)
  ```

  **C implementation:** [asn1parse.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-351)

  Source: [asn1.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-546) · [LMX adapter: crypto.lm2:21723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21723) · [asn1.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-562) · [LMX adapter: crypto.lm2:21723](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21723)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d28b87d7ef15a641).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L21718)

  Retrieve an AlgorithmIdentifier ASN.1 sequence with NULL or no params. Updates the pointer to immediately behind the full AlgorithmIdentifier.

  **Result:** 0 if successful or a specific ASN.1 or MPI error code.

  **Call shape [`mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L21718):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg_null(input_p input_end input_alg)
  ```

  **C implementation:** [asn1parse.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-399)

  Source: [asn1.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-566) · [LMX adapter: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21705) · [asn1.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-581) · [LMX adapter: crypto.lm2:21705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21705)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7df1da18cc68ac4f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21700)

  Retrieve a bitstring ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH if the input contains
  extra data after a valid BIT STRING.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 BIT STRING.

  **Call shape [`mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21700):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring(input_p input_end input_bs)
  ```

  **C implementation:** [asn1parse.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-182)

  Source: [asn1.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-312) · [LMX adapter: crypto.lm2:21687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21687) · [asn1.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-329) · [LMX adapter: crypto.lm2:21687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21687)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d5bef2acae08c78a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L21820)

  Retrieve a bitstring ASN.1 tag without unused bits and its value. Updates the pointer to the beginning of the bit/octet string.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_INVALID_DATA if the input starts with
  a valid BIT STRING with a nonzero number of unused bits.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 BIT STRING.

  **Call shape [`mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L21820):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring_null(input_p input_end input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get a bit string without unused bits

  </details>

  **C implementation:** [asn1parse.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-271)

  Source: [asn1parse.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-268) · [asn1.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-332) · [LMX adapter: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21806)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_26dcec48bcc7861b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21660)

  Retrieve a boolean ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 BOOLEAN.

  **Call shape [`mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21660):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bool(input_p input_end input_val)
  ```

  **C implementation:** [asn1parse.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-80)

  Source: [asn1.h:251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-251) · [LMX adapter: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21648) · [asn1.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-266) · [LMX adapter: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec2361df68e763cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21671)

  Retrieve an enumerated ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 ENUMERATED.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the parsed value does
  not fit in an `int.`

  **Call shape [`mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21671):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_enum(input_p input_end input_val)
  ```

  **C implementation:** [asn1parse.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-155)

  Source: [asn1.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-291) · [LMX adapter: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21648) · [asn1.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-308) · [LMX adapter: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52b2099bf364df6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L21682)

  Retrieve an integer ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the parsed value does
  not fit in an `int.`

  **Call shape [`mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L21682):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_int(input_p input_end input_val)
  ```

  **C implementation:** [asn1parse.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-148)

  Source: [asn1.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-270) · [LMX adapter: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21648) · [asn1.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-287) · [LMX adapter: crypto.lm2:21648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a9de755443b8945e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21832)

  Get the length of an ASN.1 element. Updates the pointer to immediately behind the length.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA if the ASN.1 element
  would end beyond `end.`
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the length is unparsable.

  **Call shape [`mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L21832):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_len(input_p input_end input_len)
  ```

  <a id="worked-capi_e01732b891deb179"></a>
  **LMX example · `mbedtls_asn1_get_len`**

  Check whether `mbedtls_asn1_get_len` succeeded.

  ```lm2
  int: status := crypto\mbedtls\mbedtls_asn1_get_len(p end len), succeeded := status = 0
  ```

  Success gives 1. On failure `status` retains the original diagnostic code.

  <details>
  <summary>Details from the library documentation</summary>

  ASN.1 DER decoding routines

  </details>

  **C implementation:** [asn1parse.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-28)

  Source: [asn1parse.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-25) · [asn1.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-202) · [LMX adapter: crypto.lm2:21806](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21806)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e01732b891deb179).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21785)

  Retrieve an integer ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the parsed value does
  not fit in an `int.`
  An MPI error code if the parsed value is too large.

  **Call shape [`mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21785):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_mpi(input_p input_end input_X)
  ```

  **C implementation:** [asn1parse.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-163)

  Source: [asn1.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-523) · [LMX adapter: crypto.lm2:21771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21771) · [asn1.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-541) · [LMX adapter: crypto.lm2:21771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21771)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9b893ab901685d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21766)

  Parses and splits an ASN.1 "SEQUENCE OF <tag>". Updates the pointer to immediately behind the full sequence tag.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH if the input contains
  extra data after a valid SEQUENCE OF `tag.`
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG if the input starts with
  an ASN.1 SEQUENCE in which an element has a tag that
  is different from `tag.`
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED if a memory allocation failed.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 SEQUENCE.

  **Call shape [`mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21766):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_sequence_of(input_p input_end input_cur input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function allocates memory for the sequence elements. You can free
  the allocated memory with mbedtls_asn1_sequence_free().

  *cur. If the sequence is valid and non-empty, this
  function sets `cur->buf.tag` to `tag.` This allows
  callers to distinguish between an empty sequence and
  a one-element sequence.

  Parses and splits an ASN.1 "SEQUENCE OF <tag>"

  note: On error, this function may return a partial list in `cur.`
  You must set `cur->next = NULL` before calling this function!
  Otherwise it is impossible to distinguish a previously non-null
  pointer from a pointer to an object allocated by this function.

  note: If the sequence is empty, this function does not modify

  </details>

  **C implementation:** [asn1parse.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-339)

  Source: [asn1parse.c:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-336) · [asn1.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-354) · [LMX adapter: crypto.lm2:21743](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21743)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0161113dae0d593).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21855)

  Get the tag and length of the element. Check for the requested tag. Updates the pointer to immediately behind the tag and length.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG if the data does not start
  with the requested tag.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA if the ASN.1 element
  would end beyond `end.`
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the length is unparsable.

  **Call shape [`mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21855):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_tag(input_p input_end input_len input_tag)
  ```

  **C implementation:** [asn1parse.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-61)

  Source: [asn1.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-224) · [LMX adapter: crypto.lm2:21837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21837) · [asn1.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-245) · [LMX adapter: crypto.lm2:21837](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21837)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_abd6a5a53c27d32c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L23577)

  Free a heap-allocated linked list presentation of an ASN.1 sequence, including the first element.

  **Call shape [`mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L23577):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_sequence_free(input_seq)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  There are two common ways to manage the memory used for the representation
  of a parsed ASN.1 sequence:
  - Allocate a head node `mbedtls_asn1_sequence *head` with mbedtls_calloc().
  Pass this node as the `cur` argument to mbedtls_asn1_get_sequence_of().
  When you have finished processing the sequence,
  call mbedtls_asn1_sequence_free() on `head`.
  - Allocate a head node `mbedtls_asn1_sequence *head` in any manner,
  for example on the stack. Make sure that `head->next == NULL`.
  Pass `head` as the `cur` argument to mbedtls_asn1_get_sequence_of().
  When you have finished processing the sequence,
  call mbedtls_asn1_sequence_free() on `head->cur`,
  then free `head` itself in the appropriate manner.

  </details>

  **C implementation:** [asn1parse.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-293)

  Source: [asn1.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-405) · [LMX adapter: crypto.lm2:23571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23571) · [asn1.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-426) · [LMX adapter: crypto.lm2:23571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-23571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1b5ccad93a494b8b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L21400)

  Create or find a specific named_data entry for writing in a sequence or list based on the OID. If not already in there, a new entry is added to the head of the list.

  **Result:** A pointer to the new / existing entry on success.
  `NULL` if there was a memory allocation error.

  **Call shape [`mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L21400):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_store_named_data(input_list input_oid input_oid_len input_val input_val_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create or find a specific named_data entry for writing in a sequence or list based on the OID. If not already in there, a new entry is added to the head of the list.

  Warning: Destructive behaviour for the val data!

  </details>

  **C implementation:** [asn1write.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-376)

  Source: [asn1write.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-358) · [LMX adapter: crypto.lm2:21381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21381) · [asn1write.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-379) · [LMX adapter: crypto.lm2:21381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_019bd70f1832308e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21925)

  Traverse an ASN.1 SEQUENCE container and call a callback for each entry.

  **Result:** `0` if successful the entire ASN.1 SEQUENCE
  was traversed without parsing or callback errors.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH if the input
  contains extra data after a valid SEQUENCE
  of elements with an accepted tag.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG if the input starts
  with an ASN.1 SEQUENCE in which an element has a tag
  that is not accepted.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 SEQUENCE.
  A non-zero error code forwarded from the callback

  **Call shape [`mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L21925):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_traverse_sequence_of(input_p input_end input_tag_must_mask input_tag_must_val input_tag_may_mask input_tag_may_val input_cb input_ctx)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function checks that the input is a SEQUENCE of elements that
  each have a "must" tag, and calls a callback function on the elements
  that have a "may" tag.

  For example, to validate that the input is a SEQUENCE of `tag1` and call
  `cb` on each element, use
  ```
  mbedtls_asn1_traverse_sequence_of(&p, end, 0xff, tag1, 0, 0, cb, ctx);
  ```

  To validate that the input is a SEQUENCE of ANY and call `cb` on
  each element, use
  ```
  mbedtls_asn1_traverse_sequence_of(&p, end, 0, 0, 0, 0, cb, ctx);
  ```

  To validate that the input is a SEQUENCE of CHOICE {NULL, OCTET STRING}
  and call `cb` on each element that is an OCTET STRING, use
  ```
  mbedtls_asn1_traverse_sequence_of(&p, end, 0xfe, 0x04, 0xff, 0x04, cb, ctx);
  ```

  The callback is called on the elements with a "may" tag from left to
  right. If the input is not a valid SEQUENCE of elements with a "must" tag,
  the callback is called on the elements up to the leftmost point where
  the input is invalid.

  tag_may_val means that any tag will be considered,
  while a value of `0xFF` for `tag_may_mask` means
  that all tags with value different from `tag_may_val`
  will be ignored.
  cb in case the latter returns a non-zero value.

  Traverse an ASN.1 "SEQUENCE OF <tag>"
  and call a callback for each entry found.

  warning: This function is still experimental and may change
  at any time.

  </details>

  **C implementation:** [asn1parse.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-220)

  Source: [asn1parse.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-216) · [asn1.h:428](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1.h&lang=en#line-428) · [LMX adapter: crypto.lm2:21892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21892)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bf390e65ba85e87c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### ASN.1 writing

Writing encodes values with their tags and lengths into an output buffer.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `start` | P references the current output position and moves toward the beginning as data is written. Start supplies the lower bound; initially set p one past the available buffer. |
| `buf`, `size`, `text`, `text_len`, `oid`, `oid_len` | These are input bytes, text or a binary OID to encode. Size/text_len/oid_len specify source lengths in bytes. |
| `bits`, `tag`, `len` | Bits specifies input bit-string length in bits. Tag and len are ASN.1 tag and length values to write. |
| `X`, `val`, `boolean` | X is a nonnegative MPI; val is an integer, and boolean is 0 or 1. The value is encoded into the output buffer. |
| `par_len`, `has_par` | Par_len counts already written AlgorithmIdentifier parameter bytes. In the ext form, has_par = 0 requires par_len = 0; has_par = 1 with zero length writes NULL. |

The result is the byte count written or a negative error code. The next call continues from the updated p.

- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L21491)

  Write an AlgorithmIdentifier sequence in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L21491):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier(input_p input_start input_oid input_oid_len input_par_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-160)

  Source: [asn1write.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-138) · [LMX adapter: crypto.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21477) · [asn1write.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-153) · [LMX adapter: crypto.lm2:21477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21477)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_209ce75bffb2db15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L21513)

  Write an AlgorithmIdentifier sequence in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L21513):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier_ext(input_p input_start input_oid input_oid_len input_par_len input_has_par)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-167)

  Source: [asn1write.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-158) · [LMX adapter: crypto.lm2:21496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21496) · [asn1write.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-174) · [LMX adapter: crypto.lm2:21496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21496)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dd86e00f0e62aa6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21530)

  Write a bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21530):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bitstring(input_p input_start input_buf input_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-312)

  Source: [asn1write.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-302) · [LMX adapter: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21518) · [asn1write.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-316) · [LMX adapter: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_049f00d9df764666).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21582)

  Write a boolean tag (#MBEDTLS_ASN1_BOOLEAN) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L21582):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bool(input_p input_start input_boolean)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-188)

  Source: [asn1write.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-179) · [LMX adapter: crypto.lm2:21571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21571) · [asn1write.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-192) · [LMX adapter: crypto.lm2:21571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2a42ad638c5939c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21597)

  Write an enum tag (#MBEDTLS_ASN1_ENUMERATED) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L21597):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_enum(input_p input_start input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-231)

  Source: [asn1write.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-211) · [LMX adapter: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21586) · [asn1write.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-224) · [LMX adapter: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21586)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d7b893fdf773e2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L21450)

  Write a string in ASN.1 format using the IA5String string encoding tag (#MBEDTLS_ASN1_IA5_STRING).

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L21450):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_ia5_string(input_p input_start input_text input_text_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-262)

  Source: [asn1write.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-284) · [LMX adapter: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21436) · [asn1write.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-299) · [LMX adapter: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bc81f94eac8ec4fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L21606)

  Write an int tag (#MBEDTLS_ASN1_INTEGER) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L21606):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_int(input_p input_start input_val)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-226)

  Source: [asn1write.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-195) · [LMX adapter: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21586) · [asn1write.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-209) · [LMX adapter: crypto.lm2:21586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21586)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7fe02abff3278861).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L21871)

  Write a length field in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L21871):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_len(input_p input_start input_len)
  ```

  <a id="worked-capi_b433f1b00a1f97c1"></a>
  **LMX example · `mbedtls_asn1_write_len`**

  Compare the result of `mbedtls_asn1_write_len` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_asn1_write_len(p start len)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-24)

  Source: [asn1write.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-41) · [LMX adapter: crypto.lm2:21860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21860) · [asn1write.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-53) · [LMX adapter: crypto.lm2:21860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21860)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b433f1b00a1f97c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21643)

  Write an arbitrary-precision number (#MBEDTLS_ASN1_INTEGER) in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L21643):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_mpi(input_p input_start input_X)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-101)

  Source: [asn1write.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-89) · [LMX adapter: crypto.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21632) · [asn1write.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-103) · [LMX adapter: crypto.lm2:21632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21632)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_74b5929925d2d9f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21540)

  This function writes a named bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L21540):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_named_bitstring(input_p input_start input_buf input_bits)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  As stated in RFC 5280 Appendix B, trailing zeroes are
  omitted when encoding named bitstrings in DER.

  note: This function works backwards within the data buffer.

  </details>

  **C implementation:** [asn1write.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-268)

  Source: [asn1write.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-319) · [LMX adapter: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21518) · [asn1write.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-336) · [LMX adapter: crypto.lm2:21518](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21518)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6367514b60f3be5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L21414)

  Write a NULL tag (#MBEDTLS_ASN1_NULL) with zero data in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L21414):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_null(input_p input_start)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-142)

  Source: [asn1write.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-107) · [LMX adapter: crypto.lm2:21405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21405) · [asn1write.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-119) · [LMX adapter: crypto.lm2:21405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21405)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02463a0423024ea2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L21556)

  Write an octet string tag (#MBEDTLS_ASN1_OCTET_STRING) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L21556):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_octet_string(input_p input_start input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-341)

  Source: [asn1write.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-341) · [LMX adapter: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21544) · [asn1write.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-355) · [LMX adapter: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21544)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1ad0aa28cd5ed4d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L21432)

  Write an OID tag (#MBEDTLS_ASN1_OID) and data in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L21432):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_oid(input_p input_start input_oid input_oid_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-149)

  Source: [asn1write.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-121) · [LMX adapter: crypto.lm2:21419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21419) · [asn1write.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-135) · [LMX adapter: crypto.lm2:21419](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21419)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d5ac4e3b7fb8c0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L21461)

  Write a string in ASN.1 format using the PrintableString string encoding tag (#MBEDTLS_ASN1_PRINTABLE_STRING).

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L21461):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_printable_string(input_p input_start input_text input_text_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-255)

  Source: [asn1write.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-247) · [LMX adapter: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21436) · [asn1write.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-262) · [LMX adapter: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ed550740c13c556).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L21566)

  Write raw buffer data.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L21566):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_raw_buffer(input_p input_start input_buf input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-82)

  Source: [asn1write.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-72) · [LMX adapter: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21544) · [asn1write.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-85) · [LMX adapter: crypto.lm2:21544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21544)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b970276e9e5e49fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21887)

  Write an ASN.1 tag in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L21887):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tag(input_p input_start input_tag)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-56)

  Source: [asn1write.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-55) · [LMX adapter: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21876) · [asn1write.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-67) · [LMX adapter: crypto.lm2:21876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d8682c79d2e058ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L21627)

  Write a string in ASN.1 format using a specific string encoding tag.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L21627):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tagged_string(input_p input_start input_tag input_text input_text_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-236)

  Source: [asn1write.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-226) · [LMX adapter: crypto.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21611) · [asn1write.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-243) · [LMX adapter: crypto.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21611)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac3214a2165f23fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L21472)

  Write a UTF8 string in ASN.1 format using the UTF8String string encoding tag (#MBEDTLS_ASN1_UTF8_STRING).

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L21472):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_utf8_string(input_p input_start input_text input_text_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: This function works backwards in data buffer.

  </details>

  **C implementation:** [asn1write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-249)

  Source: [asn1write.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-266) · [LMX adapter: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21436) · [asn1write.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fasn1write.h&lang=en#line-281) · [LMX adapter: crypto.lm2:21436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-21436)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9aa234c4e33397a8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

### Text and binary representations

Conversions change the byte representation; the output buffer must hold the encoded value.

| Arguments | Meaning and use |
| --- | --- |
| `src`, `slen`, `dst`, `dlen`, `olen` | Input bytes and length; output buffer, capacity and written/required length for Mbed TLS Base64. In `get_oid_by_*`, `olen` receives the returned OID length. |
| `bin`, `bin_len`, `bin_maxlen`, `hex`, `hex_len`, `hex_maxlen`, `b64`, `b64_len`, `b64_maxlen` | Binary and text representations: encode reads `bin`, decode writes it. Lengths/capacities are bytes; decode writes the produced byte count to `bin_len`. |
| `ignore`, `hex_end`, `b64_end`, `variant` | `ignore` lists characters to skip; `*_end` receives the parse-end position. `variant` selects the Base64 alphabet and padding mode. |
| `ip`, `ip_len_`, `ip_maxlen` | `ip2bin` reads up to `ip_len_` bytes of IP text and writes 16 bytes to `bin`; IPv4 uses an IPv4-mapped representation. `bin2ip` reads 16 bytes and writes an `ip` string of capacity `ip_maxlen`. |
| `oid`, `oid_str`, `short_name`, `desc`, `grp_id`, `md_alg`, `pk_alg`, `ext_type`, `size` | OID and numeric OID text; `get_*` returns a name/description or algorithm identifier. `get_oid_by_*` performs the reverse conversion. `size` is output-text capacity or input `oid_str` length in `from_numeric_string`. |
| `ctx`, `header`, `footer`, `data`, `pwd`, `pwdlen`, `use_len` | PEM state, boundary strings and input text; `pwd`/`pwdlen` supply the password. `use_len` receives the consumed input byte count. |
| `der_data`, `der_len`, `buf`, `buf_len`, `buflen` | DER input and length for PEM writing; `buf` is output and `buf_len` its capacity. `pem_get_buffer` returns the internal buffer and writes its length to `buflen`. For OID formatting, `buf` receives text. |
| `verbose` | Enables self-test result output. |

- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L22041)

  Decode a base64-formatted buffer

  **Result:** 0 if successful, MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL, or
  MBEDTLS_ERR_BASE64_INVALID_CHARACTER if the input data is
  not correct. *olen is always updated to reflect the amount
  of data that has (or would have) been written.

  **Call shape [`mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L22041):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_decode(input_dst input_dlen input_olen input_src input_slen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Call this function with *dst = NULL or dlen = 0 to obtain
  the required buffer size in *olen

  </details>

  **C implementation:** [base64.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-128)

  Source: [base64.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=en#line-48) · [LMX adapter: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22024) · [base64.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=en#line-65) · [LMX adapter: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22024)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_64f8e213c87f1545).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L22054)

  Encode a buffer into base64 format

  **Result:** 0 if successful, or MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL.
  *olen is always updated to reflect the amount
  of data that has (or would have) been written.
  If that length cannot be represented, then no data is
  written to the buffer and *olen is set to the maximum
  length representable as a size_t.

  **Call shape [`mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L22054):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_encode(input_dst input_dlen input_olen input_src input_slen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: Call this function with dlen = 0 to obtain the
  required buffer size in *olen

  </details>

  **C implementation:** [base64.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-61)

  Source: [base64.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=en#line-26) · [LMX adapter: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22024) · [base64.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=en#line-45) · [LMX adapter: crypto.lm2:22024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-22024)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55baa4e72d26a738).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

  <a id="scenario-more_systems_mbedtls_base64"></a>
  **Represent binary bytes as Base64 text**

  Encode the bytes 00 FF 41 as Base64. First ask for the required capacity, including space for the terminating zero.

  ```lm3
  include: "../bindings/crypto.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_mbedtls.lm2"

  MoreSystemsMbedtlsBase64:
      return: int
      run:
          []uchar: binary := [0 255 65]
          [5]uchar: encoded
          [3]uchar: restored
          size_t:
              required := 0
              written := 0
          Standard\assert(crypto\mbedtls\mbedtls_base64_encode(0 0 @required @binary[0] 3) = MbedtlsNative\MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL())
          Standard\assert(required = 5)
          Standard\assert(crypto\mbedtls\mbedtls_base64_encode(@encoded[0] 5 @written @binary[0] 3) = 0)
          Standard\assert(written = 4 && Standard\memcmp(@encoded[0] "AP9B" 5) = 0)
          Standard\assert(crypto\mbedtls\mbedtls_base64_decode(@restored[0] 3 @written @encoded[0] 4) = 0)
          Standard\assert(written = 3 && Standard\memcmp(@restored[0] @binary[0] 3) = 0)
          []uchar: invalid := [65 36 57 66]
          Standard\assert(crypto\mbedtls\mbedtls_base64_decode(@restored[0] 3 @written @invalid[0] 4) = MbedtlsNative\MBEDTLS_ERR_BASE64_INVALID_CHARACTER())
          Standard\puts("Base64: 00 FF 41 -> AP9B -> 00 FF 41")
          return: 0
  ```

  The text is AP9B, and decoding restores all three bytes, including zero. An invalid $ character causes a decoding error.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mbedtls_base64.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mbedtls_base64.lm3&lang=en&ref=main#line-1)

- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10277)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L10277):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_self_test(input_verbose)
  ```

  **C implementation:** [base64.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-277)

  Source: [base64.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-274) · [base64.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fbase64.h&lang=en#line-69) · [LMX adapter: crypto.lm2:10263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-10263)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a9257ac33190176).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L15330)

  Translate a string containing a dotted-decimal representation of an ASN.1 OID into its encoded form (e.g. "1.2.840.113549" into "\x2A\x86\x48\x86\xF7\x0D"). On success, this function allocates oid->buf from the heap. It must be freed by the caller using mbedtls_free().

  **Result:** 0 if successful
  #MBEDTLS_ERR_ASN1_INVALID_DATA if `oid_str` does not
  represent a valid OID
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED if the function fails to
  allocate oid->buf

  **Call shape [`mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L15330):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_from_numeric_string(input_oid input_oid_str input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return the OID for the given x.y.z.... style numeric string

  </details>

  **C implementation:** [oid.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-1042)

  Source: [oid.c:1041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-1041) · [oid.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-498) · [LMX adapter: crypto.lm2:15316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-15316)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6364a6c70bd7babd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L13449)

  Translate an X.509 attribute type OID into the short name (e.g. the OID for an X520 Common Name into "CN")

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L13449):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_attr_short_name(input_oid input_short_name)
  ```

  **Macro-generated implementation:** [oid.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-259) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-527) · [LMX adapter: crypto.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13440) · [oid.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-536) · [LMX adapter: crypto.lm2:13440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13440)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f77a47511e6dec68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L13420)

  Translate certificate policies OID into description

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L13420):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_certificate_policies(input_oid input_desc)
  ```

  **Macro-generated implementation:** [oid.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-363) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-675) · [LMX adapter: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13411) · [oid.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-683) · [LMX adapter: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13411)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_552f12b1117706bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13548)

  Translate NamedCurve OID into an EC group identifier

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13548):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp(input_oid input_grp_id)
  ```

  **Macro-generated implementation:** [oid.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-618) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-561) · [LMX adapter: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13539) · [oid.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-569) · [LMX adapter: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_84c1ec87d474201e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13557)

  Translate AlgorithmIdentifier OID into an EC group identifier, for curves that are directly encoded at this level

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13557):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp_algid(input_oid input_grp_id)
  ```

  **Macro-generated implementation:** [oid.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-655) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-583) · [LMX adapter: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13539) · [oid.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-592) · [LMX adapter: crypto.lm2:13539](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13539)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c112fb61b8a173cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13571)

  Translate hash algorithm OID into md_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13571):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_alg(input_oid input_md_alg)
  ```

  **Macro-generated implementation:** [oid.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-795) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-653) · [LMX adapter: crypto.lm2:13562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13562) · [oid.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-661) · [LMX adapter: crypto.lm2:13562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9aa8dd7ed681759c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L13406)

  Translate an ASN.1 OID into its numeric representation (e.g. "\x2A\x86\x48\x86\xF7\x0D" into "1.2.840.113549")

  **Result:** Length of the string written (excluding final NULL) or
  MBEDTLS_ERR_OID_BUF_TOO_SMALL in case of error

  **Call shape [`mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L13406):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_numeric_string(input_buf input_size input_oid)
  ```

  <a id="worked-capi_24e946bc69923319"></a>
  **LMX example · `mbedtls_oid_get_numeric_string`**

  Compare the result of `mbedtls_oid_get_numeric_string` with a reference value `expected` of the same type.

  ```lm2
  int:
      observed := crypto\mbedtls\mbedtls_oid_get_numeric_string(buf size oid)
      matches := observed = expected
  ```

  The call runs once. On a mismatch both the actual and expected values remain available.

  <details>
  <summary>Details from the library documentation</summary>

  Return the x.y.z.... style numeric string for the given OID

  </details>

  **C implementation:** [oid.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-922)

  Source: [oid.c:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-921) · [oid.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-485) · [LMX adapter: crypto.lm2:13395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13395)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_24e946bc69923319).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L12224)

  Translate EC group identifier into NamedCurve OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L12224):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp(input_grp_id input_oid input_olen)
  ```

  **Macro-generated implementation:** [oid.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-619) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-571) · [LMX adapter: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12213) · [oid.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-580) · [LMX adapter: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bba7b195d54f33b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L12233)

  Translate EC group identifier into AlgorithmIdentifier OID, for curves that are directly encoded at this level

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L12233):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp_algid(input_grp_id input_oid input_olen)
  ```

  **Macro-generated implementation:** [oid.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-660) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-594) · [LMX adapter: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12213) · [oid.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-604) · [LMX adapter: crypto.lm2:12213](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12213)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_823b45cb8a8dc5d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L12327)

  Translate md_type into hash algorithm OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L12327):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_md(input_md_alg input_oid input_olen)
  ```

  **Macro-generated implementation:** [oid.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-796) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-685) · [LMX adapter: crypto.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12316) · [oid.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-694) · [LMX adapter: crypto.lm2:12316](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12316)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7245eba0c6310acc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12369)

  Translate pk_type into PublicKeyAlgorithm OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12369):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_pk_alg(input_pk_alg input_oid input_olen)
  ```

  **Macro-generated implementation:** [oid.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-528) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-548) · [LMX adapter: crypto.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12358) · [oid.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-557) · [LMX adapter: crypto.lm2:12358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b6ff0a4e7c60f98d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12415)

  Translate md_type and pk_type into SignatureAlgorithm OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L12415):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_sig_alg(input_pk_alg input_md_alg input_oid input_olen)
  ```

  **Macro-generated implementation:** [oid.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-490) · [macro body: oid.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-130)

  Source: [oid.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-630) · [LMX adapter: crypto.lm2:12402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12402) · [oid.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-640) · [LMX adapter: crypto.lm2:12402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-12402)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6cacabb1ef3a6150).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13630)

  Translate PublicKeyAlgorithm OID into pk_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13630):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pk_alg(input_oid input_pk_alg)
  ```

  **Macro-generated implementation:** [oid.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-527) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-538) · [LMX adapter: crypto.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13621) · [oid.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-546) · [LMX adapter: crypto.lm2:13621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13621)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1029407d261dba81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13616)

  Translate SignatureAlgorithm OID into md_type and pk_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13616):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg(input_oid input_md_alg input_pk_alg)
  ```

  **Macro-generated implementation:** [oid.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-483) · [macro body: oid.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-95)

  Source: [oid.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-608) · [LMX adapter: crypto.lm2:13605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13605) · [oid.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-617) · [LMX adapter: crypto.lm2:13605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13605)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_313c34db2456f6d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L13436)

  Translate SignatureAlgorithm OID into description

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L13436):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg_desc(input_oid input_desc)
  ```

  **Macro-generated implementation:** [oid.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-476) · [macro body: oid.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-68)

  Source: [oid.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-620) · [LMX adapter: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13411) · [oid.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-628) · [LMX adapter: crypto.lm2:13411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13411)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78797d337e9797a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L13520)

  Translate an X.509 extension OID into local values

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L13520):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_x509_ext_type(input_oid input_ext_type)
  ```

  **Macro-generated implementation:** [oid.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-328) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-517) · [LMX adapter: crypto.lm2:13511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13511) · [oid.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Foid.h&lang=en#line-525) · [LMX adapter: crypto.lm2:13511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-13511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93f804da50dfeef5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L24103)

  PEM context memory freeing

  **Call shape [`mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L24103):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_free(input_ctx)
  ```

  **C implementation:** [pem.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-485)

  Source: [pem.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-116) · [LMX adapter: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24098) · [pem.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-121) · [LMX adapter: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_73f196956a5fb40e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18910)

  Get the pointer to the decoded binary data in a PEM context.

  **Result:** A pointer to the decoded binary data.

  **Call shape [`mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18910):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_get_buffer(input_ctx input_buflen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: The returned pointer remains valid only until `ctx` is
  modified or freed.

  </details>

  **Implementation in header:** [pem.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-109) · [LMX adapter: crypto.lm2:18900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18900)

  Source: [pem.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-97) · [LMX adapter: crypto.lm2:18900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18900) · [pem.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-109) · [LMX adapter: crypto.lm2:18900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18900)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91ea9cf608d93a84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L24109)

  PEM context setup

  **Call shape [`mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L24109):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_init(input_ctx)
  ```

  **C implementation:** [pem.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-38)

  Source: [pem.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-59) · [LMX adapter: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24098) · [pem.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-64) · [LMX adapter: crypto.lm2:24098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-24098)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a6b3b118aa44d6e0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18895)

  Read a buffer for PEM information and store the resulting data into the specified context buffers.

  **Result:** 0 on success, or a specific PEM error code

  **Call shape [`mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L18895):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_read_buffer(input_ctx input_header input_footer input_data input_pwd input_pwdlen input_use_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  mbedtls_pem_read_buffer

  note: Attempts to check password correctness by verifying if
  the decrypted text starts with an ASN.1 sequence of
  appropriate length

  note: `mbedtls_pem_free` must be called on PEM context before
  the PEM context can be reused in another call to

  </details>

  **C implementation:** [pem.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-271)

  Source: [pem.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-66) · [LMX adapter: crypto.lm2:18876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18876) · [pem.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-92) · [LMX adapter: crypto.lm2:18876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-18876)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9563e1b47771793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L11941)

  Write a buffer of PEM information from a DER encoded buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL if `buf` isn't large
  enough to hold the PEM buffer. In  this case, `*olen` holds
  the required minimum size of `buf.`
  Another PEM or BASE64 error code on other kinds of failure.

  **Call shape [`mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L11941):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_write_buffer(input_header input_footer input_der_data input_der_len input_buf input_buf_len input_olen)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: You may pass `NULL` for `buf` and `0` for `buf_len`
  to request the length of the resulting PEM buffer in
  `*olen`.

  note: This function may be called with overlapping `der_data`
  and `buf` buffers.

  </details>

  **C implementation:** [pem.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-501)

  Source: [pem.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-125) · [LMX adapter: crypto.lm2:11920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11920) · [pem.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-151) · [LMX adapter: crypto.lm2:11920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-11920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_71fd5396efe61912).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6136)

  **Call shape [`sodium_base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6136):**

  ```lm2
  crypto\libsodium\base642bin(input_bin input_bin_maxlen input_b64 input_b64_len input_ignore input_bin_len input_b64_end input_variant)
  ```

  **C implementation:** [codecs.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-276)

  Source: [utils.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-98) · [LMX adapter: crypto.lm2:6117](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6117)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c6f8421c3e9b7cc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L2759)

  **Call shape [`sodium_base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L2759):**

  ```lm2
  crypto\libsodium\base64_encoded_len(input_bin_len input_variant)
  ```

  **C implementation:** [codecs.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-174)

  Source: [utils.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-91) · [LMX adapter: crypto.lm2:2752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2752)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_877015e106ee25e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2678)

  **Call shape [`sodium_bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2678):**

  ```lm2
  crypto\libsodium\bin2base64(input_b64 input_b64_maxlen input_bin input_bin_len input_variant)
  ```

  **C implementation:** [codecs.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-185)

  Source: [utils.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-94) · [LMX adapter: crypto.lm2:2665](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2665)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_81e4990d27c77c73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2660)

  Derived from original code by CodesInChaos

  **Call shape [`sodium_bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2660):**

  ```lm2
  crypto\libsodium\bin2hex(input_hex input_hex_maxlen input_bin input_bin_len)
  ```

  **C implementation:** [codecs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-15)

  Source: [codecs.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-13) · [utils.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-62) · [LMX adapter: crypto.lm2:2648](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2648)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ee23b0a0163d6d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L2929)

  **Call shape [`sodium_bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L2929):**

  ```lm2
  crypto\libsodium\bin2ip(input_ip input_ip_maxlen input_bin)
  ```

  **C implementation:** [codecs.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-551)

  Source: [utils.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-107) · [LMX adapter: crypto.lm2:2920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-2920)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_67d48b9107110418).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6112)

  **Call shape [`sodium_hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6112):**

  ```lm2
  crypto\libsodium\hex2bin(input_bin input_bin_maxlen input_hex input_hex_len input_ignore input_bin_len input_hex_end)
  ```

  **C implementation:** [codecs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-42)

  Source: [utils.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-66) · [LMX adapter: crypto.lm2:6095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6095)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c902136004ea86d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6090)

  **Call shape [`sodium_ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6090):**

  ```lm2
  crypto\libsodium\ip2bin(input_bin input_ip input_ip_len_)
  ```

  **C implementation:** [codecs.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-485)

  Source: [utils.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Finclude%2Fsodium%2Futils.h&lang=en#line-103) · [LMX adapter: crypto.lm2:6081](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-6081)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2d54bcb671634013).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
