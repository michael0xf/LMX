# Data transfers and requests

Data transfers and requests — the Apache APR-util, libcurl and lwIP libraries.

[All operator groups](../operators.en.md) · [Network operations](net.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net`.

A transfer begins with a URL, data callbacks and request options. The easy interface performs one transfer; multi services several transfers. On completion, read the result code and connection information, then release the transfer objects.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libcurl | [Help](../../docs/core_catalog/bindings/base_curl.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L1821) | URL transfers, protocol helpers and easy/multi handles. |
| lwIP | [Help](../../docs/core_catalog/bindings/control_extra_lwip.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L18800) | Lightweight IP/TCP/UDP stack with explicit host port and allocator configuration. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L992) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-http-transfer"></a>
## Data transfers and requests

### Reading typed results

A getinfo form specifies the exact result type of a transfer-information query.

These helper functions take no arguments. The libcurl header uses them to report an incompatible getinfo argument type; ordinary operations use curl_easy_getinfo.

- [`net\Wcurl_easy_getinfo_err_curl_certinfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_71867c21a4060fd2)

  **Call form `Wcurl_easy_getinfo_err_curl_certinfo`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:384 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-384) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_71867c21a4060fd2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_off_t`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_46f10466f2814998)

  **Call form `Wcurl_easy_getinfo_err_curl_off_t`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:389 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-389) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:389](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L389)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_46f10466f2814998).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_slist`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5bd8bd198bc578b7)

  **Call form `Wcurl_easy_getinfo_err_curl_slist`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:379 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-379) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5bd8bd198bc578b7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_socket`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_041bb469d3981de5)

  **Call form `Wcurl_easy_getinfo_err_curl_socket`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:387 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-387) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L387)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_041bb469d3981de5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_curl_tlssessioninfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1c543750085015d0)

  **Call form `Wcurl_easy_getinfo_err_curl_tlssessioninfo`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:381 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-381) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L381)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1c543750085015d0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_double`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24ad6ec9182dd704)

  **Call form `Wcurl_easy_getinfo_err_double`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:377 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-377) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:377](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L377)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24ad6ec9182dd704).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_long`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cf6f10ba3fefb776)

  **Call form `Wcurl_easy_getinfo_err_long`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:375 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-375) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:375](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L375)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cf6f10ba3fefb776).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_getinfo_err_string`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7b203014f78d8912)

  **Call form `Wcurl_easy_getinfo_err_string`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:373 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-373) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7b203014f78d8912).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

### Setting typed options

A setopt form specifies the type of the supplied value or callback.

These helper functions take no arguments. The libcurl header uses them to report an incompatible setopt argument type; ordinary operations use curl_easy_setopt or curl_multi_setopt.

