# Encoding and parsing

Encoding and parsing — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

These methods convert representations of keys and binary data: ASN.1 describes structure, PEM adds a text envelope, and Base64 and hex encode bytes. Decoding reports the output length and any parse error.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2204) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lm2) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10863) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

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

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L14608)

  Find a specific named_data entry in a sequence or list based on the OID.

  **Result:** NULL if not found, or a pointer to the existing entry.

  **Call shape [`mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L14608):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_find_named_data(input_list input_oid input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-453)

  Source: [asn1.h:585](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L585) · [asn1.h:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L595)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a8fa03a87f232825).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L24472)

  Free a mbedtls_asn1_named_data entry

  **Call shape [`mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L24472):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data(input_entry)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-420)

  Source: [asn1.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L599) · [asn1.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L611)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6d5bea8b242b2231).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L25432)

  Free all entries in a mbedtls_asn1_named_data list.

  **Call shape [`mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L25432):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list(input_head)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-433)

  Source: [asn1.h:614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L614) · [asn1.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L622)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8c9b7fd7edc29831).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L24482)

  Free all shallow entries in a mbedtls_asn1_named_data list, but do not free internal pointer targets.

  **Call shape [`mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L24482):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_free_named_data_list_shallow(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-445)

  Source: [asn1.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L624) · [asn1.h:631](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L631)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_314a74a07d10da9f).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22749)

  Retrieve an AlgorithmIdentifier ASN.1 sequence. Updates the pointer to immediately behind the full AlgorithmIdentifier.

  **Result:** 0 if successful or a specific ASN.1 or MPI error code.

  **Call shape [`mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L22749):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg(input_p input_end input_alg input_params)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-351)

  Source: [asn1.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L546) · [asn1.h:562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d28b87d7ef15a641).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L22728)

  Retrieve an AlgorithmIdentifier ASN.1 sequence with NULL or no params. Updates the pointer to immediately behind the full AlgorithmIdentifier.

  **Result:** 0 if successful or a specific ASN.1 or MPI error code.

  **Call shape [`mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L22728):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_alg_null(input_p input_end input_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-399)

  Source: [asn1.h:566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L566) · [asn1.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L581)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7df1da18cc68ac4f).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22710)

  Retrieve a bitstring ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_LENGTH_MISMATCH if the input contains
  extra data after a valid BIT STRING.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 BIT STRING.

  **Call shape [`mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22710):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring(input_p input_end input_bs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-182)

  Source: [asn1.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L312) · [asn1.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L329)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d5bef2acae08c78a).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L22831)

  Retrieve a bitstring ASN.1 tag without unused bits and its value. Updates the pointer to the beginning of the bit/octet string.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_INVALID_DATA if the input starts with
  a valid BIT STRING with a nonzero number of unused bits.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 BIT STRING.

  **Call shape [`mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L22831):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bitstring_null(input_p input_end input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-271)

  Source: [asn1parse.c:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L268) · [asn1.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_26dcec48bcc7861b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22670)

  Retrieve a boolean ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 BOOLEAN.

  **Call shape [`mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22670):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_bool(input_p input_end input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-80)

  Source: [asn1.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L251) · [asn1.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ec2361df68e763cb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22681)

  Retrieve an enumerated ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 ENUMERATED.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the parsed value does
  not fit in an `int.`

  **Call shape [`mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22681):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_enum(input_p input_end input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-155)

  Source: [asn1.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L291) · [asn1.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_52b2099bf364df6c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L22692)

  Retrieve an integer ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the parsed value does
  not fit in an `int.`

  **Call shape [`mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L22692):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_int(input_p input_end input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-148)

  Source: [asn1.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L270) · [asn1.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a9de755443b8945e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L22843)

  Get the length of an ASN.1 element. Updates the pointer to immediately behind the length.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA if the ASN.1 element
  would end beyond `end.`
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the length is unparsable.

  **Call shape [`mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L22843):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_len(input_p input_end input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-28)

  Source: [asn1parse.c:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L25) · [asn1.h:202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e01732b891deb179).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22796)

  Retrieve an integer ASN.1 tag and its value. Updates the pointer to immediately behind the full tag.

  **Result:** 0 if successful.
  An ASN.1 error code if the input does not start with
  a valid ASN.1 INTEGER.
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the parsed value does
  not fit in an `int.`
  An MPI error code if the parsed value is too large.

  **Call shape [`mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22796):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_mpi(input_p input_end input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-163)

  Source: [asn1.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L523) · [asn1.h:541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d9b893ab901685d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22777)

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

  **Call shape [`mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22777):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_sequence_of(input_p input_end input_cur input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-339)

  Source: [asn1parse.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L336) · [asn1.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a0161113dae0d593).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22866)

  Get the tag and length of the element. Check for the requested tag. Updates the pointer to immediately behind the tag and length.

  **Result:** 0 if successful.
  #MBEDTLS_ERR_ASN1_UNEXPECTED_TAG if the data does not start
  with the requested tag.
  #MBEDTLS_ERR_ASN1_OUT_OF_DATA if the ASN.1 element
  would end beyond `end.`
  #MBEDTLS_ERR_ASN1_INVALID_LENGTH if the length is unparsable.

  **Call shape [`mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22866):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_get_tag(input_p input_end input_len input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-61)

  Source: [asn1.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L224) · [asn1.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_abd6a5a53c27d32c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L24493)

  Free a heap-allocated linked list presentation of an ASN.1 sequence, including the first element.

  **Call shape [`mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L24493):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_sequence_free(input_seq)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-293)

  Source: [asn1.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L405) · [asn1.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L426)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1b5ccad93a494b8b).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L22406)

  Create or find a specific named_data entry for writing in a sequence or list based on the OID. If not already in there, a new entry is added to the head of the list. Warning: Destructive behaviour for the val data!

  **Result:** A pointer to the new / existing entry on success.
  `NULL` if there was a memory allocation error.

  **Call shape [`mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L22406):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_store_named_data(input_list input_oid input_oid_len input_val input_val_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-376)

  Source: [asn1write.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L358) · [asn1write.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_019bd70f1832308e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22939)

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

  **Call shape [`mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L22939):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_traverse_sequence_of(input_p input_end input_tag_must_mask input_tag_must_val input_tag_may_mask input_tag_may_val input_cb input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1parse.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1parse.c&lang=en#line-220)

  Source: [asn1parse.c:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/asn1parse.c#L216) · [asn1.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1.h#L428)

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

- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L22498)

  Write an AlgorithmIdentifier sequence in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L22498):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier(input_p input_start input_oid input_oid_len input_par_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-160)

  Source: [asn1write.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L138) · [asn1write.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_209ce75bffb2db15).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L22521)

  Write an AlgorithmIdentifier sequence in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L22521):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_algorithm_identifier_ext(input_p input_start input_oid input_oid_len input_par_len input_has_par)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-167)

  Source: [asn1write.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L158) · [asn1write.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L174)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1dd86e00f0e62aa6).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22539)

  Write a bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22539):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bitstring(input_p input_start input_buf input_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-312)

  Source: [asn1write.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L302) · [asn1write.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L316)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_049f00d9df764666).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22592)

  Write a boolean tag (#MBEDTLS_ASN1_BOOLEAN) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L22592):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_bool(input_p input_start input_boolean)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-188)

  Source: [asn1write.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L179) · [asn1write.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_2a42ad638c5939c7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22607)

  Write an enum tag (#MBEDTLS_ASN1_ENUMERATED) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L22607):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_enum(input_p input_start input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-231)

  Source: [asn1write.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L211) · [asn1write.h:224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L224)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8d7b893fdf773e2e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L22456)

  Write a string in ASN.1 format using the IA5String string encoding tag (#MBEDTLS_ASN1_IA5_STRING).

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L22456):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_ia5_string(input_p input_start input_text input_text_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-262)

  Source: [asn1write.h:284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L284) · [asn1write.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L299)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bc81f94eac8ec4fa).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L22616)

  Write an int tag (#MBEDTLS_ASN1_INTEGER) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L22616):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_int(input_p input_start input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-226)

  Source: [asn1write.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L195) · [asn1write.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L209)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7fe02abff3278861).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L22882)

  Write a length field in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L22882):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_len(input_p input_start input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-24)

  Source: [asn1write.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L41) · [asn1write.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L53)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b433f1b00a1f97c1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22653)

  Write an arbitrary-precision number (#MBEDTLS_ASN1_INTEGER) in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L22653):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_mpi(input_p input_start input_X)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-101)

  Source: [asn1write.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L89) · [asn1write.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_74b5929925d2d9f2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22549)

  This function writes a named bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L22549):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_named_bitstring(input_p input_start input_buf input_bits)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-268)

  Source: [asn1write.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L319) · [asn1write.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6367514b60f3be5b).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L22420)

  Write a NULL tag (#MBEDTLS_ASN1_NULL) with zero data in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L22420):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_null(input_p input_start)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-142)

  Source: [asn1write.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L107) · [asn1write.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_02463a0423024ea2).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L22566)

  Write an octet string tag (#MBEDTLS_ASN1_OCTET_STRING) and value in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L22566):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_octet_string(input_p input_start input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-341)

  Source: [asn1write.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L341) · [asn1write.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1ad0aa28cd5ed4d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L22438)

  Write an OID tag (#MBEDTLS_ASN1_OID) and data in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L22438):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_oid(input_p input_start input_oid input_oid_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-149)

  Source: [asn1write.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L121) · [asn1write.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7d5ac4e3b7fb8c0e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L22467)

  Write a string in ASN.1 format using the PrintableString string encoding tag (#MBEDTLS_ASN1_PRINTABLE_STRING).

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L22467):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_printable_string(input_p input_start input_text input_text_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-255)

  Source: [asn1write.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L247) · [asn1write.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L262)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8ed550740c13c556).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L22576)

  Write raw buffer data.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L22576):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_raw_buffer(input_p input_start input_buf input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-82)

  Source: [asn1write.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L72) · [asn1write.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L85)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b970276e9e5e49fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22898)

  Write an ASN.1 tag in ASN.1 format.

  **Result:** The number of bytes written to `p` on success.
  A negative `MBEDTLS_ERR_ASN1_XXX` error code on failure.

  **Call shape [`mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L22898):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tag(input_p input_start input_tag)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-56)

  Source: [asn1write.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L55) · [asn1write.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_d8682c79d2e058ea).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L22637)

  Write a string in ASN.1 format using a specific string encoding tag.

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L22637):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_tagged_string(input_p input_start input_tag input_text input_text_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-236)

  Source: [asn1write.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L226) · [asn1write.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L243)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_ac3214a2165f23fc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L22478)

  Write a UTF8 string in ASN.1 format using the UTF8String string encoding tag (#MBEDTLS_ASN1_UTF8_STRING).

  **Result:** The number of bytes written to `p` on success.
  A negative error code on failure.

  **Call shape [`mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L22478):**

  ```lm2
  crypto\mbedtls\mbedtls_asn1_write_utf8_string(input_p input_start input_text input_text_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [asn1write.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fasn1write.c&lang=en#line-249)

  Source: [asn1write.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L266) · [asn1write.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/asn1write.h#L281)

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

- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L23056)

  Decode a base64-formatted buffer

  **Result:** 0 if successful, MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL, or
  MBEDTLS_ERR_BASE64_INVALID_CHARACTER if the input data is
  not correct. *olen is always updated to reflect the amount
  of data that has (or would have) been written.

  **Call shape [`mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L23056):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_decode(input_dst input_dlen input_olen input_src input_slen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [base64.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-128)

  Source: [base64.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L48) · [base64.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_64f8e213c87f1545).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L23069)

  Encode a buffer into base64 format

  **Result:** 0 if successful, or MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL.
  *olen is always updated to reflect the amount
  of data that has (or would have) been written.
  If that length cannot be represented, then no data is
  written to the buffer and *olen is set to the maximum
  length representable as a size_t.

  **Call shape [`mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L23069):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_encode(input_dst input_dlen input_olen input_src input_slen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [base64.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-61)

  Source: [base64.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L26) · [base64.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_55baa4e72d26a738).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11513)

  Checkup routine

  **Result:** 0 if successful, or 1 if the test failed

  **Call shape [`mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L11513):**

  ```lm2
  crypto\mbedtls\mbedtls_base64_self_test(input_verbose)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [base64.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fbase64.c&lang=en#line-277)

  Source: [base64.c:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/base64.c#L274) · [base64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/base64.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_8a9257ac33190176).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L16303)

  Translate a string containing a dotted-decimal representation of an ASN.1 OID into its encoded form (e.g. "1.2.840.113549" into "\x2A\x86\x48\x86\xF7\x0D"). On success, this function allocates oid->buf from the heap. It must be freed by the caller using mbedtls_free().

  **Result:** 0 if successful
  #MBEDTLS_ERR_ASN1_INVALID_DATA if `oid_str` does not
  represent a valid OID
  #MBEDTLS_ERR_ASN1_ALLOC_FAILED if the function fails to
  allocate oid->buf

  **Call shape [`mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L16303):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_from_numeric_string(input_oid input_oid_str input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [oid.c:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-1042)

  Source: [oid.c:1041](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/oid.c#L1041) · [oid.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L498)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6364a6c70bd7babd).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L14411)

  Translate an X.509 attribute type OID into the short name (e.g. the OID for an X520 Common Name into "CN")

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L14411):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_attr_short_name(input_oid input_short_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-259) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L527) · [oid.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_f77a47511e6dec68).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L14382)

  Translate certificate policies OID into description

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L14382):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_certificate_policies(input_oid input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-363) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:675](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L675) · [oid.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L683)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_552f12b1117706bb).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L14510)

  Translate NamedCurve OID into an EC group identifier

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L14510):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp(input_oid input_grp_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-618) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L561) · [oid.h:569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L569)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_84c1ec87d474201e).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L14519)

  Translate AlgorithmIdentifier OID into an EC group identifier, for curves that are directly encoded at this level

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L14519):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_ec_grp_algid(input_oid input_grp_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-655) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:583](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L583) · [oid.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_c112fb61b8a173cc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14533)

  Translate hash algorithm OID into md_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14533):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_md_alg(input_oid input_md_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-795) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L653) · [oid.h:661](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L661)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_9aa8dd7ed681759c).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L14368)

  Translate an ASN.1 OID into its numeric representation (e.g. "\x2A\x86\x48\x86\xF7\x0D" into "1.2.840.113549")

  **Result:** Length of the string written (excluding final NULL) or
  MBEDTLS_ERR_OID_BUF_TOO_SMALL in case of error

  **Call shape [`mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L14368):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_numeric_string(input_buf input_size input_oid)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [oid.c:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-922)

  Source: [oid.c:921](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/library/oid.c#L921) · [oid.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L485)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_24e946bc69923319).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13186)

  Translate EC group identifier into NamedCurve OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L13186):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp(input_grp_id input_oid input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-619) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L571) · [oid.h:580](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L580)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_bba7b195d54f33b3).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13195)

  Translate EC group identifier into AlgorithmIdentifier OID, for curves that are directly encoded at this level

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L13195):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_ec_grp_algid(input_grp_id input_oid input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-660) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L594) · [oid.h:604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L604)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_823b45cb8a8dc5d8).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L13289)

  Translate md_type into hash algorithm OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L13289):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_md(input_md_alg input_oid input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-796) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L685) · [oid.h:694](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L694)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_7245eba0c6310acc).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13331)

  Translate pk_type into PublicKeyAlgorithm OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13331):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_pk_alg(input_pk_alg input_oid input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-528) · [macro body: oid.c:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-111)

  Source: [oid.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L548) · [oid.h:557](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L557)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_b6ff0a4e7c60f98d).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13377)

  Translate md_type and pk_type into SignatureAlgorithm OID

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L13377):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_oid_by_sig_alg(input_pk_alg input_md_alg input_oid input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-490) · [macro body: oid.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-130)

  Source: [oid.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L630) · [oid.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_6cacabb1ef3a6150).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14592)

  Translate PublicKeyAlgorithm OID into pk_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14592):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_pk_alg(input_oid input_pk_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-527) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L538) · [oid.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L546)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_1029407d261dba81).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14578)

  Translate SignatureAlgorithm OID into md_type and pk_type

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L14578):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg(input_oid input_md_alg input_pk_alg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-483) · [macro body: oid.c:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-95)

  Source: [oid.h:608](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L608) · [oid.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L617)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_313c34db2456f6d7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L14398)

  Translate SignatureAlgorithm OID into description

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L14398):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_sig_alg_desc(input_oid input_desc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-476) · [macro body: oid.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-68)

  Source: [oid.h:620](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L620) · [oid.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L628)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_78797d337e9797a4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L14482)

  Translate an X.509 extension OID into local values

  **Result:** 0 if successful, or MBEDTLS_ERR_OID_NOT_FOUND

  **Call shape [`mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L14482):**

  ```lm2
  crypto\mbedtls\mbedtls_oid_get_x509_ext_type(input_oid input_ext_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Macro-generated implementation:** [oid.c:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-328) · [macro body: oid.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Foid.c&lang=en#line-82)

  Source: [oid.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L517) · [oid.h:525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/oid.h#L525)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_93f804da50dfeef5).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: X.509](https://en.wikipedia.org/wiki/X.509) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L25018)

  PEM context memory freeing

  **Call shape [`mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L25018):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_free(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pem.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-485)

  Source: [pem.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L116) · [pem.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_73f196956a5fb40e).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19908)

  Get the pointer to the decoded binary data in a PEM context.

  **Result:** A pointer to the decoded binary data.

  **Call shape [`mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19908):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_get_buffer(input_ctx input_buflen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [pem.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Finclude%2Fmbedtls%2Fpem.h&lang=en#line-109)

  Source: [pem.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L97) · [pem.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_91ea9cf608d93a84).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L25024)

  PEM context setup

  **Call shape [`mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L25024):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_init(input_ctx)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pem.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-38)

  Source: [pem.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L59) · [pem.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L64)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_a6b3b118aa44d6e0).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19893)

  Read a buffer for PEM information and store the resulting data into the specified context buffers.

  **Result:** 0 on success, or a specific PEM error code

  **Call shape [`mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L19893):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_read_buffer(input_ctx input_header input_footer input_data input_pwd input_pwdlen input_use_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pem.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-271)

  Source: [pem.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L66) · [pem.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_e9563e1b47771793).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L12900)

  Write a buffer of PEM information from a DER encoded buffer.

  **Result:** `0` on success.
  #MBEDTLS_ERR_BASE64_BUFFER_TOO_SMALL if `buf` isn't large
  enough to hold the PEM buffer. In  this case, `*olen` holds
  the required minimum size of `buf.`
  Another PEM or BASE64 error code on other kinds of failure.

  **Call shape [`mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L12900):**

  ```lm2
  crypto\mbedtls\mbedtls_pem_write_buffer(input_header input_footer input_der_data input_der_len input_buf input_buf_len input_olen)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pem.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmbedtls%2Flibrary%2Fpem.c&lang=en#line-501)

  Source: [pem.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L125) · [pem.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mbedtls/include/mbedtls/pem.h#L151)

  [Full method reference](../../docs/core_catalog/bindings/help/base_mbedtls.md#method-capi_71fd5396efe61912).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: Mbed TLS](https://en.wikipedia.org/wiki/Mbed_TLS) · [Repository: mbedtls](https://github.com/Mbed-TLS/mbedtls)

- [`crypto\base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6493)

  **Call shape [`sodium_base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L6493):**

  ```lm2
  crypto\libsodium\base642bin(input_bin input_bin_maxlen input_b64 input_b64_len input_ignore input_bin_len input_b64_end input_variant)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-276)

  Source: [utils.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L98)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c6f8421c3e9b7cc4).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L3070)

  **Call shape [`sodium_base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L3070):**

  ```lm2
  crypto\libsodium\base64_encoded_len(input_bin_len input_variant)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-174)

  Source: [utils.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_877015e106ee25e7).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2988)

  **Call shape [`sodium_bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L2988):**

  ```lm2
  crypto\libsodium\bin2base64(input_b64 input_b64_maxlen input_bin input_bin_len input_variant)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-185)

  Source: [utils.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L94)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_81e4990d27c77c73).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2970)

  Derived from original code by CodesInChaos

  **Call shape [`sodium_bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L2970):**

  ```lm2
  crypto\libsodium\bin2hex(input_hex input_hex_maxlen input_bin input_bin_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-15)

  Source: [codecs.c:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/sodium/codecs.c#L13) · [utils.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_7ee23b0a0163d6d9).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L3245)

  **Call shape [`sodium_bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L3245):**

  ```lm2
  crypto\libsodium\bin2ip(input_ip input_ip_maxlen input_bin)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-551)

  Source: [utils.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_67d48b9107110418).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6469)

  **Call shape [`sodium_hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6469):**

  ```lm2
  crypto\libsodium\hex2bin(input_bin input_bin_maxlen input_hex input_hex_len input_ignore input_bin_len input_hex_end)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-42)

  Source: [utils.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L66)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_c902136004ea86d1).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

- [`crypto\ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6447)

  **Call shape [`sodium_ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L6447):**

  ```lm2
  crypto\libsodium\ip2bin(input_bin input_ip input_ip_len_)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [codecs.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibsodium%2Fsrc%2Flibsodium%2Fsodium%2Fcodecs.c&lang=en#line-485)

  Source: [utils.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/libsodium/src/libsodium/include/sodium/utils.h#L103)

  [Full method reference](../../docs/core_catalog/bindings/help/base_libsodium.md#method-capi_2d54bcb671634013).

  **Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: NaCl (software)](https://en.wikipedia.org/wiki/NaCl_%28software%29) · [Repository: libsodium](https://github.com/jedisct1/libsodium)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
