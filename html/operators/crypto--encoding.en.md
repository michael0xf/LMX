# Encoding and parsing

Encoding and parsing — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto`.

These methods convert representations of keys and binary data: ASN.1 describes structure, PEM adds a text envelope, and Base64 and hex encode bytes. Decoding reports the output length and any parse error.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L2226) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/crypto.lm2#L10650) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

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

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L28189) — Find a specific named_data entry in a sequence or list based on the OID.
- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L28190)
- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/bindings/crypto.lm2#L28191) — Free all entries in a mbedtls_asn1_named_data list.
- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/bindings/crypto.lm2#L28192) — Free all shallow entries in a mbedtls_asn1_named_data list, but do not free internal pointer targets.
- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28193) — Retrieve an AlgorithmIdentifier ASN.1 sequence.
- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/bindings/crypto.lm2#L28194) — Retrieve an AlgorithmIdentifier ASN.1 sequence with NULL or no params.
- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L28195) — Retrieve a bitstring ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/bindings/crypto.lm2#L28196) — Retrieve a bitstring ASN.1 tag without unused bits and its value.
- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/bindings/crypto.lm2#L28197) — Retrieve a boolean ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/bindings/crypto.lm2#L28198) — Retrieve an enumerated ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/bindings/crypto.lm2#L28199) — Retrieve an integer ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/bindings/crypto.lm2#L28200) — Get the length of an ASN.1 element.
- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L28201) — Retrieve an integer ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L28202) — Parses and splits an ASN.1 "SEQUENCE OF <tag>".
- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28203) — Get the tag and length of the element.
- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/bindings/crypto.lm2#L28204) — Free a heap-allocated linked list presentation of an ASN.1 sequence, including the first element.
- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/bindings/crypto.lm2#L28205) — Create or find a specific named_data entry for writing in a sequence or list based on the OID.
- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/bindings/crypto.lm2#L28206) — Traverse an ASN.1 SEQUENCE container and call a callback for each entry.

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

- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/bindings/crypto.lm2#L28207) — Write an AlgorithmIdentifier sequence in ASN.1 format.
- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/bindings/crypto.lm2#L28208) — Write an AlgorithmIdentifier sequence in ASN.1 format.
- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L28209) — Write a bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/bindings/crypto.lm2#L28210) — Write a boolean tag (#MBEDTLS_ASN1_BOOLEAN) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/bindings/crypto.lm2#L28211) — Write an enum tag (#MBEDTLS_ASN1_ENUMERATED) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/bindings/crypto.lm2#L28212) — Write a string in ASN.1 format using the IA5String string encoding tag (#MBEDTLS_ASN1_IA5_STRING).
- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/bindings/crypto.lm2#L28213) — Write an int tag (#MBEDTLS_ASN1_INTEGER) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/bindings/crypto.lm2#L28214) — Write a length field in ASN.1 format.
- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/bindings/crypto.lm2#L28215) — Write an arbitrary-precision number (#MBEDTLS_ASN1_INTEGER) in ASN.1 format.
- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/bindings/crypto.lm2#L28216) — This function writes a named bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/bindings/crypto.lm2#L28217) — Write a NULL tag (#MBEDTLS_ASN1_NULL) with zero data in ASN.1 format.
- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/bindings/crypto.lm2#L28218) — Write an octet string tag (#MBEDTLS_ASN1_OCTET_STRING) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/bindings/crypto.lm2#L28219) — Write an OID tag (#MBEDTLS_ASN1_OID) and data in ASN.1 format.
- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/bindings/crypto.lm2#L28220) — Write a string in ASN.1 format using the PrintableString string encoding tag (#MBEDTLS_ASN1_PRINTABLE_STRING).
- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28221) — Write raw buffer data.
- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/bindings/crypto.lm2#L28222) — Write an ASN.1 tag in ASN.1 format.
- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/bindings/crypto.lm2#L28223) — Write a string in ASN.1 format using a specific string encoding tag.
- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/bindings/crypto.lm2#L28224) — Write a UTF8 string in ASN.1 format using the UTF8String string encoding tag (#MBEDTLS_ASN1_UTF8_STRING).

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

- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/bindings/crypto.lm2#L28225) — Decode a base64-formatted buffer
- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/bindings/crypto.lm2#L28226) — Encode a buffer into base64 format
- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/bindings/crypto.lm2#L28227)
- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L28604) — Translate a string containing a dotted-decimal representation of an ASN.1 OID into its encoded form (e.g. "1.2.840.113549" into "\x2A\x86\x48\x86\xF7\x0D").
- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/bindings/crypto.lm2#L28605) — Translate an X.509 attribute type OID into the short name (e.g. the OID for an X520 Common Name into "CN")
- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/bindings/crypto.lm2#L28606) — Translate certificate policies OID into description
- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L28608) — Translate NamedCurve OID into an EC group identifier
- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L28609) — Translate AlgorithmIdentifier OID into an EC group identifier, for curves that are directly encoded at this level
- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28611) — Translate hash algorithm OID into md_type
- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/bindings/crypto.lm2#L28613) — Translate an ASN.1 OID into its numeric representation (e.g. "\x2A\x86\x48\x86\xF7\x0D" into "1.2.840.113549")
- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/bindings/crypto.lm2#L28614) — Translate EC group identifier into NamedCurve OID
- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/bindings/crypto.lm2#L28615) — Translate EC group identifier into AlgorithmIdentifier OID, for curves that are directly encoded at this level
- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/bindings/crypto.lm2#L28616) — Translate md_type into hash algorithm OID
- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28617) — Translate pk_type into PublicKeyAlgorithm OID
- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28618) — Translate md_type and pk_type into SignatureAlgorithm OID
- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28619) — Translate PublicKeyAlgorithm OID into pk_type
- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/bindings/crypto.lm2#L28621) — Translate SignatureAlgorithm OID into md_type and pk_type
- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/bindings/crypto.lm2#L28622) — Translate SignatureAlgorithm OID into description
- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/bindings/crypto.lm2#L28623) — Translate an X.509 extension OID into local values
- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/bindings/crypto.lm2#L28624) — PEM context memory freeing
- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28625) — Get the pointer to the decoded binary data in a PEM context.
- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/bindings/crypto.lm2#L28626)
- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28627) — Read a buffer for PEM information and store the resulting data into the specified context buffers.
- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/bindings/crypto.lm2#L28628) — Write a buffer of PEM information from a DER encoded buffer.
- [`crypto\base642bin`](../../docs/core_catalog/bindings/crypto.lm2#L27369)
- [`crypto\base64_encoded_len`](../../docs/core_catalog/bindings/crypto.lm2#L27370)
- [`crypto\bin2base64`](../../docs/core_catalog/bindings/crypto.lm2#L27371)
- [`crypto\bin2hex`](../../docs/core_catalog/bindings/crypto.lm2#L27372)
- [`crypto\bin2ip`](../../docs/core_catalog/bindings/crypto.lm2#L27373)
- [`crypto\hex2bin`](../../docs/core_catalog/bindings/crypto.lm2#L28157)
- [`crypto\ip2bin`](../../docs/core_catalog/bindings/crypto.lm2#L28160)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
