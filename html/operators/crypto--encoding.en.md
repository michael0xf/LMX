# Encoding and parsing

Encoding and parsing — the libsodium and Mbed TLS libraries.

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)

Group: `crypto`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| libsodium | [Help](../../docs/core_catalog/bindings/base_libsodium.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_libsodium.lm3) | [Catalog](../../docs/core_catalog/catalog/base_libsodium.lmx) |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | [Catalog](../../docs/core_catalog/catalog/base_mbedtls.lmx) |

<a id="purpose-encoding"></a>
## Encoding and parsing

- [`crypto\mbedtls_asn1_find_named_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L395) — Find a specific named_data entry in a sequence or list based on the OID.
- [`crypto\mbedtls_asn1_free_named_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L396)
- [`crypto\mbedtls_asn1_free_named_data_list`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L397) — Free all entries in a mbedtls_asn1_named_data list.
- [`crypto\mbedtls_asn1_free_named_data_list_shallow`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L398) — Free all shallow entries in a mbedtls_asn1_named_data list, but do not free internal pointer targets.
- [`crypto\mbedtls_asn1_get_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L399) — Retrieve an AlgorithmIdentifier ASN.1 sequence.
- [`crypto\mbedtls_asn1_get_alg_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L400) — Retrieve an AlgorithmIdentifier ASN.1 sequence with NULL or no params.
- [`crypto\mbedtls_asn1_get_bitstring`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L401) — Retrieve a bitstring ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_bitstring_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L402) — Retrieve a bitstring ASN.1 tag without unused bits and its value.
- [`crypto\mbedtls_asn1_get_bool`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L403) — Retrieve a boolean ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_enum`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L404) — Retrieve an enumerated ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L405) — Retrieve an integer ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L406) — Get the length of an ASN.1 element.
- [`crypto\mbedtls_asn1_get_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L407) — Retrieve an integer ASN.1 tag and its value.
- [`crypto\mbedtls_asn1_get_sequence_of`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L408) — Parses and splits an ASN.1 "SEQUENCE OF <tag>".
- [`crypto\mbedtls_asn1_get_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L409) — Get the tag and length of the element.
- [`crypto\mbedtls_asn1_sequence_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L410) — Free a heap-allocated linked list presentation of an ASN.1 sequence, including the first element.
- [`crypto\mbedtls_asn1_store_named_data`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L411) — Create or find a specific named_data entry for writing in a sequence or list based on the OID.
- [`crypto\mbedtls_asn1_traverse_sequence_of`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L412) — Traverse an ASN.1 SEQUENCE container and call a callback for each entry.
- [`crypto\mbedtls_asn1_write_algorithm_identifier`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L413) — Write an AlgorithmIdentifier sequence in ASN.1 format.
- [`crypto\mbedtls_asn1_write_algorithm_identifier_ext`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L414) — Write an AlgorithmIdentifier sequence in ASN.1 format.
- [`crypto\mbedtls_asn1_write_bitstring`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L415) — Write a bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_bool`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L416) — Write a boolean tag (#MBEDTLS_ASN1_BOOLEAN) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_enum`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L417) — Write an enum tag (#MBEDTLS_ASN1_ENUMERATED) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_ia5_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L418) — Write a string in ASN.1 format using the IA5String string encoding tag (#MBEDTLS_ASN1_IA5_STRING).
- [`crypto\mbedtls_asn1_write_int`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L419) — Write an int tag (#MBEDTLS_ASN1_INTEGER) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_len`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L420) — Write a length field in ASN.1 format.
- [`crypto\mbedtls_asn1_write_mpi`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L421) — Write an arbitrary-precision number (#MBEDTLS_ASN1_INTEGER) in ASN.1 format.
- [`crypto\mbedtls_asn1_write_named_bitstring`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L422) — This function writes a named bitstring tag (#MBEDTLS_ASN1_BIT_STRING) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_null`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L423) — Write a NULL tag (#MBEDTLS_ASN1_NULL) with zero data in ASN.1 format.
- [`crypto\mbedtls_asn1_write_octet_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L424) — Write an octet string tag (#MBEDTLS_ASN1_OCTET_STRING) and value in ASN.1 format.
- [`crypto\mbedtls_asn1_write_oid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L425) — Write an OID tag (#MBEDTLS_ASN1_OID) and data in ASN.1 format.
- [`crypto\mbedtls_asn1_write_printable_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L426) — Write a string in ASN.1 format using the PrintableString string encoding tag (#MBEDTLS_ASN1_PRINTABLE_STRING).
- [`crypto\mbedtls_asn1_write_raw_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L427) — Write raw buffer data.
- [`crypto\mbedtls_asn1_write_tag`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L428) — Write an ASN.1 tag in ASN.1 format.
- [`crypto\mbedtls_asn1_write_tagged_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L429) — Write a string in ASN.1 format using a specific string encoding tag.
- [`crypto\mbedtls_asn1_write_utf8_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L430) — Write a UTF8 string in ASN.1 format using the UTF8String string encoding tag (#MBEDTLS_ASN1_UTF8_STRING).
- [`crypto\mbedtls_base64_decode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L431) — Decode a base64-formatted buffer
- [`crypto\mbedtls_base64_encode`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L432) — Encode a buffer into base64 format
- [`crypto\mbedtls_base64_self_test`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L433)
- [`crypto\mbedtls_oid_from_numeric_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L852) — Translate a string containing a dotted-decimal representation of an ASN.1 OID into its encoded form (e.g. "1.2.840.113549" into "\x2A\x86\x48\x86\xF7\x0D").
- [`crypto\mbedtls_oid_get_attr_short_name`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L853) — Translate an X.509 attribute type OID into the short name (e.g. the OID for an X520 Common Name into "CN")
- [`crypto\mbedtls_oid_get_certificate_policies`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L854) — Translate certificate policies OID into description
- [`crypto\mbedtls_oid_get_ec_grp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L856) — Translate NamedCurve OID into an EC group identifier
- [`crypto\mbedtls_oid_get_ec_grp_algid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L857) — Translate AlgorithmIdentifier OID into an EC group identifier, for curves that are directly encoded at this level
- [`crypto\mbedtls_oid_get_md_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L859) — Translate hash algorithm OID into md_type
- [`crypto\mbedtls_oid_get_numeric_string`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L861) — Translate an ASN.1 OID into its numeric representation (e.g. "\x2A\x86\x48\x86\xF7\x0D" into "1.2.840.113549")
- [`crypto\mbedtls_oid_get_oid_by_ec_grp`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L862) — Translate EC group identifier into NamedCurve OID
- [`crypto\mbedtls_oid_get_oid_by_ec_grp_algid`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L863) — Translate EC group identifier into AlgorithmIdentifier OID, for curves that are directly encoded at this level
- [`crypto\mbedtls_oid_get_oid_by_md`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L864) — Translate md_type into hash algorithm OID
- [`crypto\mbedtls_oid_get_oid_by_pk_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L865) — Translate pk_type into PublicKeyAlgorithm OID
- [`crypto\mbedtls_oid_get_oid_by_sig_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L866) — Translate md_type and pk_type into SignatureAlgorithm OID
- [`crypto\mbedtls_oid_get_pk_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L867) — Translate PublicKeyAlgorithm OID into pk_type
- [`crypto\mbedtls_oid_get_sig_alg`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L869) — Translate SignatureAlgorithm OID into md_type and pk_type
- [`crypto\mbedtls_oid_get_sig_alg_desc`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L870) — Translate SignatureAlgorithm OID into description
- [`crypto\mbedtls_oid_get_x509_ext_type`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L871) — Translate an X.509 extension OID into local values
- [`crypto\mbedtls_pem_free`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L872) — PEM context memory freeing
- [`crypto\mbedtls_pem_get_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L873) — Get the pointer to the decoded binary data in a PEM context.
- [`crypto\mbedtls_pem_init`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L874)
- [`crypto\mbedtls_pem_read_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L875) — Read a buffer for PEM information and store the resulting data into the specified context buffers.
- [`crypto\mbedtls_pem_write_buffer`](../../docs/core_catalog/catalog/base_mbedtls.lmx#L876) — Write a buffer of PEM information from a DER encoded buffer.
- [`crypto\sodium_base642bin`](../../docs/core_catalog/catalog/base_libsodium.lmx#L817)
- [`crypto\sodium_base64_encoded_len`](../../docs/core_catalog/catalog/base_libsodium.lmx#L819)
- [`crypto\sodium_bin2base64`](../../docs/core_catalog/catalog/base_libsodium.lmx#L820)
- [`crypto\sodium_bin2hex`](../../docs/core_catalog/catalog/base_libsodium.lmx#L821)
- [`crypto\sodium_bin2ip`](../../docs/core_catalog/catalog/base_libsodium.lmx#L822)
- [`crypto\sodium_hex2bin`](../../docs/core_catalog/catalog/base_libsodium.lmx#L825)
- [`crypto\sodium_ip2bin`](../../docs/core_catalog/catalog/base_libsodium.lmx#L828)

[All operator groups](../operators.en.md) · [Cryptography](crypto.en.md)