- [`net\Wcurl_easy_setopt_err_CURLSH`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_02e8c04c6270368e)

  **Call form `Wcurl_easy_setopt_err_CURLSH`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:371 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-371) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L371)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_02e8c04c6270368e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_FILE`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a73dcead24380559)

  **Call form `Wcurl_easy_setopt_err_FILE`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:359 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-359) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L359)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a73dcead24380559).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_cb_data`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_39d6a2a49c67622e)

  **Call form `Wcurl_easy_setopt_err_cb_data`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:327 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-327) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L327)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_39d6a2a49c67622e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_chunk_bgn_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2586e6260bf390c4)

  **Call form `Wcurl_easy_setopt_err_chunk_bgn_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:330 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-330) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L330)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2586e6260bf390c4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_chunk_end_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_62f13ac2eff6708f)

  **Call form `Wcurl_easy_setopt_err_chunk_end_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:332 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-332) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_62f13ac2eff6708f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_close_socket_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e42afc6b152f409e)

  **Call form `Wcurl_easy_setopt_err_close_socket_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:334 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-334) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L334)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e42afc6b152f409e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_conv_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92b588d04ba30ab4)

  **Call form `Wcurl_easy_setopt_err_conv_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:323 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-323) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92b588d04ba30ab4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4abbf7a853f41760)

  **Call form `Wcurl_easy_setopt_err_curl`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:357 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-357) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:357](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L357)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4abbf7a853f41760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_httpost`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ad73eb4bd142e7b3)

  **Call form `Wcurl_easy_setopt_err_curl_httpost`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:363 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-363) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L363)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ad73eb4bd142e7b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_mimepost`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7c8e58db67765ab8)

  **Call form `Wcurl_easy_setopt_err_curl_mimepost`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:366 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-366) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L366)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7c8e58db67765ab8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cb22c5eb1211a1a3)

  **Call form `Wcurl_easy_setopt_err_curl_off_t`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:296 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-296) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L296)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cb22c5eb1211a1a3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curl_slist`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cd8c5be376c57fe5)

  **Call form `Wcurl_easy_setopt_err_curl_slist`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:369 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-369) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cd8c5be376c57fe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_curlu`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1faa1ea1b41eda07)

  **Call form `Wcurl_easy_setopt_err_curlu`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:355 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-355) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L355)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1faa1ea1b41eda07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_debug_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dddcfdf81bdd6edd)

  **Call form `Wcurl_easy_setopt_err_debug_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:319 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-319) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dddcfdf81bdd6edd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_error_buffer`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2c770dc064774799)

  **Call form `Wcurl_easy_setopt_err_error_buffer`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:352 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-352) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L352)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2c770dc064774799).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_fnmatch_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d1a8d3c433beab28)

  **Call form `Wcurl_easy_setopt_err_fnmatch_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:336 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-336) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d1a8d3c433beab28).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_hstsread_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e183e38a563c16a1)

  **Call form `Wcurl_easy_setopt_err_hstsread_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:338 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-338) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L338)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e183e38a563c16a1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_hstswrite_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_42f6fb76f9a66ed1)

  **Call form `Wcurl_easy_setopt_err_hstswrite_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:340 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-340) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_42f6fb76f9a66ed1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_interleave_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b62388d25c4691ec)

  **Call form `Wcurl_easy_setopt_err_interleave_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:346 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-346) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L346)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b62388d25c4691ec).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ioctl_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_eb3aaa15c7b77d2b)

  **Call form `Wcurl_easy_setopt_err_ioctl_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:308 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-308) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L308)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_eb3aaa15c7b77d2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_long`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4917216838ac4ff3)

  **Call form `Wcurl_easy_setopt_err_long`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:294 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-294) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L294)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4917216838ac4ff3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_opensocket_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b9f3ab5aa48bb728)

  **Call form `Wcurl_easy_setopt_err_opensocket_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:312 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-312) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L312)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b9f3ab5aa48bb728).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_postfields`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_df65aac35b6dd71d)

  **Call form `Wcurl_easy_setopt_err_postfields`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:361 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-361) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L361)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_df65aac35b6dd71d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_prereq_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_851ec29a8dbf6da2)

  **Call form `Wcurl_easy_setopt_err_prereq_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:348 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-348) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L348)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_851ec29a8dbf6da2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_progress_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f8c099c40fe319ba)

  **Call form `Wcurl_easy_setopt_err_progress_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:315 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-315) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:315](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f8c099c40fe319ba).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_read_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a84a3d416eff9faa)

  **Call form `Wcurl_easy_setopt_err_read_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:306 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-306) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L306)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a84a3d416eff9faa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_resolver_start_callback`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bb21757badaa54e4)

  **Call form `Wcurl_easy_setopt_err_resolver_start_callback`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:303 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-303) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bb21757badaa54e4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_seek_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f66d72a3126c2e4c)

  **Call form `Wcurl_easy_setopt_err_seek_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:325 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-325) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f66d72a3126c2e4c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_sockopt_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fff172a9e68896d7)

  **Call form `Wcurl_easy_setopt_err_sockopt_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:310 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-310) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L310)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fff172a9e68896d7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ssh_hostkey_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1655242d77493420)

  **Call form `Wcurl_easy_setopt_err_ssh_hostkey_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:344 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-344) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L344)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1655242d77493420).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ssh_key_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cba389d5d1d9133d)

  **Call form `Wcurl_easy_setopt_err_ssh_key_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:342 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-342) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cba389d5d1d9133d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_ssl_ctx_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_20bddeea57719574)

  **Call form `Wcurl_easy_setopt_err_ssl_ctx_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:321 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-321) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L321)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_20bddeea57719574).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_string`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_979a7bf098201461)

  **Call form `Wcurl_easy_setopt_err_string`:** result: C type needs a resolved declaration

  **Implementation in header:** [typecheck-gcc.h:298 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-298) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L298)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_979a7bf098201461).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_trailer_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fc270ae18b6eaf82)

  **Call form `Wcurl_easy_setopt_err_trailer_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:350 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-350) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fc270ae18b6eaf82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_write_callback`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f3bffa7b9a42dd97)

  **Call form `Wcurl_easy_setopt_err_write_callback`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:301 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-301) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f3bffa7b9a42dd97).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_easy_setopt_err_xferinfo_cb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7dc95a54224e822a)

  **Call form `Wcurl_easy_setopt_err_xferinfo_cb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:317 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-317) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7dc95a54224e822a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_cb_data`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6d10a95f27f1aaf7)

  **Call form `Wcurl_multi_setopt_err_cb_data`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:281 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-281) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L281)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6d10a95f27f1aaf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_charpp`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64fb6b4273df88e3)

  **Call form `Wcurl_multi_setopt_err_charpp`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:283 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-283) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L283)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64fb6b4273df88e3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_curl_off_t`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_190857a67dbf4492)

  **Call form `Wcurl_multi_setopt_err_curl_off_t`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:279 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-279) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L279)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_190857a67dbf4492).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_long`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0df37b342782d84a)

  **Call form `Wcurl_multi_setopt_err_long`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:277 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-277) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L277)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0df37b342782d84a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_notifycb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ff9b392e35f0d885)

  **Call form `Wcurl_multi_setopt_err_notifycb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:287 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-287) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ff9b392e35f0d885).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_pushcb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c0d61211967ca896)

  **Call form `Wcurl_multi_setopt_err_pushcb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:285 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-285) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L285)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c0d61211967ca896).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_socketcb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ee648cfb5e74f23a)

  **Call form `Wcurl_multi_setopt_err_socketcb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:289 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-289) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ee648cfb5e74f23a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\Wcurl_multi_setopt_err_timercb`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_43d9c9c1dd3b5942)

  **Call form `Wcurl_multi_setopt_err_timercb`:** result: unbalanced C declarator

  **Implementation in header:** [typecheck-gcc.h:291 (macro)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-291) · [macro body: typecheck-gcc.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Ftypecheck-gcc.h&lang=en#line-272)

  Source: [typecheck-gcc.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/typecheck-gcc.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_43d9c9c1dd3b5942).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

### Characters, strings and conversions

Supporting functions compare and convert textual values.

| Arguments | Purpose and use |
| --- | --- |
| `p`, `uri`, `hostinfo`, `uptr`, `scheme_str`, `flags` | APR parse reads uri/hostinfo and writes URI components into uptr using pool p; unparse reads uptr and uses flags to select components. Scheme_str selects the scheme whose default port is queried. For getdate, p is a date string. |
| `format`, `varargs`, `args`, `fd`, `buffer`, `maxlength` | Format and its arguments specify formatted text. Fd is the output stream; buffer is output storage. Maxlength bounds writing in bytes, including the terminating NUL. |
| `s1`, `s2`, `n`, `variable`, `unused` | S1/s2 are strings to compare; n limits comparison length. Variable names an environment variable. Getdate unused is reserved and passed as NULL. |
| `arg1`, `arg2`, `arg3`, `arg4` | For fread/fwrite, arg1 is the output/input buffer, arg2 the element size in bytes, arg3 the element count, and arg4 the stream. For strcasecmp/strncasecmp, arg1/arg2 are strings and arg3 is the comparison limit. |

- [`net\uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1085)

  Parse a given URI, fill in all supplied fields of a apr_uri_t structure. This eliminates the necessity of extracting host, port, path, query info repeatedly in the modules.

  **Result:** APR_SUCCESS for success or error code

  **Call shape [`apr_uri_parse`](../../docs/core_catalog/bindings/net.lm2#L1085):**

  ```lm2
  net\apr_util\uri_parse(input_p input_uri input_uptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_uri.c:722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-722)

  Source: [apr_uri.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L150) · [apr_uri.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3e5d83a8f4dbb99d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1069)

  Special case for CONNECT parsing: it comes with the hostinfo part only

  **Result:** APR_SUCCESS for success or error code

  **Call shape [`apr_uri_parse_hostinfo`](../../docs/core_catalog/bindings/net.lm2#L1069):**

  ```lm2
  net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_uri.c:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-916)

  Source: [apr_uri.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L162) · [apr_uri.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_91c7f4fd77a10eaf).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1053)

  Return the default port for a given scheme. The schemes recognized are http, ftp, https, gopher, wais, nntp, snews, and prospero

  **Result:** The default port for this scheme

  **Call shape [`apr_uri_port_of_scheme`](../../docs/core_catalog/bindings/net.lm2#L1053):**

  ```lm2
  net\apr_util\uri_port_of_scheme(input_scheme_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_uri.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-73)

  Source: [apr_uri.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L121) · [apr_uri.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_83d297b6a90ebddd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1105)

  Unparse a apr_uri_t structure to an URI string. Optionally suppress the password for security reasons.

  **Result:** The uri as a string

  **Call shape [`apr_uri_unparse`](../../docs/core_catalog/bindings/net.lm2#L1105):**

  ```lm2
  net\apr_util\uri_unparse(input_p input_uptr input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_uri.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-90)

  Source: [apr_uri.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L129) · [apr_uri.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_264d6a2fe0d67480).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`net\curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2401)

  NAME curl_getdate()

  **Call shape [`curl_getdate`](../../docs/core_catalog/bindings/net.lm2#L2401):**

  ```lm2
  net\curl\curl_getdate(input_p input_unused)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [parsedate.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fparsedate.c&lang=en#line-718)

  Source: [curl.h:2890](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2890) · [curl.h:2899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2899)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_025e62202beef778).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_getdate](https://curl.se/libcurl/c/curl_getdate.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2129)

  NAME curl_getenv()

  **Call shape [`curl_getenv`](../../docs/core_catalog/bindings/net.lm2#L2129):**

  ```lm2
  net\curl\curl_getenv(input_variable)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [getenv.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fgetenv.c&lang=en#line-26)

  Source: [curl.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2700) · [curl.h:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2708)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c02ce1a818ab347d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_getenv](https://curl.se/libcurl/c/curl_getenv.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_maprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c617cd188add3188)

  **Call form `curl_maprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1417)

  Source: [mprintf.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c617cd188add3188).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_maprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mfprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_edabcf503cdc9b8e)

  **Call form `curl_mfprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1488)

  Source: [mprintf.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_edabcf503cdc9b8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_861cfc914dec0395)

  **Call form `curl_mprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1498)

  Source: [mprintf.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L56)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_861cfc914dec0395).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_msnprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6e51b34b7b5738b3)

  **Call form `curl_msnprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1272)

  Source: [mprintf.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6e51b34b7b5738b3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_msnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_msprintf`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_33c81082a283eab3)

  **Call form `curl_msprintf`:** variadic arguments require a finite typed specialization

  **C implementation:** [mprintf.c:1444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1444)

  Source: [mprintf.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L60)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_33c81082a283eab3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_msprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2424)

  **Call shape [`curl_mvaprintf`](../../docs/core_catalog/bindings/net.lm2#L2424):**

  ```lm2
  net\curl\curl_mvaprintf(input_format input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mprintf.c:1395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1395)

  Source: [mprintf.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L76)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b6cb9c4558a62f17).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvaprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L2916)

  **Call shape [`curl_mvfprintf`](../../docs/core_catalog/bindings/net.lm2#L2916):**

  ```lm2
  net\curl\curl_mvfprintf(input_fd input_format input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mprintf.c:1476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1476)

  Source: [mprintf.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L67)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2c55277186ea4d38).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2413)

  **Call shape [`curl_mvprintf`](../../docs/core_catalog/bindings/net.lm2#L2413):**

  ```lm2
  net\curl\curl_mvprintf(input_format input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mprintf.c:1515](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1515)

  Source: [mprintf.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b47b652328fdee2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L2962)

  **Call shape [`curl_mvsnprintf`](../../docs/core_catalog/bindings/net.lm2#L2962):**

  ```lm2
  net\curl\curl_mvsnprintf(input_buffer input_maxlength input_format input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mprintf.c:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1247)

  Source: [mprintf.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d2cc9e88a0d69e8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvsnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L2946)

  **Call shape [`curl_mvsprintf`](../../docs/core_catalog/bindings/net.lm2#L2946):**

  ```lm2
  net\curl\curl_mvsprintf(input_buffer input_format input_args)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [mprintf.c:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1508)

  Source: [mprintf.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/mprintf.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_57feed99c313c3b5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvsprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2119)

  curl_strequal() and curl_strnequal() are subject for removal in a future release

  **Call shape [`curl_strequal`](../../docs/core_catalog/bindings/net.lm2#L2119):**

  ```lm2
  net\curl\curl_strequal(input_s1 input_s2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [strequal.c:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-76)

  Source: [strequal.c:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/strequal.c#L75) · [curl.h:2451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2451)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_24a6fc47304e058f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_strequal](https://curl.se/libcurl/c/curl_strequal.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2368)

  --- public function ---

  **Call shape [`curl_strnequal`](../../docs/core_catalog/bindings/net.lm2#L2368):**

  ```lm2
  net\curl\curl_strnequal(input_s1 input_s2 input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [strequal.c:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-87)

  Source: [strequal.c:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/strequal.c#L86) · [curl.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2454)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fbbdc53a0aa06eeb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_strnequal](https://curl.se/libcurl/c/curl_strnequal.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\fread`](../../docs/core_catalog/bindings/net.lm2#L2932)

  **Call shape [`fread`](../../docs/core_catalog/bindings/net.lm2#L2932):**

  ```lm2
  net\curl\fread(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stdcheaders.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0163eb10f6af60f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\fwrite`](../../docs/core_catalog/bindings/net.lm2#L2440)

  **Upstream usage excerpt:**

  ```c
      /* open file for writing */
      out->stream = fopen(out->filename, "wb");
      if(!out->stream)
        return 0; /* failure, cannot open file to write */
    }
    return fwrite(buffer, size, nmemb, out->stream);
  }

  int main(void)
  {
    CURL *curl;
    struct FtpFile ftpfile = {
      "yourfile.bin", /* name to store the file as if successful */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный SSH/SFTP-сервер, учётная запись и SSH-agent с поддерживаемым libssh2 ключом.

  **Call shape [`fwrite`](../../docs/core_catalog/bindings/net.lm2#L2440):**

  ```lm2
  net\curl\fwrite(input_arg1 input_arg2 input_arg3 input_arg4)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stdcheaders.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L30) · [sftpget.c:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/curl/docs/examples/sftpget.c#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_91398fd9669fc0ef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2088)

  **Call shape [`strcasecmp`](../../docs/core_catalog/bindings/net.lm2#L2088):**

  ```lm2
  net\curl\strcasecmp(input_arg1 input_arg2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stdcheaders.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1899621977d001ce).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

- [`net\strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2354)

  **Call shape [`strncasecmp`](../../docs/core_catalog/bindings/net.lm2#L2354):**

  ```lm2
  net\curl\strncasecmp(input_arg1 input_arg2 input_arg3)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [stdcheaders.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/stdcheaders.h#L33)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b62ca0d2b02e9f8c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)

<a id="example-capi_24a6fc47304e058f"></a>
#### Call template: `net\curl_strequal`

Compare two ASCII protocol names without case sensitivity.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        const_char_ptr: s1
        const_char_ptr: s2
        return: int
        run:
            return: net\curl_strequal(s1 s2)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `s1` | `"HTTP"` — A zero-terminated ASCII string. |
| `s2` | `"http"` — The same letters with different case. |

Conditions of this example:

- Use the pinned compatibility symbol; curl_strequal is deprecated for future removal in the local public header. No network transfer is performed.

The check expects the native result: `1`.

[LMX example](../../docs/core_catalog/bindings/base_curl.help.lm2#L57) · [LMX test](../../docs/core_catalog/bindings/base_curl.help.lm2#L71)

Test execution status: `NOT_RUN`.

### Single transfer: easy

Create an easy object, set options, perform the transfer and query its result.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `option`, `info`, `varargs` | Curl is the easy handle. Option determines the input argument type for setopt; info determines the output pointer type for getinfo. |
| `id`, `name`, `prev`, `action`, `error` | Id/name selects an option description; next continues after prev. Action is the pause/resume mask. Error selects a textual error description. |
| `buffer`, `buflen`, `n` | Send reads buffer; recv fills it; buflen is the available byte count. N receives the number of bytes actually transferred. |
| `export_fn`, `userptr`, `session_key`, `shmac`, `shmac_len`, `sdata`, `sdata_len` | Export_fn receives cached TLS sessions with userptr. Import takes previously exported session_key, shmac, and sdata; both lengths are byte counts. |

- [`net\curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3249)

  curl_easy_cleanup() is the external interface to cleaning/freeing the given easy handle.

  **Upstream usage excerpt:**

  ```c
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **Call shape [`curl_easy_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3249):**

  ```lm2
  net\curl\curl_easy_cleanup(input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-883)

  Source: [easy.c:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L879) · [easy.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_225046a52fbf3ea1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_cleanup](https://curl.se/libcurl/c/curl_easy_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3214)

  NAME curl_easy_duphandle()

  **Call shape [`curl_easy_duphandle`](../../docs/core_catalog/bindings/net.lm2#L3214):**

  ```lm2
  net\curl\curl_easy_duphandle(input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1002)

  Source: [easy.c:997](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L997) · [easy.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L61)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_beaf9af516f52561).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_duphandle](https://curl.se/libcurl/c/curl_easy_duphandle.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_getinfo`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64e04b4d26bae66b)

  NAME curl_easy_getinfo()

  **Call form `curl_easy_getinfo`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
  {
    struct myprogress *myp = (struct myprogress *)p;
    CURL *curl = myp->curl;
    curl_off_t curtime = 0;

    curl_easy_getinfo(curl, CURLINFO_TOTAL_TIME_T, &curtime);

    /* under certain circumstances it may be desirable for certain functionality
       to only run every N seconds, in order to do this the transaction time can
       be used */
    if((curtime - myp->lastruntime) >= MINIMAL_PROGRESS_FUNCTIONALITY_INTERVAL) {
      myp->lastruntime = curtime;
      fprintf(stderr, "TOTAL TIME: %" CURL_FORMAT_CURL_OFF_T
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **C implementation:** [easy.c:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

  Source: [easy.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L46) · [easy.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_64e04b4d26bae66b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_getinfo](https://curl.se/libcurl/c/curl_easy_getinfo.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3149)

  curl_easy_init() is the external interface to alloc, setup and init an easy handle that is returned. If anything goes wrong, NULL is returned.

  **Upstream usage excerpt:**

  ```c
  result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **Call shape [`curl_easy_init`](../../docs/core_catalog/bindings/net.lm2#L3149):**

  ```lm2
  net\curl\curl_easy_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [easy.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-368)

  Source: [easy.c:364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L364) · [easy.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L41)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bb3a1e7def17c747).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_init](https://curl.se/libcurl/c/curl_easy_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2035)

  **Call shape [`curl_easy_option_by_id`](../../docs/core_catalog/bindings/net.lm2#L2035):**

  ```lm2
  net\curl\curl_easy_option_by_id(input_id)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [easygetopt.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-59) · [easygetopt.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-85)

  Source: [options.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d83f346608fa9c1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_by_id](https://curl.se/libcurl/c/curl_easy_option_by_id.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2107)

  **Call shape [`curl_easy_option_by_name`](../../docs/core_catalog/bindings/net.lm2#L2107):**

  ```lm2
  net\curl\curl_easy_option_by_name(input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [easygetopt.c:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-53) · [easygetopt.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-79)

  Source: [options.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_aaf3d553857445ad).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_by_name](https://curl.se/libcurl/c/curl_easy_option_by_name.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3339)

  Iterates over available options

  **Call shape [`curl_easy_option_next`](../../docs/core_catalog/bindings/net.lm2#L3339):**

  ```lm2
  net\curl\curl_easy_option_next(input_prev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [easygetopt.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-65) · [easygetopt.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-91)

  Source: [easygetopt.c:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easygetopt.c#L64) · [options.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/options.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3631c6d89d8fbb87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_next](https://curl.se/libcurl/c/curl_easy_option_next.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2819)

  NAME curl_easy_pause()

  **Call shape [`curl_easy_pause`](../../docs/core_catalog/bindings/net.lm2#L2819):**

  ```lm2
  net\curl\curl_easy_pause(input_curl input_action)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1194)

  Source: [easy.c:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1181) · [curl.h:3273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3273)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ab559074f9c3151d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_pause](https://curl.se/libcurl/c/curl_easy_pause.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2836)

  NAME curl_easy_recv()

  **Call shape [`curl_easy_recv`](../../docs/core_catalog/bindings/net.lm2#L2836):**

  ```lm2
  net\curl\curl_easy_recv(input_curl input_buffer input_buflen input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1300)

  Source: [easy.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L88) · [easy.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L96)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92223f22e4fb4985).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_recv](https://curl.se/libcurl/c/curl_easy_recv.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3255)

  NAME curl_easy_reset()

  **Call shape [`curl_easy_reset`](../../docs/core_catalog/bindings/net.lm2#L3255):**

  ```lm2
  net\curl\curl_easy_reset(input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1142)

  Source: [easy.c:1138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1138) · [easy.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L75)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3a658951007c2916).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_reset](https://curl.se/libcurl/c/curl_easy_reset.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2785)

  NAME curl_easy_send()

  **Call shape [`curl_easy_send`](../../docs/core_catalog/bindings/net.lm2#L2785):**

  ```lm2
  net\curl\curl_easy_send(input_curl input_buffer input_buflen input_n)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1371)

  Source: [easy.c:1367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1367) · [easy.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L99)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b9ff88788ecc8aaf).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_send](https://curl.se/libcurl/c/curl_easy_send.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0aa67a0801ca23dc)

  **Call form `curl_easy_setopt`:** variadic arguments require a finite typed specialization

  **Upstream usage excerpt:**

  ```c
  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* First set the URL that is about to receive our POST. This URL can
       be an https:// URL if that is what should receive the data. */
    curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
    /* Now specify the POST data */
    curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

    /* Perform the request, result gets the return code */
    result = curl_easy_perform(curl);
    /* Check for errors */
    if(result != CURLE_OK)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **C implementation:** [setopt.c:2932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

  Source: [easy.h:42](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L42) · [http-post.c:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/curl/docs/examples/http-post.c#L47)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0aa67a0801ca23dc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_setopt](https://curl.se/libcurl/c/curl_easy_setopt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L2870)

  NAME curl_easy_ssls_export()

  **Call shape [`curl_easy_ssls_export`](../../docs/core_catalog/bindings/net.lm2#L2870):**

  ```lm2
  net\curl\curl_easy_ssls_export(input_curl input_export_fn input_userptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1437)

  Source: [curl.h:3322](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3322) · [curl.h:3332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3332)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_fbe67489847645ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_ssls_export](https://curl.se/libcurl/c/curl_easy_ssls_export.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2715)

  NAME curl_easy_ssls_import()

  **Call shape [`curl_easy_ssls_import`](../../docs/core_catalog/bindings/net.lm2#L2715):**

  ```lm2
  net\curl\curl_easy_ssls_import(input_curl input_session_key input_shmac input_shmac_len input_sdata input_sdata_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1409)

  Source: [curl.h:3293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3293) · [curl.h:3301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3301)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b214fdcd95bfb5d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_ssls_import](https://curl.se/libcurl/c/curl_easy_ssls_import.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2015)

  NAME curl_easy_strerror()

  **Upstream usage excerpt:**

  ```c
      /* Perform the request, result gets the return code */
      result = curl_easy_perform(curl);
      /* Check for errors */
      if(result != CURLE_OK)
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **Call shape [`curl_easy_strerror`](../../docs/core_catalog/bindings/net.lm2#L2015):**

  ```lm2
  net\curl\curl_easy_strerror(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [strerror.c:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-34)

  Source: [curl.h:3251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3251) · [curl.h:3260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3260)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f7fae68b63fb233).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_strerror](https://curl.se/libcurl/c/curl_easy_strerror.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3230)

  NAME curl_easy_upkeep()

  **Call shape [`curl_easy_upkeep`](../../docs/core_catalog/bindings/net.lm2#L3230):**

  ```lm2
  net\curl\curl_easy_upkeep(input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:1396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1396)

  Source: [easy.c:1393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L1393) · [easy.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e4c4e2223f807aab).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_upkeep](https://curl.se/libcurl/c/curl_easy_upkeep.html) · [Repository: curl](https://github.com/curl/curl)

### URLs and headers

URL parsing and encoding are separate from constructing and reading request headers.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `string`, `length`, `inlength`, `outlength` | Escape/unescape reads string of the supplied byte length; zero input length means a NUL-terminated string. Outlength receives the decoded byte length. Release the returned string with curl_free. |
| `name`, `nameindex`, `origin`, `request`, `hout`, `prev`, `h`, `num` | Header selects name and occurrence nameindex, origin, and request number, returning the entry through hout. Nextheader continues after prev. Pushheader searches h by name or index num. |
| `list`, `data`, `u`, `in`, `what`, `part`, `flags`, `error` | Slist_append adds string data to list. U/in is a URL object; what selects a URL part. Set reads part; get returns an allocated string through part; flags controls behavior. Error selects an error description. |
| `p`, `q`, `header_size_increment`, `header_size`, `size` | P/q is a pbuf. Add_header reserves header_size_increment bytes before the payload; remove/free_header removes the specified bytes. Positive pbuf_header header_size adds space; negative values remove it. |

- [`net\curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2730)

  NAME curl_easy_escape()

  **Call shape [`curl_easy_escape`](../../docs/core_catalog/bindings/net.lm2#L2730):**

  ```lm2
  net\curl\curl_easy_escape(input_curl input_string input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [escape.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-156)

  Source: [escape.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L153) · [curl.h:2719](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2719)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d906f296f48c763b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_escape](https://curl.se/libcurl/c/curl_easy_escape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2768)

  public API

  **Upstream usage excerpt:**

  ```c
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  if(CURLHE_OK == curl_easy_header(curl, "Content-Type", 0, CURLH_HEADER,
                                   -1, &header))
    printf("Got content-type: %s\n", header->value);

  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_easy_header`](../../docs/core_catalog/bindings/net.lm2#L2768):**

  ```lm2
  net\curl\curl_easy_header(input_curl input_name input_nameindex input_origin input_request input_hout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [headers.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-56) · [headers.c:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-485)

  Source: [headers.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/headers.c#L55) · [header.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/header.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d0c2ec1b38c6544e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_header](https://curl.se/libcurl/c/curl_easy_header.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L2902)

  public API

  **Upstream usage excerpt:**

  ```c
  printf("All server headers:\n");
  {
    struct curl_header *h;
    struct curl_header *prev = NULL;
    do {
      h = curl_easy_nextheader(curl, CURLH_HEADER, -1, prev);
      if(h)
        printf(" %s: %s (%u)\n", h->name, h->value, (unsigned int)h->amount);
      prev = h;
    } while(h);
  }
  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_easy_nextheader`](../../docs/core_catalog/bindings/net.lm2#L2902):**

  ```lm2
  net\curl\curl_easy_nextheader(input_curl input_origin input_request input_prev)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [headers.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-218) · [headers.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-501)

  Source: [headers.c:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/headers.c#L217) · [header.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/header.h#L65)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2a234657cd441322).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_nextheader](https://curl.se/libcurl/c/curl_easy_nextheader.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2747)

  NAME curl_easy_unescape()

  **Call shape [`curl_easy_unescape`](../../docs/core_catalog/bindings/net.lm2#L2747):**

  ```lm2
  net\curl\curl_easy_unescape(input_curl input_string input_inlength input_outlength)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [escape.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-312)

  Source: [escape.c:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L305) · [curl.h:2736](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2736)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_31b6df92ceabde26).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_unescape](https://curl.se/libcurl/c/curl_easy_unescape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2381)

  the previous version:

  **Call shape [`curl_escape`](../../docs/core_catalog/bindings/net.lm2#L2381):**

  ```lm2
  net\curl\curl_escape(input_string input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [escape.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-36)

  Source: [escape.c:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L35) · [curl.h:2732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2732)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_da64c0f3926c796e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_escape](https://curl.se/libcurl/c/curl_escape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3113)

  push header access function. Only to be used from within the push callback

  **Call shape [`curl_pushheader_byname`](../../docs/core_catalog/bindings/net.lm2#L3113):**

  ```lm2
  net\curl\curl_pushheader_byname(input_h input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [http2.c:696](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-696) · [http2.c:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-3009)

  Source: [http2.c:693](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/http2.c#L693) · [multi.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3f88402d7ade763e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_pushheader_byname](https://curl.se/libcurl/c/curl_pushheader_byname.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3125)

  **Call shape [`curl_pushheader_bynum`](../../docs/core_catalog/bindings/net.lm2#L3125):**

  ```lm2
  net\curl\curl_pushheader_bynum(input_h input_num)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [http2.c:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-680) · [http2.c:3002](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-3002)

  Source: [multi.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_51bbd504ea7aa380).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_pushheader_bynum](https://curl.se/libcurl/c/curl_pushheader_bynum.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3138)

  NAME curl_slist_append()

  **Upstream usage excerpt:**

  ```c
  curl = curl_easy_init();
  if(curl) {
    struct curl_slist *chunk = NULL;

    /* Remove a header curl would otherwise add by itself */
    chunk = curl_slist_append(chunk, "Accept:");

    /* Add a custom header */
    chunk = curl_slist_append(chunk, "Another: yes");

    /* Modify a header curl otherwise adds differently */
    chunk = curl_slist_append(chunk, "Host: example.com");

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Локальный HTTP-сервер либо заменённый адрес localhost.

  **Call shape [`curl_slist_append`](../../docs/core_catalog/bindings/net.lm2#L3138):**

  ```lm2
  net\curl\curl_slist_append(input_list input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [slist.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-85)

  Source: [slist.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/slist.c#L78) · [curl.h:2870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2870)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_77ed6ee7f7815598).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_slist_append](https://curl.se/libcurl/c/curl_slist_append.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3369)

  NAME curl_slist_free_all()

  **Upstream usage excerpt:**

  ```c

      /* always cleanup */
      curl_easy_cleanup(curl);

      /* free the custom headers */
      curl_slist_free_all(chunk);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Локальный HTTP-сервер либо заменённый адрес localhost.

  **Call shape [`curl_slist_free_all`](../../docs/core_catalog/bindings/net.lm2#L3369):**

  ```lm2
  net\curl\curl_slist_free_all(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [slist.c:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-124)

  Source: [slist.c:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/slist.c#L123) · [curl.h:2881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2881)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_92dbb5fb8e17cde2).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_slist_free_all](https://curl.se/libcurl/c/curl_slist_free_all.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2388)

  the previous version

  **Call shape [`curl_unescape`](../../docs/core_catalog/bindings/net.lm2#L2388):**

  ```lm2
  net\curl\curl_unescape(input_string input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [escape.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-42)

  Source: [escape.c:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L41) · [curl.h:2752](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2752)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9c8f34182d0750e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_unescape](https://curl.se/libcurl/c/curl_unescape.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url`](../../docs/core_catalog/bindings/net.lm2#L3176)

  curl_url() creates a new CURLU handle and returns a pointer to it. Must be freed with curl_url_cleanup().

  **Upstream usage excerpt:**

  ```c
  CURLcode result = curl_global_init(CURL_GLOBAL_ALL);
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_url`](../../docs/core_catalog/bindings/net.lm2#L3176):**

  ```lm2
  net\curl\curl_url()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [urlapi.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1412)

  Source: [urlapi.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L110) · [urlapi.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c6d8a63c6aafabe5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url](https://curl.se/libcurl/c/curl_url.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3316)

  curl_url_cleanup() frees the CURLU handle and related resources used for the URL parsing. It does not free strings previously returned with the URL API.

  **Upstream usage excerpt:**

  ```c
        fprintf(stderr, "curl_easy_perform() failed: %s\n",
                curl_easy_strerror(result));
    }

  cleanup:
    curl_url_cleanup(urlp);
    curl_easy_cleanup(curl);
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_url_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3316):**

  ```lm2
  net\curl\curl_url_cleanup(input_u)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [urlapi.c:1417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1417)

  Source: [urlapi.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L116) · [urlapi.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4c6a748e9b425ef1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_cleanup](https://curl.se/libcurl/c/curl_url_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3328)

  curl_url_dup() duplicates a CURLU handle and returns a new copy. The new handle must also be freed with curl_url_cleanup().

  **Call shape [`curl_url_dup`](../../docs/core_catalog/bindings/net.lm2#L3328):**

  ```lm2
  net\curl\curl_url_dup(input_in)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [urlapi.c:1434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1434)

  Source: [urlapi.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L123) · [urlapi.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L127)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d77164632747734a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_dup](https://curl.se/libcurl/c/curl_url_dup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L2980)

  curl_url_get() extracts a specific part of the URL from a CURLU handle. Returns error code. The returned pointer MUST be freed with curl_free() afterwards.

  **Call shape [`curl_url_get`](../../docs/core_catalog/bindings/net.lm2#L2980):**

  ```lm2
  net\curl\curl_url_get(input_u input_what input_part input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [urlapi.c:1682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1682)

  Source: [urlapi.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L129) · [urlapi.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L134)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9361f87c1683fde4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_get](https://curl.se/libcurl/c/curl_url_get.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2694)

  curl_url_set() sets a specific part of the URL in a CURLU handle. Returns error code. The passed in string is copied. Passing a NULL instead of a part string, clears that part.

  **Upstream usage excerpt:**

  ```c
  if(result != CURLE_OK)
    return (int)result;

  /* init curl URL */
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_url_set`](../../docs/core_catalog/bindings/net.lm2#L2694):**

  ```lm2
  net\curl\curl_url_set(input_u input_what input_part input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [urlapi.c:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-2090)

  Source: [urlapi.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L137) · [urlapi.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L142)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f5e5d0ca05df4fe6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_set](https://curl.se/libcurl/c/curl_url_set.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L1994)

  curl_url_strerror() turns a CURLUcode value into the equivalent human readable error string. This is useful for printing meaningful error messages.

  **Upstream usage excerpt:**

  ```c
  urlp = curl_url();
  uc = curl_url_set(urlp, CURLUPART_URL,
                    "http://example.com/path/index.html", 0);

  if(uc) {
    fprintf(stderr, "curl_url_set() failed: %s", curl_url_strerror(uc));
    goto cleanup;
  }

  /* get a curl handle */
  curl = curl_easy_init();
  if(curl) {
    /* set urlp to use as working URL */
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_url_strerror`](../../docs/core_catalog/bindings/net.lm2#L1994):**

  ```lm2
  net\curl\curl_url_strerror(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [strerror.c:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-420)

  Source: [urlapi.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L145) · [urlapi.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/urlapi.h#L150)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_f8fddac1b197a527).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_strerror](https://curl.se/libcurl/c/curl_url_strerror.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22336)

  Adjusts the payload pointer to reveal headers in the payload.

  **Result:** non-zero on failure, zero on success.

  **Call shape [`pbuf_add_header`](../../docs/core_catalog/bindings/net.lm2#L22336):**

  ```lm2
  net\lwip\pbuf_add_header(input_p input_header_size_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-556)

  Source: [pbuf.c:535](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L535) · [pbuf.h:288](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3673f12eb7816299).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_add_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L288)

- [`net\pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22344)

  Same as `pbuf_add_header` but does not check if 'header_size > 0' is allowed. This is used internally only, to allow PBUF_REF for RX.

  **Call shape [`pbuf_add_header_force`](../../docs/core_catalog/bindings/net.lm2#L22344):**

  ```lm2
  net\lwip\pbuf_add_header_force(input_p input_header_size_increment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-566)

  Source: [pbuf.c:561](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L561) · [pbuf.h:289](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L289)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_f8a1dfc1fd2cd4bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_add_header_force](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L289)

- [`net\pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22385)

  Similar to pbuf_header(-size) but de-refs header pbufs for (size >= p->len)

  **Result:** the new head pbuf

  **Call shape [`pbuf_free_header`](../../docs/core_catalog/bindings/net.lm2#L22385):**

  ```lm2
  net\lwip\pbuf_free_header(input_q input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-676)

  Source: [pbuf.c:666](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L666) · [pbuf.h:291](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L291)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_fa7f683291442755).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_free_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L291)

- [`net\pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22311)

  Adjusts the payload pointer to hide or reveal headers in the payload.

  **Result:** non-zero on failure, zero on success.

  **Call shape [`pbuf_header`](../../docs/core_catalog/bindings/net.lm2#L22311):**

  ```lm2
  net\lwip\pbuf_header(input_p input_header_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-651)

  Source: [pbuf.c:630](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L630) · [pbuf.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L286)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_893076b6f59346b4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L286)

- [`net\pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22319)

  Same as pbuf_header but does not check if 'header_size > 0' is allowed. This is used internally only, to allow PBUF_REF for RX.

  **Call shape [`pbuf_header_force`](../../docs/core_catalog/bindings/net.lm2#L22319):**

  ```lm2
  net\lwip\pbuf_header_force(input_p input_header_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-661)

  Source: [pbuf.c:656](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L656) · [pbuf.h:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L287)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_5c1d7fd536950af0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_header_force](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L287)

- [`net\pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22358)

  Adjusts the payload pointer to hide headers in the payload.

  **Result:** non-zero on failure, zero on success.

  **Call shape [`pbuf_remove_header`](../../docs/core_catalog/bindings/net.lm2#L22358):**

  ```lm2
  net\lwip\pbuf_remove_header(input_p input_header_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [pbuf.c:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flwip%2Fsrc%2Fcore%2Fpbuf.c&lang=en#line-587)

  Source: [pbuf.c:571](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L571) · [pbuf.h:290](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L290)

  [Full method reference](../../docs/core_catalog/bindings/help/control_extra_lwip.md#method-capi_3ad1a9c7b5b5781c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: LwIP](https://en.wikipedia.org/wiki/LwIP) · [Repository: lwip: pbuf_remove_header](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L290)

### Request bodies and multipart

Multipart parts specify data, field names and associated request-body headers.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `easy`, `mime`, `part`, `subparts`, `form`, `httppost`, `last_post` | Easy/curl selects the transfer; mime/form holds a multipart body, and part is one component. Formadd updates head httppost and tail last_post; subparts nests another MIME body. |
| `data`, `datasize`, `filename`, `name`, `mimetype`, `encoding` | Data is part content and datasize its byte length. Filedata reads filename; mime_filename sets the filename shown to the recipient. Name/mimetype/encoding sets the field name, MIME type, and encoding. |
| `readfunc`, `seekfunc`, `freefunc`, `append`, `arg`, `varargs` | Data_cb takes read, seek, and release callbacks with shared arg. Formget passes serialized chunks to append with arg. Formadd varargs supplies properties of the new part. |
| `headers`, `take_ownership` | Headers is the part-header list; take_ownership determines whether the MIME object frees it. |

- [`net\curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3224)

  curl_easy_perform() is the external interface that performs a blocking transfer as previously setup.

  **Upstream usage excerpt:**

  ```c
  curl_easy_setopt(curl, CURLOPT_URL, "http://postit.example.com/moo.cgi");
  /* Now specify the POST data */
  curl_easy_setopt(curl, CURLOPT_POSTFIELDS, "name=daniel&project=curl");

  /* Perform the request, result gets the return code */
  result = curl_easy_perform(curl);
  /* Check for errors */
  if(result != CURLE_OK)
    fprintf(stderr, "curl_easy_perform() failed: %s\n",
            curl_easy_strerror(result));

  /* always cleanup */
  curl_easy_cleanup(curl);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **Call shape [`curl_easy_perform`](../../docs/core_catalog/bindings/net.lm2#L3224):**

  ```lm2
  net\curl\curl_easy_perform(input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-849)

  Source: [easy.c:845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L845) · [easy.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/easy.h#L43)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e6f36bbff10761af).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_perform](https://curl.se/libcurl/c/curl_easy_perform.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_formadd`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d7429ac70a754f82)

  **Call form `curl_formadd`:** variadic arguments require a finite typed specialization; the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation — source variants:** [formdata.c:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-615) · [formdata.c:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-850)

  Source: [curl.h:2662](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2662)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d7429ac70a754f82).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formadd](https://curl.se/libcurl/c/curl_formadd.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_formfree`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ca5c02049f0b8508)

  curl_formfree() is an external function to free up a whole form post chain

  **Call form `curl_formfree`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation — source variants:** [formdata.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-671) · [formdata.c:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-867)

  Source: [formdata.c:667](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/formdata.c#L667) · [curl.h:2698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2698)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ca5c02049f0b8508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formfree](https://curl.se/libcurl/c/curl_formfree.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_formget`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5d96da4dee86cf7b)

  curl_formget() Serialize a curl_httppost struct. Returns 0 on success.

  **Call form `curl_formget`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation — source variants:** [formdata.c:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-633) · [formdata.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-858)

  Source: [formdata.c:626](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/formdata.c#L626) · [curl.h:2688](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2688)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5d96da4dee86cf7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formget](https://curl.se/libcurl/c/curl_formget.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3350)

  NAME curl_mime_addpart()

  **Call shape [`curl_mime_addpart`](../../docs/core_catalog/bindings/net.lm2#L3350):**

  ```lm2
  net\curl\curl_mime_addpart(input_mime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1278) · [mime.c:2245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2245)

  Source: [mime.c:1277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1277) · [curl.h:2482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2482)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9b1e48e1140819a7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_addpart](https://curl.se/libcurl/c/curl_mime_addpart.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3051)

  NAME curl_mime_data()

  **Call shape [`curl_mime_data`](../../docs/core_catalog/bindings/net.lm2#L3051):**

  ```lm2
  net\curl\curl_mime_data(input_part input_data input_datasize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1337) · [mime.c:2279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2279)

  Source: [mime.c:1336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1336) · [curl.h:2530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2530)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6cc3058b3d13ee35).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_data](https://curl.se/libcurl/c/curl_mime_data.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3072)

  NAME curl_mime_data_cb()

  **Call shape [`curl_mime_data_cb`](../../docs/core_catalog/bindings/net.lm2#L3072):**

  ```lm2
  net\curl\curl_mime_data_cb(input_part input_datasize input_readfunc input_seekfunc input_freefunc input_arg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1479) · [mime.c:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2294)

  Source: [mime.c:1478](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1478) · [curl.h:2550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2550)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_91ae41d0baab0760).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_data_cb](https://curl.se/libcurl/c/curl_mime_data_cb.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L2993)

  NAME curl_mime_encoder()

  **Call shape [`curl_mime_encoder`](../../docs/core_catalog/bindings/net.lm2#L2993):**

  ```lm2
  net\curl\curl_mime_encoder(input_part input_encoding)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1438) · [mime.c:2272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2272)

  Source: [mime.c:1437](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1437) · [curl.h:2520](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2520)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_930fa55d6f440a7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_encoder](https://curl.se/libcurl/c/curl_mime_encoder.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3005)

  NAME curl_mime_filedata()

  **Call shape [`curl_mime_filedata`](../../docs/core_catalog/bindings/net.lm2#L3005):**

  ```lm2
  net\curl\curl_mime_filedata(input_part input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1364) · [mime.c:2287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2287)

  Source: [mime.c:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1363) · [curl.h:2540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2540)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_09ee675dbb504652).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_filedata](https://curl.se/libcurl/c/curl_mime_filedata.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3012)

  NAME curl_mime_filename()

  **Call shape [`curl_mime_filename`](../../docs/core_catalog/bindings/net.lm2#L3012):**

  ```lm2
  net\curl\curl_mime_filename(input_part input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1320) · [mime.c:2258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2258)

  Source: [mime.c:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1319) · [curl.h:2501](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2501)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_702a710aae35a2f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_filename](https://curl.se/libcurl/c/curl_mime_filename.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3359)

  NAME curl_mime_free()

  **Call shape [`curl_mime_free`](../../docs/core_catalog/bindings/net.lm2#L3359):**

  ```lm2
  net\curl\curl_mime_free(input_mime)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1094) · [mime.c:2240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2240)

  Source: [mime.c:1093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1093) · [curl.h:2473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2473)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b481787d032f339a).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_free](https://curl.se/libcurl/c/curl_mime_free.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3100)

  NAME curl_mime_headers()

  **Call shape [`curl_mime_headers`](../../docs/core_catalog/bindings/net.lm2#L3100):**

  ```lm2
  net\curl\curl_mime_headers(input_part input_headers input_take_ownership)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1461) · [mime.c:2316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2316)

  Source: [mime.c:1460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1460) · [curl.h:2573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2573)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_830f31febd312f8f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_headers](https://curl.se/libcurl/c/curl_mime_headers.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3265)

  NAME curl_mime_init()

  **Call shape [`curl_mime_init`](../../docs/core_catalog/bindings/net.lm2#L3265):**

  ```lm2
  net\curl\curl_mime_init(input_easy)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1246) · [mime.c:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2234)

  Source: [mime.c:2233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L2233) · [curl.h:2463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_3632f1ce8af6a479).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_init](https://curl.se/libcurl/c/curl_mime_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3036)

  NAME curl_mime_name()

  **Call shape [`curl_mime_name`](../../docs/core_catalog/bindings/net.lm2#L3036):**

  ```lm2
  net\curl\curl_mime_name(input_part input_name)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1303) · [mime.c:2251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2251)

  Source: [mime.c:1302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1302) · [curl.h:2492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e64a5792f2125256).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_name](https://curl.se/libcurl/c/curl_mime_name.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3085)

  NAME curl_mime_subparts()

  **Call shape [`curl_mime_subparts`](../../docs/core_catalog/bindings/net.lm2#L3085):**

  ```lm2
  net\curl\curl_mime_subparts(input_part input_subparts)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1553) · [mime.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2309)

  Source: [curl.h:2564](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2564) · [curl.h:2571](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2571)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_af47510b16345f1c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_subparts](https://curl.se/libcurl/c/curl_mime_subparts.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3024)

  NAME curl_mime_type()

  **Call shape [`curl_mime_type`](../../docs/core_catalog/bindings/net.lm2#L3024):**

  ```lm2
  net\curl\curl_mime_type(input_part input_mimetype)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [mime.c:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1412) · [mime.c:2265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2265)

  Source: [mime.c:1411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/mime.c#L1411) · [curl.h:2511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2511)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_09eb18e37e6575a5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_type](https://curl.se/libcurl/c/curl_mime_type.html) · [Repository: curl](https://github.com/curl/curl)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`p` is memory returned by a libcurl allocation-producing function; curl_free releases that allocation.

- [`net\curl_free`](../../docs/core_catalog/bindings/net.lm2#L3203)

  NAME curl_free()

  **Call shape [`curl_free`](../../docs/core_catalog/bindings/net.lm2#L3203):**

  ```lm2
  net\curl\curl_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [escape.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-339)

  Source: [escape.c:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/escape.c#L336) · [curl.h:2756](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2756)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_570104005b07b024).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_free](https://curl.se/libcurl/c/curl_free.html) · [Repository: curl](https://github.com/curl/curl)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `flags`, `m`, `f`, `r`, `s`, `c` | Flags selects global subsystems. Init_mem takes malloc/free/realloc/strdup/calloc callbacks in m/f/r/s/c. |
| `id`, `name`, `avail` | Sslset selects a TLS backend by id or name; avail returns the available backends. |
| `config`, `stamp` | Config selects trace categories. Stamp identifies the version-information structure requested by version_info. |

- [`net\curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3193)

  NAME curl_global_cleanup()

  **Upstream usage excerpt:**

  ```c
                curl_easy_strerror(result));

      /* always cleanup */
      curl_easy_cleanup(curl);
    }
    curl_global_cleanup();
    return (int)result;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **Call shape [`curl_global_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3193):**

  ```lm2
  net\curl\curl_global_cleanup()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [easy.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-289)

  Source: [easy.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L286) · [curl.h:2799](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2799)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_393d7668044fb391).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_cleanup](https://curl.se/libcurl/c/curl_global_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2340)

  NAME curl_global_init()

  **Upstream usage excerpt:**

  ```c
  {
    CURL *curl;
    CURLcode result;

    /* In Windows, this inits the Winsock stuff */
    result = curl_global_init(CURL_GLOBAL_ALL);
    if(result != CURLE_OK)
      return (int)result;

    /* get a curl handle */
    curl = curl_easy_init();
    if(curl) {
      /* First set the URL that is about to receive our POST. This URL can
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Свой HTTP endpoint для POST: postit.example.com в исходнике является заполнителем.

  **Call shape [`curl_global_init`](../../docs/core_catalog/bindings/net.lm2#L2340):**

  ```lm2
  net\curl\curl_global_init(input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-233)

  Source: [easy.c:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L229) · [curl.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2766)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_0f3b55fc07f96b64).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_init](https://curl.se/libcurl/c/curl_global_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2476)

  NAME curl_global_init_mem()

  **Call shape [`curl_global_init_mem`](../../docs/core_catalog/bindings/net.lm2#L2476):**

  ```lm2
  net\curl\curl_global_init_mem(input_flags input_m input_f input_r input_s input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-249)

  Source: [easy.c:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L245) · [curl.h:2779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2779)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_963668ef3b257294).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_init_mem](https://curl.se/libcurl/c/curl_global_init_mem.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2455)

  curl_global_sslset() globally initializes the SSL backend to use.

  **Call shape [`curl_global_sslset`](../../docs/core_catalog/bindings/net.lm2#L2455):**

  ```lm2
  net\curl\curl_global_sslset(input_id input_name input_avail)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-350)

  Source: [easy.c:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L347) · [curl.h:2867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2867)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_a4f0df4269109bcd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_sslset](https://curl.se/libcurl/c/curl_global_sslset.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2098)

  NAME curl_global_trace()

  **Call shape [`curl_global_trace`](../../docs/core_catalog/bindings/net.lm2#L2098):**

  ```lm2
  net\curl\curl_global_trace(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [easy.c:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-330)

  Source: [easy.c:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/easy.c#L327) · [curl.h:2809](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2809)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9b1e58ae188d4e29).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_trace](https://curl.se/libcurl/c/curl_global_trace.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_version`](../../docs/core_catalog/bindings/net.lm2#L3185)

  NAME curl_version()

  **Call shape [`curl_version`](../../docs/core_catalog/bindings/net.lm2#L3185):**

  ```lm2
  net\curl\curl_version()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [version.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-140)

  Source: [version.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/version.c#L130) · [curl.h:2710](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L2710)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_73b66e32017748d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_version](https://curl.se/libcurl/c/curl_version.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2066)

  NAME curl_version_info()

  **Call shape [`curl_version_info`](../../docs/core_catalog/bindings/net.lm2#L2066):**

  ```lm2
  net\curl\curl_version_info(input_stamp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [version.c:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-574)

  Source: [curl.h:3241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3241) · [curl.h:3249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3249)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_8de366afb6fc7876).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_version_info](https://curl.se/libcurl/c/curl_version_info.html) · [Repository: curl](https://github.com/curl/curl)

### Multiple transfers: multi

Multi combines transfers and reports socket, timer and completion work.

| Arguments | Purpose and use |
| --- | --- |
| `m`, `curl`, `option`, `varargs`, `info`, `pvalue`, `notification`, `error` | M manages easy handles curl. Option selects a setopt input; info selects the metric written into pvalue. Notification selects notifications; error is an error code. |
| `sockfd`, `sockp`, `s`, `ev_bitmask` | Assign associates sockp with socket sockfd. Socket_action takes socket s and readiness mask ev_bitmask. |
| `read_fd_set`, `write_fd_set`, `exc_fd_set`, `max_fd`, `running_handles`, `msgs_in_queue` | Fdset fills waiting sets and max_fd. Running_handles receives the number of unfinished transfers; msgs_in_queue receives the messages remaining after info_read. |
| `extra_fds`, `extra_nfds`, `timeout_ms`, `ret` | Poll/wait includes extra_nfds extra descriptors in extra_fds, waits up to timeout_ms milliseconds, and returns the ready count through ret. Multi_timeout writes the recommended delay to timeout_ms. |
| `ufds`, `size`, `fd_count` | Waitfds fills ufds with capacity size entries; fd_count reports the required descriptor count. |

- [`net\curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2538)

  Name: curl_multi_add_handle()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c
  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);

      if(!mresult)
        /* wait for activity, timeout or "nothing" */
        mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_multi_add_handle`](../../docs/core_catalog/bindings/net.lm2#L2538):**

  ```lm2
  net\curl\curl_multi_add_handle(input_m input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-573)

  Source: [multi.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L128) · [multi.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6221abd410beecac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_add_handle](https://curl.se/libcurl/c/curl_multi_add_handle.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2524)

  Name: curl_multi_assign()

  **Result:** CURLM error code.

  **Call shape [`curl_multi_assign`](../../docs/core_catalog/bindings/net.lm2#L2524):**

  ```lm2
  net\curl\curl_multi_assign(input_m input_sockfd input_sockp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:3835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3835)

  Source: [multi.h:441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L441) · [multi.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cb05bf14aa944f2f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_assign](https://curl.se/libcurl/c/curl_multi_assign.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3277)

  Name: curl_multi_cleanup()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  curl_global_cleanup();

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_multi_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3277):**

  ```lm2
  net\curl\curl_multi_cleanup(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:2984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-2984)

  Source: [multi.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L219) · [multi.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2b628589caaae459).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_cleanup](https://curl.se/libcurl/c/curl_multi_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2566)

  Name: curl_multi_fdset()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_fdset`](../../docs/core_catalog/bindings/net.lm2#L2566):**

  ```lm2
  net\curl\curl_multi_fdset(input_m input_read_fd_set input_write_fd_set input_exc_fd_set input_max_fd)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1240)

  Source: [multi.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L148) · [multi.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L157)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_6894d80b99b9bf51).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_fdset](https://curl.se/libcurl/c/curl_multi_fdset.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3295)

  Name: curl_multi_get_handles()

  **Result:** NULL on failure, otherwise a CURL **array pointer

  **Call shape [`curl_multi_get_handles`](../../docs/core_catalog/bindings/net.lm2#L3295):**

  ```lm2
  net\curl\curl_multi_get_handles(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:3916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3916)

  Source: [multi.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L453) · [multi.h:463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L463)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_8a04cab82b5f6cf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_get_handles](https://curl.se/libcurl/c/curl_multi_get_handles.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2492)

  Name: curl_multi_get_offt()

  **Result:** CULRM_OK or error when value could not be obtained.

  **Call shape [`curl_multi_get_offt`](../../docs/core_catalog/bindings/net.lm2#L2492):**

  ```lm2
  net\curl\curl_multi_get_offt(input_m input_info input_pvalue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:3946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3946)

  Source: [multi.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L485) · [multi.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_76cacf19caab702f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_get_offt](https://curl.se/libcurl/c/curl_multi_get_offt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2581)

  Name: curl_multi_info_read()

  **Result:** A pointer to a filled-in struct, or NULL if it failed or ran out
  of structs. It also writes the number of messages left in the
  queue (after this read) in the integer the second argument points
  to.

  **Call shape [`curl_multi_info_read`](../../docs/core_catalog/bindings/net.lm2#L2581):**

  ```lm2
  net\curl\curl_multi_info_read(input_m input_msgs_in_queue)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:3094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3094)

  Source: [multi.c:3087](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/multi.c#L3087) · [multi.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L231)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_4f4cb555673f7a53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_info_read](https://curl.se/libcurl/c/curl_multi_info_read.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3159)

  Name: curl_multi_init()

  **Result:** a new CURLM handle to use in all 'curl_multi' functions.

  **Upstream usage excerpt:**

  ```c

  /* set the options (I left out a few, you get the point anyway) */
  curl_easy_setopt(curl, CURLOPT_URL, "https://www.example.com/");

  /* init a multi stack */
  multi = curl_multi_init();
  if(multi) {

    /* add the individual transfers */
    curl_multi_add_handle(multi, curl);

    do {
      CURLMcode mresult = curl_multi_perform(multi, &still_running);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_multi_init`](../../docs/core_catalog/bindings/net.lm2#L3159):**

  ```lm2
  net\curl\curl_multi_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [multi.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-377)

  Source: [multi.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L119) · [multi.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_75f95689eb694736).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_init](https://curl.se/libcurl/c/curl_multi_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2670)

  **Call shape [`curl_multi_notify_disable`](../../docs/core_catalog/bindings/net.lm2#L2670):**

  ```lm2
  net\curl\curl_multi_notify_disable(input_m input_notification)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:4226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-4226)

  Source: [multi.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L551)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_cbe9e8522921dcf7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_notify_disable](https://curl.se/libcurl/c/curl_multi_notify_disable.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2676)

  **Call shape [`curl_multi_notify_enable`](../../docs/core_catalog/bindings/net.lm2#L2676):**

  ```lm2
  net\curl\curl_multi_notify_enable(input_m input_notification)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:4214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-4214)

  Source: [multi.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L554)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c0f53e28574d6bb9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_notify_enable](https://curl.se/libcurl/c/curl_multi_notify_enable.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2595)

  Name: curl_multi_perform()

  **Result:** CURLMcode type, general multi error code. *NOTE* that this only
  returns errors etc regarding the whole multi stack. There might
  still have occurred problems on individual transfers even when
  this returns OK.

  **Upstream usage excerpt:**

  ```c

  /* add the individual transfers */
  curl_multi_add_handle(multi, curl);

  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_multi_perform`](../../docs/core_catalog/bindings/net.lm2#L2595):**

  ```lm2
  net\curl\curl_multi_perform(input_m input_running_handles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-2972)

  Source: [multi.h:200](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L200) · [multi.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L216)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_eaefb387b512de84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_perform](https://curl.se/libcurl/c/curl_multi_perform.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2647)

  Name: curl_multi_poll()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c
  do {
    CURLMcode mresult = curl_multi_perform(multi, &still_running);

    if(!mresult)
      /* wait for activity, timeout or "nothing" */
      mresult = curl_multi_poll(multi, NULL, 0, 1000, NULL);

    if(mresult) {
      fprintf(stderr, "curl_multi_poll() failed, code %d.\n",
              (int)mresult);
      break;
    }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_multi_poll`](../../docs/core_catalog/bindings/net.lm2#L2647):**

  ```lm2
  net\curl\curl_multi_poll(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:1660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1660)

  Source: [multi.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L177) · [multi.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d0627e579b718477).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_poll](https://curl.se/libcurl/c/curl_multi_poll.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2546)

  Name: curl_multi_remove_handle()

  **Result:** CURLMcode type, general multi error code.

  **Upstream usage excerpt:**

  ```c
          break;
        }

      } while(still_running);

      curl_multi_remove_handle(multi, curl);

      curl_multi_cleanup(multi);
    }

    curl_easy_cleanup(curl);
  }

  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: curl; COPYING retained. Execution: NOT_RUN. Source prerequisites: Доступный сервер по URL, указанному в исходнике; для HTTPS — доверенный CA bundle.

  **Call shape [`curl_multi_remove_handle`](../../docs/core_catalog/bindings/net.lm2#L2546):**

  ```lm2
  net\curl\curl_multi_remove_handle(input_m input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-884)

  Source: [multi.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L138) · [multi.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L145)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_834406933edd29b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_remove_handle](https://curl.se/libcurl/c/curl_multi_remove_handle.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e68ae901e3f85f95)

  Name: curl_multi_setopt()

  **Result:** CURLM error code.

  **Call form `curl_multi_setopt`:** variadic arguments require a finite typed specialization

  **C implementation:** [multi.c:3330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

  Source: [multi.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L431) · [multi.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L438)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_e68ae901e3f85f95).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_setopt](https://curl.se/libcurl/c/curl_multi_setopt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dcd9e803d8780000)

  we define curl_multi_socket() in the public multi.h header

  **Call form `curl_multi_socket`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [multi.c:3464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3464)

  Source: [multi.c:3461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/lib/multi.c#L3461) · [multi.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L317)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_dcd9e803d8780000).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket](https://curl.se/libcurl/c/curl_multi_socket.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2508)

  **Call shape [`curl_multi_socket_action`](../../docs/core_catalog/bindings/net.lm2#L2508):**

  ```lm2
  net\curl\curl_multi_socket_action(input_m input_s input_ev_bitmask input_running_handles)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:3476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3476)

  Source: [multi.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_522636ed3c383508).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket_action](https://curl.se/libcurl/c/curl_multi_socket_action.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_socket_all`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f751f4889c267db)

  **Call form `curl_multi_socket_all`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

  **C implementation:** [multi.c:3489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3489)

  Source: [multi.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L325)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_2f751f4889c267db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket_all](https://curl.se/libcurl/c/curl_multi_socket_all.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L1881)

  Name: curl_multi_strerror()

  **Result:** A pointer to a null-terminated error message.

  **Call shape [`curl_multi_strerror`](../../docs/core_catalog/bindings/net.lm2#L1881):**

  ```lm2
  net\curl\curl_multi_strerror(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [strerror.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-326)

  Source: [multi.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L262) · [multi.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_27f1032fcae3c447).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_strerror](https://curl.se/libcurl/c/curl_multi_strerror.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2609)

  Name: curl_multi_timeout()

  **Result:** CURLM error code.

  **Call shape [`curl_multi_timeout`](../../docs/core_catalog/bindings/net.lm2#L2609):**

  ```lm2
  net\curl\curl_multi_timeout(input_m input_timeout_ms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:3562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3562)

  Source: [multi.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L334) · [multi.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L343)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_5ce1f93c1fee37d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_timeout](https://curl.se/libcurl/c/curl_multi_timeout.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2658)

  Name: curl_multi_wait()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_wait`](../../docs/core_catalog/bindings/net.lm2#L2658):**

  ```lm2
  net\curl\curl_multi_wait(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1644)

  Source: [multi.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L163) · [multi.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L171)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_ba9e42482d3e61cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_wait](https://curl.se/libcurl/c/curl_multi_wait.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2627)

  Name: curl_multi_waitfds()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_waitfds`](../../docs/core_catalog/bindings/net.lm2#L2627):**

  ```lm2
  net\curl\curl_multi_waitfds(input_m input_ufds input_size input_fd_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:1295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1295)

  Source: [multi.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L522) · [multi.h:531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L531)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_b5834e5ab3ef66e6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_waitfds](https://curl.se/libcurl/c/curl_multi_waitfds.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3284)

  Name: curl_multi_wakeup()

  **Result:** CURLMcode type, general multi error code.

  **Call shape [`curl_multi_wakeup`](../../docs/core_catalog/bindings/net.lm2#L3284):**

  ```lm2
  net\curl\curl_multi_wakeup(input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [multi.c:1676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1676)

  Source: [multi.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L191) · [multi.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/multi.h#L198)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_469c91b150b07d33).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_wakeup](https://curl.se/libcurl/c/curl_multi_wakeup.html) · [Repository: curl](https://github.com/curl/curl)

### Shared transfer data

A share object shares selected data between transfers and specifies locking callbacks.

`sh`, `option`, `varargs`, `error` — Sh holds shared transfer data. Option selects shared data or a locking callback and determines its additional argument. Error selects an error description.

- [`net\curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3305)

  **Call shape [`curl_share_cleanup`](../../docs/core_catalog/bindings/net.lm2#L3305):**

  ```lm2
  net\curl\curl_share_cleanup(input_sh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [curl_share.c:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-359)

  Source: [curl.h:3111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3111)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_688125b227f6fc79).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_cleanup](https://curl.se/libcurl/c/curl_share_cleanup.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3167)

  **Call shape [`curl_share_init`](../../docs/core_catalog/bindings/net.lm2#L3167):**

  ```lm2
  net\curl\curl_share_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [curl_share.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-71)

  Source: [curl.h:3109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3109)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_d160282d49209f43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_init](https://curl.se/libcurl/c/curl_share_init.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_share_setopt`](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_81698f100422a8a8)

  **Call form `curl_share_setopt`:** variadic arguments require a finite typed specialization

  **C implementation:** [curl_share.c:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-194)

  Source: [curl.h:3110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3110)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_81698f100422a8a8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_setopt](https://curl.se/libcurl/c/curl_share_setopt.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L1942)

  NAME curl_share_strerror()

  **Call shape [`curl_share_strerror`](../../docs/core_catalog/bindings/net.lm2#L1942):**

  ```lm2
  net\curl\curl_share_strerror(input_error)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [strerror.c:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-385)

  Source: [curl.h:3262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3262) · [curl.h:3271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/curl.h#L3271)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_1696662a194137b0).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_strerror](https://curl.se/libcurl/c/curl_share_strerror.html) · [Repository: curl](https://github.com/curl/curl)

### Sending and receiving data

Operations transfer the next chunk or report received data; interpret the result together with the transfer length.

| Arguments | Purpose and use |
| --- | --- |
| `curl`, `buffer`, `buffer_arg`, `buflen`, `recv`, `sent`, `metap` | Curl is the WebSocket connection. Recv fills buffer and returns the byte count through recv and frame metadata through metap. Send reads buflen bytes from buffer_arg and returns sent. |
| `flags`, `fragsize`, `frame_len` | Flags selects frame type and send behavior. With CURLWS_OFFSET, fragsize declares the full frame size when sending in parts; frame_len supplies the start_frame payload size. Sizes are byte counts. |

- [`net\curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3240)

  bits for the CURLOPT_WS_OPTIONS bitmask:

  **Call shape [`curl_ws_meta`](../../docs/core_catalog/bindings/net.lm2#L3240):**

  ```lm2
  net\curl\curl_ws_meta(input_curl)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [ws.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1948) · [ws.c:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2060)

  Source: [websockets.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L88) · [websockets.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_c968663621a573d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_meta](https://curl.se/libcurl/c/curl_ws_meta.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L2855)

  NAME curl_ws_recv()

  **Call shape [`curl_ws_recv`](../../docs/core_catalog/bindings/net.lm2#L2855):**

  ```lm2
  net\curl\curl_ws_recv(input_curl input_buffer input_buflen input_recv input_metap)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [ws.c:1596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1596) · [ws.c:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2034)

  Source: [websockets.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L47) · [websockets.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L55)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_7269e28ba48a2bf5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_recv](https://curl.se/libcurl/c/curl_ws_recv.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2806)

  NAME curl_ws_send()

  **Call shape [`curl_ws_send`](../../docs/core_catalog/bindings/net.lm2#L2806):**

  ```lm2
  net\curl\curl_ws_send(input_curl input_buffer_arg input_buflen input_sent input_fragsize input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [ws.c:1855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1855) · [ws.c:2046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2046)

  Source: [websockets.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L62) · [websockets.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L70)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_bf206ba5de51853b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_send](https://curl.se/libcurl/c/curl_ws_send.html) · [Repository: curl](https://github.com/curl/curl)

- [`net\curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L2885)

  NAME curl_ws_start_frame()

  **Call shape [`curl_ws_start_frame`](../../docs/core_catalog/bindings/net.lm2#L2885):**

  ```lm2
  net\curl\curl_ws_start_frame(input_curl input_flags input_frame_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [ws.c:1963](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1963) · [ws.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2066)

  Source: [websockets.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L75) · [websockets.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/curl/include/curl/websockets.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/base_curl.md#method-capi_9583a41df0c18242).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_start_frame](https://curl.se/libcurl/c/curl_ws_start_frame.html) · [Repository: curl](https://github.com/curl/curl)

[All operator groups](../operators.en.md) · [Network operations](net.en.md)
