# HTTP requests

HTTP requests — the llhttp library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Purpose and use |
| --- | --- |
| `s`, `parser`, `p`, `endp`, `data`, `len` | S/parser holds parser state. Execute reads len bytes from data; internal_execute takes the half-open range p…endp. |
| `method`, `status` | The HTTP method or status code whose text name is requested. |

- [`net\http\llhttp__internal_execute`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L351)
- [`net\http\llhttp_execute`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L401)
- [`net\http\llhttp_get_method`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L499)
- [`net\http\llhttp_get_status_code`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L511)
- [`net\http\llhttp_method_name`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L573)
- [`net\http\llhttp_status_name`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L813)

<a id="purpose-messages"></a>
## Header and body allowances

These parameters control parser allowances for header and chunked-body formats.

`parser` is the HTTP parser to configure; nonzero `enabled` permits the header/body variation named by the setter, and zero disables it.

- [`net\http\llhttp_set_lenient_chunked_length`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L646)
- [`net\http\llhttp_set_lenient_header_value_relaxed`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L672)
- [`net\http\llhttp_set_lenient_headers`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L685)
- [`net\http\llhttp_set_lenient_optional_crlf_after_chunk`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L724)
- [`net\http\llhttp_set_lenient_spaces_after_chunk_size`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L750)

<a id="purpose-configuration"></a>
## State and callbacks

Settings contain callbacks, while parser state retains progress, message version and error information.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`s`, `parser`, `type`, `settings` — S/parser is the state to initialize, reset, or release. Type selects requests, responses, or both. Settings supplies HTTP-event callbacks; settings_init initializes that set.

- [`net\http\llhttp__internal_init`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L365)
- [`net\http\llhttp_alloc`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L377)
- [`net\http\llhttp_free`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L427)
- [`net\http\llhttp_init`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L547)
- [`net\http\llhttp_reset`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L597)
- [`net\http\llhttp_settings_init`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L789)

### Errors and capabilities

Error codes and text describe operation outcomes; capability information helps select a supported form.

`parser` holds the parse error and its position. `err` selects a textual code name; `reason` supplies the error explanation.

- [`net\http\llhttp_errno_name`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L389)
- [`net\http\llhttp_get_errno`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L439)
- [`net\http\llhttp_get_error_pos`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L451)
- [`net\http\llhttp_get_error_reason`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L463)
- [`net\http\llhttp_set_error_reason`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L633)

### HTTP parsing and state

The parser preserves progress between input chunks and reports parsed message elements.

`parser` is current HTTP parsing state. Finish signals end of input; pause/resume suspends or continues parsing, and resume_after_upgrade continues after a protocol upgrade.

- [`net\http\llhttp_finish`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L415)
- [`net\http\llhttp_pause`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L585)
- [`net\http\llhttp_resume`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L609)
- [`net\http\llhttp_resume_after_upgrade`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L621)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`parser` is the processed HTTP parser; queries read its version, message type, upgrade and body-completion conditions.

- [`net\http\llhttp_get_http_major`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L475)
- [`net\http\llhttp_get_http_minor`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L487)
- [`net\http\llhttp_get_type`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L523)
- [`net\http\llhttp_get_upgrade`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L535)
- [`net\http\llhttp_message_needs_eof`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L561)
- [`net\http\llhttp_should_keep_alive`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L801)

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

`parser` is the HTTP parser to configure; nonzero `enabled` permits the message variation named by the setter, and zero disables it.

- [`net\http\llhttp_set_lenient_data_after_close`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L659)
- [`net\http\llhttp_set_lenient_keep_alive`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L698)
- [`net\http\llhttp_set_lenient_optional_cr_before_lf`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L711)
- [`net\http\llhttp_set_lenient_optional_lf_after_cr`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L737)
- [`net\http\llhttp_set_lenient_transfer_encoding`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L763)
- [`net\http\llhttp_set_lenient_version`](../../docs/core_catalog/bindings/http_parser_llhttp.lm3#L776)

[All operator groups](../operators.en.md)
