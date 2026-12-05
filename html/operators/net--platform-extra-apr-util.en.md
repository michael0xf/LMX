# APR-util

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Group: `net`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`net\apr_uri_parse`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159) | Parse a given URI, fill in all supplied fields of a apr\_uri\_t structure. `APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )` |
| [`net\apr_uri_parse_hostinfo`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169) | Special case for CONNECT parsing: it comes with the hostinfo part only `APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )` |
| [`net\apr_uri_port_of_scheme`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127) | `APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )` |
| [`net\apr_uri_unparse`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146) | Unparse a apr\_uri\_t structure to an URI string. `APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )` |

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
