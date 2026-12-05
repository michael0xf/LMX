# HTTP requests

HTTP requests — the llhttp library.

[All operator groups](../operators.en.md)

Group: `net\http`.

The HTTP parser accepts successive message chunks and calls handlers for parsed elements. Initialize settings and state, feed bytes to execute, and use finish to check completion when the input stream ends.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| llhttp | [Help](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx) | [Adapters](../../docs/core_catalog/bindings/http_parser_llhttp.lm3) | Parse HTTP messages incrementally with explicit parser settings and optional synchronous callbacks. |

## Contents

- [Request and response parsing](#purpose-parsing)
- [Header and body allowances](#purpose-messages)
- [State and callbacks](#purpose-configuration)

<a id="purpose-parsing"></a>
## Request and response parsing

Execute advances parsing; state queries read the parsed method or response status.

- `net\http\llhttp__internal_execute`
- `net\http\llhttp_execute`
- `net\http\llhttp_get_method`
- `net\http\llhttp_get_status_code`
- `net\http\llhttp_method_name`
- `net\http\llhttp_status_name`

<a id="purpose-messages"></a>
## Header and body allowances

These parameters control parser allowances for header and chunked-body formats.

- `net\http\llhttp_set_lenient_chunked_length`
- `net\http\llhttp_set_lenient_header_value_relaxed`
- `net\http\llhttp_set_lenient_headers`
- `net\http\llhttp_set_lenient_optional_crlf_after_chunk`
- `net\http\llhttp_set_lenient_spaces_after_chunk_size`

<a id="purpose-configuration"></a>
## State and callbacks

Settings contain callbacks, while parser state retains progress, message version and error information.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\http\llhttp__internal_init`
- `net\http\llhttp_alloc`
- `net\http\llhttp_free`
- `net\http\llhttp_init`
- `net\http\llhttp_reset`
- `net\http\llhttp_settings_init`

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

- `net\http\llhttp_errno_name`
- `net\http\llhttp_get_errno`
- `net\http\llhttp_get_error_pos`
- `net\http\llhttp_get_error_reason`
- `net\http\llhttp_set_error_reason`

### HTTP parsing and state

The parser preserves progress between input chunks and reports parsed message elements.

- `net\http\llhttp_finish`
- `net\http\llhttp_pause`
- `net\http\llhttp_resume`
- `net\http\llhttp_resume_after_upgrade`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\http\llhttp_get_http_major`
- `net\http\llhttp_get_http_minor`
- `net\http\llhttp_get_type`
- `net\http\llhttp_get_upgrade`
- `net\http\llhttp_message_needs_eof`
- `net\http\llhttp_should_keep_alive`

<a id="example-capi_1a66d89f3f5099e5"></a>
#### Example: `net\http\llhttp_get_http_major`

Read HTTP major version 1 after parsing a complete HTTP/1.1 GET request.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_http_parser_llhttp\capi_1a66d89f3f5099e5(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `parser` | Live LLHTTP request parser after successful llhttp_execute of ASCII "GET / HTTP/1.1\r\nHost: example\r\n\r\n" using initialized settings. |

Conditions of this example:

- The fixture checks HPE_OK before inspecting version fields and keeps parser settings/callbacks live through parsing.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx#L44) · [LMX test](../../docs/core_catalog/bindings/http_parser_llhttp.help.lmx#L61)


### Message-format allowances

These settings allow specific deviations from the usual HTTP message format.

- `net\http\llhttp_set_lenient_data_after_close`
- `net\http\llhttp_set_lenient_keep_alive`
- `net\http\llhttp_set_lenient_optional_cr_before_lf`
- `net\http\llhttp_set_lenient_optional_lf_after_cr`
- `net\http\llhttp_set_lenient_transfer_encoding`
- `net\http\llhttp_set_lenient_version`

[All operator groups](../operators.en.md)
