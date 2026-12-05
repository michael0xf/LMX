# Certificates

Certificates — the Mbed TLS library.

[All operator groups](../operators.en.md)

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

- `crypto\certificate\mbedtls_x509_crl_parse` — Parse one or more CRLs and append them to the chained list
- `crypto\certificate\mbedtls_x509_crl_parse_der` — Parse a DER-encoded CRL and append it to the chained list
- `crypto\certificate\mbedtls_x509_crl_parse_file` — Load one or more CRLs and append them to the chained list
- `crypto\certificate\mbedtls_x509_crt_parse` — Parse one DER-encoded or one or more concatenated PEM-encoded certificates and add them to the chained list.
- `crypto\certificate\mbedtls_x509_crt_parse_cn_inet_pton` — This function parses a CN string as an IP address.
- `crypto\certificate\mbedtls_x509_crt_parse_der` — Parse a single DER formatted certificate and add it to the end of the provided chained list.
- `crypto\certificate\mbedtls_x509_crt_parse_der_nocopy` — Parse a single DER formatted certificate and add it to the end of the provided chained list.
- `crypto\certificate\mbedtls_x509_crt_parse_der_with_ext_cb` — Parse a single DER formatted certificate and add it to the end of the provided chained list.
- `crypto\certificate\mbedtls_x509_crt_parse_file` — Load one or more certificates and add them to the chained list.
- `crypto\certificate\mbedtls_x509_crt_parse_path` — Load one or more certificate files from a path and add them to the chained list.
- `crypto\certificate\mbedtls_x509_csr_parse` — Load a Certificate Signing Request (CSR), DER or PEM format
- `crypto\certificate\mbedtls_x509_csr_parse_der` — Load a Certificate Signing Request (CSR) in DER format
- `crypto\certificate\mbedtls_x509_csr_parse_der_with_ext_cb` — Load a Certificate Signing Request (CSR) in DER format
- `crypto\certificate\mbedtls_x509_csr_parse_file` — Load a Certificate Signing Request (CSR)
- `crypto\certificate\mbedtls_x509write_crt_der` — Write a built up certificate to a X509 DER structure
- `crypto\certificate\mbedtls_x509write_crt_pem` — Write a built up certificate to a X509 PEM string
- `crypto\certificate\mbedtls_x509write_csr_der` — Write a CSR (Certificate Signing Request) to a DER structure
- `crypto\certificate\mbedtls_x509write_csr_pem` — Write a CSR (Certificate Signing Request) to a PEM string

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\certificate\mbedtls_x509_parse_subject_alt_name` — This function parses an item in the SubjectAlternativeNames extension.

<a id="purpose-verification"></a>
## Chain and signature verification

Verification checks signatures, certificate constraints and selected trust anchors.

- `crypto\certificate\mbedtls_x509_crl_free` — Unallocate all CRL data
- `crypto\certificate\mbedtls_x509_crl_info` — Returns an informational string about the CRL.
- `crypto\certificate\mbedtls_x509_crl_init` — Initialize a CRL (chain)
- `crypto\certificate\mbedtls_x509_crt_check_extended_key_usage` — Check usage of certificate against extendedKeyUsage.
- `crypto\certificate\mbedtls_x509_crt_check_key_usage` — Check usage of certificate against keyUsage extension.
- `crypto\certificate\mbedtls_x509_crt_is_revoked` — Verify the certificate revocation status
- `crypto\certificate\mbedtls_x509_crt_verify` — Verify a chain of certificates.
- `crypto\certificate\mbedtls_x509_crt_verify_info` — Returns an informational string about the verification status of a certificate.
- `crypto\certificate\mbedtls_x509_crt_verify_restartable` — Restartable version of mbedtls_crt_verify_with_profile()
- `crypto\certificate\mbedtls_x509_crt_verify_with_ca_cb` — Version of mbedtls_x509_crt_verify_with_profile() which uses a callback to acquire the list of trusted CA certificates.
- `crypto\certificate\mbedtls_x509_crt_verify_with_profile` — Verify a chain of certificates with respect to a configurable security profile.

<a id="purpose-writing"></a>
## Certificate creation and writing

Populate fields and extensions, supply the signing key, then produce PEM or DER output.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `crypto\certificate\mbedtls_x509_csr_free` — Unallocate all CSR data
- `crypto\certificate\mbedtls_x509write_crt_free` — Free the contents of a CRT write context
- `crypto\certificate\mbedtls_x509write_csr_free` — Free the contents of a CSR context

### Operations on working state

The following methods operate on the selected family’s state and data.

- `crypto\certificate\mbedtls_x509_csr_info` — Returns an informational string about the CSR.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `crypto\certificate\mbedtls_x509_csr_init`
- `crypto\certificate\mbedtls_x509write_crt_init` — Initialize a CRT writing context
- `crypto\certificate\mbedtls_x509write_csr_init` — Initialize a CSR context

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `crypto\certificate\mbedtls_x509write_crt_set_authority_key_identifier` — Set the authorityKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_issuer_key() has been called before
- `crypto\certificate\mbedtls_x509write_crt_set_basic_constraints` — Set the basicConstraints extension for a CRT
- `crypto\certificate\mbedtls_x509write_crt_set_ext_key_usage` — Set the Extended Key Usage Extension (e.g. MBEDTLS_OID_SERVER_AUTH)
- `crypto\certificate\mbedtls_x509write_crt_set_extension` — Generic function to add to or replace an extension in the CRT
- `crypto\certificate\mbedtls_x509write_crt_set_issuer_key`
- `crypto\certificate\mbedtls_x509write_crt_set_key_usage` — Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN)
- `crypto\certificate\mbedtls_x509write_crt_set_md_alg` — Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)
- `crypto\certificate\mbedtls_x509write_crt_set_ns_cert_type` — Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL)
- `crypto\certificate\mbedtls_x509write_crt_set_serial`
- `crypto\certificate\mbedtls_x509write_crt_set_serial_raw` — Set the serial number for a Certificate.
- `crypto\certificate\mbedtls_x509write_crt_set_subject_key` — Set the subject public key for the certificate
- `crypto\certificate\mbedtls_x509write_crt_set_subject_key_identifier` — Set the subjectKeyIdentifier extension for a CRT Requires that mbedtls_x509write_crt_set_subject_key() has been called before
- `crypto\certificate\mbedtls_x509write_crt_set_validity` — Set the validity period for a Certificate Timestamps should be in string format for UTC timezone i.e. "YYYYMMDDhhmmss" e.g. "20131231235959" for December 31st 2013 at 23:59:59
- `crypto\certificate\mbedtls_x509write_csr_set_extension` — Generic function to add to or replace an extension in the CSR
- `crypto\certificate\mbedtls_x509write_csr_set_key`
- `crypto\certificate\mbedtls_x509write_csr_set_key_usage` — Set the Key Usage Extension flags (e.g. MBEDTLS_X509_KU_DIGITAL_SIGNATURE \| MBEDTLS_X509_KU_KEY_CERT_SIGN)
- `crypto\certificate\mbedtls_x509write_csr_set_md_alg` — Set the MD algorithm to use for the signature (e.g. MBEDTLS_MD_SHA1)
- `crypto\certificate\mbedtls_x509write_csr_set_ns_cert_type` — Set the Netscape Cert Type flags (e.g. MBEDTLS_X509_NS_CERT_TYPE_SSL_CLIENT \| MBEDTLS_X509_NS_CERT_TYPE_EMAIL)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `crypto\certificate\mbedtls_x509write_crt_set_issuer_name` — Set the issuer name for a Certificate Issuer names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS CA"
- `crypto\certificate\mbedtls_x509write_crt_set_subject_alternative_name` — Set Subject Alternative Name
- `crypto\certificate\mbedtls_x509write_crt_set_subject_name` — Set the subject name for a Certificate Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"
- `crypto\certificate\mbedtls_x509write_crt_set_version` — Set the version for a Certificate
- `crypto\certificate\mbedtls_x509write_csr_set_subject_alternative_name` — Set Subject Alternative Name
- `crypto\certificate\mbedtls_x509write_csr_set_subject_name` — Set the subject name for a CSR Subject names should contain a comma-separated list of OID types and values: e.g. "C=UK,O=ARM,CN=Mbed TLS Server 1"

<a id="purpose-properties"></a>
## Fields, extensions and resources

Queries read certificate fields; initialization and release manage the context lifetime.

- `crypto\certificate\mbedtls_x509_crt_free` — Unallocate all certificate data
- `crypto\certificate\mbedtls_x509_crt_get_ca_istrue` — Access the ca_istrue field
- `crypto\certificate\mbedtls_x509_crt_has_ext_type` — Query certificate for given extension type
- `crypto\certificate\mbedtls_x509_crt_info` — Returns an informational string about the certificate.
- `crypto\certificate\mbedtls_x509_crt_init` — Initialize a certificate (chain)
- `crypto\certificate\mbedtls_x509_crt_restart_free` — Free the components of a restart context
- `crypto\certificate\mbedtls_x509_crt_restart_init` — Initialize a restart context
- `crypto\certificate\mbedtls_x509_dn_get_next` — Return the next relative DN in an X509 name.
- `crypto\certificate\mbedtls_x509_dn_gets` — Store the certificate DN in printable form into buf; no more than size characters will be written.
- `crypto\certificate\mbedtls_x509_free_subject_alt_name` — Unallocate all data related to subject alternative name
- `crypto\certificate\mbedtls_x509_serial_gets` — Store the certificate serial in printable form into buf; no more than size characters will be written.
- `crypto\certificate\mbedtls_x509_string_to_names` — Convert the certificate DN string name into a linked list of mbedtls_x509_name (equivalent to mbedtls_asn1_named_data).
- `crypto\certificate\mbedtls_x509_time_cmp` — Compare pair of mbedtls_x509_time.
- `crypto\certificate\mbedtls_x509_time_gmtime` — Fill mbedtls_x509_time with provided mbedtls_time_t.
- `crypto\certificate\mbedtls_x509_time_is_future` — Check a given mbedtls_x509_time against the system time and tell if it's in the future.
- `crypto\certificate\mbedtls_x509_time_is_past` — Check a given mbedtls_x509_time against the system time and tell if it's in the past.

[All operator groups](../operators.en.md)
