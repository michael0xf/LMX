# Certificates

Certificates — the Mbed TLS library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `crypto\certificate`.

A certificate binds a public key to subject information and an issuer signature. A usual sequence is to parse certificates, supply trusted roots and verify the chain; certificate creation uses a separate writing context.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| Mbed TLS | [Help](../../docs/core_catalog/bindings/base_mbedtls.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_mbedtls.lm3) | TLS, X.509 and cryptographic primitives with explicit context lifecycles and build-time feature selection. |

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

- [`crypto\certificate\mbedtls_x509_crl_parse`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20462) — Parse one or more CRLs and append them to the chained list
- [`crypto\certificate\mbedtls_x509_crl_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20476) — Parse a DER-encoded CRL and append it to the chained list
- [`crypto\certificate\mbedtls_x509_crl_parse_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20490) — Load one or more CRLs and append them to the chained list
- [`crypto\certificate\mbedtls_x509_crt_parse`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20607) — Parse one DER-encoded or one or more concatenated PEM-encoded certificates and add them to the chained list.
- [`crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20621) — This function parses a CN string as an IP address.
- [`crypto\certificate\mbedtls_x509_crt_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20634) — Parse a single DER formatted certificate and add it to the end of the provided chained list.
- [`crypto\certificate\mbedtls_x509_crt_parse_der_nocopy`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20648) — Parse a single DER formatted certificate and add it to the end of the provided chained list.
- [`crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20662) — Parse a single DER formatted certificate and add it to the end of the provided chained list.
- [`crypto\certificate\mbedtls_x509_crt_parse_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20679) — Load one or more certificates and add them to the chained list.
- [`crypto\certificate\mbedtls_x509_crt_parse_path`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20692) — Load one or more certificate files from a path and add them to the chained list.
- [`crypto\certificate\mbedtls_x509_csr_parse`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20859) — Load a Certificate Signing Request (CSR), DER or PEM format
- [`crypto\certificate\mbedtls_x509_csr_parse_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20873) — Load a Certificate Signing Request (CSR) in DER format
- [`crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20887) — Load a Certificate Signing Request (CSR) in DER format
- [`crypto\certificate\mbedtls_x509_csr_parse_file`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20903) — Load a Certificate Signing Request (CSR)
- [`crypto\certificate\mbedtls_x509write_crt_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21044) — Write a built up certificate to a X509 DER structure
- [`crypto\certificate\mbedtls_x509write_crt_pem`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21084) — Write a built up certificate to a X509 PEM string
- [`crypto\certificate\mbedtls_x509write_csr_der`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21326) — Write a CSR (Certificate Signing Request) to a DER structure
- [`crypto\certificate\mbedtls_x509write_csr_pem`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21366) — Write a CSR (Certificate Signing Request) to a PEM string

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`san_buf` contains one encoded Subject Alternative Name; `san` receives the parsed value.

- [`crypto\certificate\mbedtls_x509_parse_subject_alt_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20954) — This function parses an item in the SubjectAlternativeNames extension.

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

- [`crypto\certificate\mbedtls_x509_crl_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20423) — Unallocate all CRL data
- [`crypto\certificate\mbedtls_x509_crl_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20435) — Returns an informational string about the CRL.
- [`crypto\certificate\mbedtls_x509_crl_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20450) — Initialize a CRL (chain)
- [`crypto\certificate\mbedtls_x509_crt_check_extended_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20503) — Check usage of certificate against extendedKeyUsage.
- [`crypto\certificate\mbedtls_x509_crt_check_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20517) — Check usage of certificate against keyUsage extension.
- [`crypto\certificate\mbedtls_x509_crt_is_revoked`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20594) — Verify the certificate revocation status
- [`crypto\certificate\mbedtls_x509_crt_verify`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20729) — Verify a chain of certificates.
- [`crypto\certificate\mbedtls_x509_crt_verify_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20747) — Returns an informational string about the verification status of a certificate.
- [`crypto\certificate\mbedtls_x509_crt_verify_restartable`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20762) — Restartable version of mbedtls_crt_verify_with_profile()
- [`crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20782) — Version of mbedtls_x509_crt_verify_with_profile() which uses a callback to acquire the list of trusted CA certificates.
- [`crypto\certificate\mbedtls_x509_crt_verify_with_profile`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20801) — Verify a chain of certificates with respect to a configurable security profile.

<a id="purpose-writing"></a>
## Certificate creation and writing

Populate fields and extensions, supply the signing key, then produce PEM or DER output.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`csr` is a parsed certificate request; `ctx` is a certificate or request writer. Free releases the resources of its object type.

- [`crypto\certificate\mbedtls_x509_csr_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20820) — Unallocate all CSR data
- [`crypto\certificate\mbedtls_x509write_crt_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21060) — Free the contents of a CRT write context
- [`crypto\certificate\mbedtls_x509write_csr_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21342) — Free the contents of a CSR context

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Meaning and use |
| --- | --- |
| `csr` | Parsed CSR whose details are formatted. |
| `buf`, `size`, `prefix` | Output text, buffer capacity in bytes and prefix for each line. |

