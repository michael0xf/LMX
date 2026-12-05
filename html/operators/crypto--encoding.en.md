# Encoding and parsing

Encoding and parsing — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

These methods convert representations of keys and binary data: ASN.1 describes structure, PEM adds a text envelope, and Base64 and hex encode bytes. Decoding reports the output length and any parse error.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | Authenticated encryption, hashing and secure-memory utilities. |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

<a id="purpose-encoding"></a>
## Encoding and parsing

### ASN.1 parsing

Parsing reads a tag and length followed by the value of the corresponding element.

- `crypto\mbedtls_asn1_find_named_data` — Find a specific named_data entry in a sequence or list based on the OID.
- `crypto\mbedtls_asn1_free_named_data`
- `crypto\mbedtls_asn1_free_named_data_list` — Free all entries in a mbedtls_asn1_named_data list.
- `crypto\mbedtls_asn1_free_named_data_list_shallow` — Free all shallow entries in a mbedtls_asn1_named_data list, but do not free internal pointer targets.
- `crypto\mbedtls_asn1_get_alg` — Retrieve an AlgorithmIdentifier ASN.1 sequence.
- `crypto\mbedtls_asn1_get_alg_null` — Retrieve an AlgorithmIdentifier ASN.1 sequence with NULL or no params.
- `crypto\mbedtls_asn1_get_bitstring` — Retrieve a bitstring ASN.1 tag and its value.
- `crypto\mbedtls_asn1_get_bitstring_null` — Retrieve a bitstring ASN.1 tag without unused bits and its value.
- `crypto\mbedtls_asn1_get_bool` — Retrieve a boolean ASN.1 tag and its value.
- `crypto\mbedtls_asn1_get_enum` — Retrieve an enumerated ASN.1 tag and its value.
- `crypto\mbedtls_asn1_get_int` — Retrieve an integer ASN.1 tag and its value.
- `crypto\mbedtls_asn1_get_len` — Get the length of an ASN.1 element.
- `crypto\mbedtls_asn1_get_mpi` — Retrieve an integer ASN.1 tag and its value.
- `crypto\mbedtls_asn1_get_sequence_of` — Parses and splits an ASN.1 "SEQUENCE OF <tag>".
- `crypto\mbedtls_asn1_get_tag` — Get the tag and length of the element.
- `crypto\mbedtls_asn1_sequence_free` — Free a heap-allocated linked list presentation of an ASN.1 sequence, including the first element.
- `crypto\mbedtls_asn1_store_named_data` — Create or find a specific named_data entry for writing in a sequence or list based on the OID.
- `crypto\mbedtls_asn1_traverse_sequence_of` — Traverse an ASN.1 SEQUENCE container and call a callback for each entry.

### ASN.1 writing

Writing encodes values with their tags and lengths into an output buffer.

