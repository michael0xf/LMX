# APR-util

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)

Group: `document\binary`.

<a id="library-platform-extra-apr-util"></a>
## APR-util

Companion utilities for APR include Base64 encoding with explicit destination sizing.

[Library help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) · [Operation catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx)

### Example

Calculate the destination capacity needed to Base64-encode three input bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_platform_extra_apr_util\capi_4995926417c4fdcd(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_len` | `3` — Input byte length, excluding any source NUL terminator. |

Conditions of this example:

- The result includes the destination NUL: three bytes produce four Base64 characters plus one terminator.

The example check expects: `5`.

[Example, result check and source references](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`document\binary\apr_base64_decode`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97) | Decode a string to plain text `APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )` |
| [`document\binary\apr_base64_decode_binary`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105) | Decode an EBCDIC string to plain text `APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )` |
| [`document\binary\apr_base64_decode_len`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89) | Determine the maximum buffer length required to decode the plain text string given the encoded string. `APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )` |
| [`document\binary\apr_base64_encode`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L69) | Encode a text string using base64encoding. `APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )` |
| [`document\binary\apr_base64_encode_binary`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L79) | Encode an EBCDIC string using base64encoding. `APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )` |
| [`document\binary\apr_base64_encode_len`](../../third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L60) | Given the length of an un-encoded string, get the length of the encoded string. `APU_DECLARE ( int ) apr_base64_encode_len ( int len )` |

[All operator groups](../operators.en.md) · [Binary data formats](document-binary.en.md)