- [`crypto\certificate\mbedtls_x509_csr_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20832) — Returns an informational string about the CSR.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`csr` or `ctx` points to storage for a request/parser/writer; init prepares the corresponding object.

- [`crypto\certificate\mbedtls_x509_csr_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20847)
- [`crypto\certificate\mbedtls_x509write_crt_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21072) — Initialize a CRT writing context
- [`crypto\certificate\mbedtls_x509write_csr_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21354) — Initialize a CSR context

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

- [`crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21100) — Set the authorityKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_issuer_key() has been called before
- [`crypto\certificate\mbedtls_x509write_crt_set_basic_constraints`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21112) — Set the basicConstraints extension for a CRT
- [`crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21126) — Set the Extended Key Usage Extension (e.g. MBEDTLS_OID_SERVER_AUTH)
- [`crypto\certificate\mbedtls_x509write_crt_set_extension`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21139) — Generic function to add to or replace an extension in the CRT
- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21156)
- [`crypto\certificate\mbedtls_x509write_crt_set_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21182) — Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN)
- [`crypto\certificate\mbedtls_x509write_crt_set_md_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21195) — Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)
- [`crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21208) — Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL)
- [`crypto\certificate\mbedtls_x509write_crt_set_serial`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21221)
- [`crypto\certificate\mbedtls_x509write_crt_set_serial_raw`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21234) — Set the serial number for a Certificate.
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21261) — Set the subject public key for the certificate
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21274) — Set the subjectKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_subject_key() has been called before
- [`crypto\certificate\mbedtls_x509write_crt_set_validity`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21299) — Set the validity period for a Certificate Timestamps should be in string format for UTC timezone i.e. "YYYYMMDDhhmmss" e.g. "20131231235959" for December 31st 2013 at 23:59:59
- [`crypto\certificate\mbedtls_x509write_csr_set_extension`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21382) — Generic function to add to or replace an extension in the CSR
- [`crypto\certificate\mbedtls_x509write_csr_set_key`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21399)
- [`crypto\certificate\mbedtls_x509write_csr_set_key_usage`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21412) — Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN)
- [`crypto\certificate\mbedtls_x509write_csr_set_md_alg`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21425) — Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)
- [`crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21438) — Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Meaning and use |
| --- | --- |
| `ctx` | Certificate/CSR writer object receiving the fields. |
| `issuer_name`, `subject_name` | Issuer/subject DN attribute string, for example `CN=example,O=Example`. |
| `san_list` | Subject alternative-name list for the SAN extension. |
| `version` | `MBEDTLS_X509_CRT_VERSION_*` version code. |

- [`crypto\certificate\mbedtls_x509write_crt_set_issuer_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21169) — Set the issuer name for a Certificate Issuer names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS CA"
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21248) — Set Subject Alternative Name
- [`crypto\certificate\mbedtls_x509write_crt_set_subject_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21286) — Set the subject name for a Certificate Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"
- [`crypto\certificate\mbedtls_x509write_crt_set_version`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21313) — Set the version for a Certificate
- [`crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21451) — Set Subject Alternative Name
- [`crypto\certificate\mbedtls_x509write_csr_set_subject_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21464) — Set the subject name for a CSR Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"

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

- [`crypto\certificate\mbedtls_x509_crt_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20530) — Unallocate all certificate data
- [`crypto\certificate\mbedtls_x509_crt_get_ca_istrue`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20542) — Access the ca_istrue field
- [`crypto\certificate\mbedtls_x509_crt_has_ext_type`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20554) — Query certificate for given extension type
- [`crypto\certificate\mbedtls_x509_crt_info`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20567) — Returns an informational string about the certificate.
- [`crypto\certificate\mbedtls_x509_crt_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20582) — Initialize a certificate (chain)
- [`crypto\certificate\mbedtls_x509_crt_restart_free`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20705) — Free the components of a restart context
- [`crypto\certificate\mbedtls_x509_crt_restart_init`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20717) — Initialize a restart context
- [`crypto\certificate\mbedtls_x509_dn_get_next`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20916) — Return the next relative DN in an X509 name.
- [`crypto\certificate\mbedtls_x509_dn_gets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20928) — Store the certificate DN in printable form into buf; no more than size characters will be written.
- [`crypto\certificate\mbedtls_x509_free_subject_alt_name`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20942) — Unallocate all data related to subject alternative name
- [`crypto\certificate\mbedtls_x509_serial_gets`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20967) — Store the certificate serial in printable form into buf; no more than size characters will be written.
- [`crypto\certificate\mbedtls_x509_string_to_names`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20981) — Convert the certificate DN string name into a linked list of mbedtls_x509_name (equivalent to mbedtls_asn1_named_data).
- [`crypto\certificate\mbedtls_x509_time_cmp`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L20994) — Compare pair of mbedtls_x509_time.
- [`crypto\certificate\mbedtls_x509_time_gmtime`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21007) — Fill mbedtls_x509_time with provided mbedtls_time_t.
- [`crypto\certificate\mbedtls_x509_time_is_future`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21020) — Check a given mbedtls_x509_time against the system time and tell if it's in the future.
- [`crypto\certificate\mbedtls_x509_time_is_past`](../../docs/core_catalog/bindings/base_mbedtls.lm3#L21032) — Check a given mbedtls_x509_time against the system time and tell if it's in the past.

[All operator groups](../operators.en.md)