- `crypto\mbedtls_asn1_write_algorithm_identifier` — Write an AlgorithmIdentifier sequence in ASN.1 format.
- `crypto\mbedtls_asn1_write_algorithm_identifier_ext` — Write an AlgorithmIdentifier sequence in ASN.1 format.
- `crypto\mbedtls_asn1_write_bitstring` — Write a bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.
- `crypto\mbedtls_asn1_write_bool` — Write a boolean tag (#MBEDTLS_ASN1_BOOLEAN) and value in ASN.1 format.
- `crypto\mbedtls_asn1_write_enum` — Write an enum tag (#MBEDTLS_ASN1_ENUMERATED) and value in ASN.1 format.
- `crypto\mbedtls_asn1_write_ia5_string` — Write a string in ASN.1 format using the IA5String string encoding tag (#MBEDTLS_ASN1_IA5_STRING).
- `crypto\mbedtls_asn1_write_int` — Write an int tag (#MBEDTLS_ASN1_INTEGER) and value in ASN.1 format.
- `crypto\mbedtls_asn1_write_len` — Write a length field in ASN.1 format.
- `crypto\mbedtls_asn1_write_mpi` — Write an arbitrary-precision number (#MBEDTLS_ASN1_INTEGER) in ASN.1 format.
- `crypto\mbedtls_asn1_write_named_bitstring` — This function writes a named bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.
- `crypto\mbedtls_asn1_write_null` — Write a NULL tag (#MBEDTLS_ASN1_NULL) with zero data in ASN.1 format.
- `crypto\mbedtls_asn1_write_octet_string` — Write an octet string tag (#MBEDTLS_ASN1_OCTET_STRING) and value in ASN.1 format.
- `crypto\mbedtls_asn1_write_oid` — Write an OID tag (#MBEDTLS_ASN1_OID) and data in ASN.1 format.
- `crypto\mbedtls_asn1_write_printable_string` — Write a string in ASN.1 format using the PrintableString string encoding tag (#MBEDTLS_ASN1_PRINTABLE_STRING).
- `crypto\mbedtls_asn1_write_raw_buffer` — Write raw buffer data.
- `crypto\mbedtls_asn1_write_tag` — Write an ASN.1 tag in ASN.1 format.
- `crypto\mbedtls_asn1_write_tagged_string` — Write a string in ASN.1 format using a specific string encoding tag.
- `crypto\mbedtls_asn1_write_utf8_string` — Write a UTF8 string in ASN.1 format using the UTF8String string encoding tag (#MBEDTLS_ASN1_UTF8_STRING).

### Text and binary representations

Conversions change the byte representation; the output buffer must hold the encoded value.

- `crypto\mbedtls_base64_decode` — Decode a base64-formatted buffer
- `crypto\mbedtls_base64_encode` — Encode a buffer into base64 format
- `crypto\mbedtls_base64_self_test`
- `crypto\mbedtls_oid_from_numeric_string` — Translate a string containing a dotted-decimal representation of an ASN.1 OID into its encoded form (e.g. "1.2.840.113549" into "\x2A\x86\x48\x86\xF7\x0D").
- `crypto\mbedtls_oid_get_attr_short_name` — Translate an X.509 attribute type OID into the short name (e.g. the OID for an X520 Common Name into "CN")
- `crypto\mbedtls_oid_get_certificate_policies` — Translate certificate policies OID into description
- `crypto\mbedtls_oid_get_ec_grp` — Translate NamedCurve OID into an EC group identifier
- `crypto\mbedtls_oid_get_ec_grp_algid` — Translate AlgorithmIdentifier OID into an EC group identifier, for curves that are directly encoded at this level
- `crypto\mbedtls_oid_get_md_alg` — Translate hash algorithm OID into md_type
- `crypto\mbedtls_oid_get_numeric_string` — Translate an ASN.1 OID into its numeric representation (e.g. "\x2A\x86\x48\x86\xF7\x0D" into "1.2.840.113549")
- `crypto\mbedtls_oid_get_oid_by_ec_grp` — Translate EC group identifier into NamedCurve OID
- `crypto\mbedtls_oid_get_oid_by_ec_grp_algid` — Translate EC group identifier into AlgorithmIdentifier OID, for curves that are directly encoded at this level
- `crypto\mbedtls_oid_get_oid_by_md` — Translate md_type into hash algorithm OID
- `crypto\mbedtls_oid_get_oid_by_pk_alg` — Translate pk_type into PublicKeyAlgorithm OID
- `crypto\mbedtls_oid_get_oid_by_sig_alg` — Translate md_type and pk_type into SignatureAlgorithm OID
- `crypto\mbedtls_oid_get_pk_alg` — Translate PublicKeyAlgorithm OID into pk_type
- `crypto\mbedtls_oid_get_sig_alg` — Translate SignatureAlgorithm OID into md_type and pk_type
- `crypto\mbedtls_oid_get_sig_alg_desc` — Translate SignatureAlgorithm OID into description
- `crypto\mbedtls_oid_get_x509_ext_type` — Translate an X.509 extension OID into local values
- `crypto\mbedtls_pem_free` — PEM context memory freeing
- `crypto\mbedtls_pem_get_buffer` — Get the pointer to the decoded binary data in a PEM context.
- `crypto\mbedtls_pem_init`
- `crypto\mbedtls_pem_read_buffer` — Read a buffer for PEM information and store the resulting data into the specified context buffers.
- `crypto\mbedtls_pem_write_buffer` — Write a buffer of PEM information from a DER encoded buffer.
- `crypto\sodium_base642bin`
- `crypto\sodium_base64_encoded_len`
- `crypto\sodium_bin2base64`
- `crypto\sodium_bin2hex`
- `crypto\sodium_bin2ip`
- `crypto\sodium_hex2bin`
- `crypto\sodium_ip2bin`

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
