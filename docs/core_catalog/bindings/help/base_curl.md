# base:curl — method reference

Pinned source version: `8.23.0`. License: curl; COPYING retained.

<a id="example"></a>
## LMX example · `curl_strequal`

The address uses `HTTP` while the protocol list uses `http`. Supply both as zero-terminated C strings.

```lm2
SameProtocol:
    const: @char: supplied
    const: @char: expected
    return: int
    run:
        return: net\curl\curl_strequal(supplied expected)
```

A result of 1 means the names match when ASCII letter case is ignored.

[`curl_strequal`](#method-capi_24a6fc47304e058f)

## Practical examples

- [Change a URL path with correct escaping](#scenario-more_systems_curl_url_parts)

## Function examples

[`curl_easy_getinfo_activesocket`](#worked-capi_041bb469d3981de5) · [`curl_easy_getinfo_certinfo`](#worked-capi_71867c21a4060fd2) · [`curl_easy_getinfo_cookielist`](#worked-capi_5bd8bd198bc578b7) · [`curl_easy_getinfo_effective_url`](#worked-capi_7b203014f78d8912)

[`curl_easy_getinfo_response_code`](#worked-capi_cf6f10ba3fefb776) · [`curl_easy_getinfo_size_download_t`](#worked-capi_46f10466f2814998) · [`curl_easy_getinfo_tls_ssl_ptr`](#worked-capi_1c543750085015d0) · [`curl_easy_getinfo_total_time`](#worked-capi_24ad6ec9182dd704)

[`curl_easy_setopt_chunk_bgn_function`](#worked-capi_2586e6260bf390c4) · [`curl_easy_setopt_chunk_end_function`](#worked-capi_62f13ac2eff6708f) · [`curl_easy_setopt_closesocketfunction`](#worked-capi_e42afc6b152f409e) · [`curl_easy_setopt_conv_from_network_function`](#worked-capi_92b588d04ba30ab4)

[`curl_easy_setopt_curlu`](#worked-capi_1faa1ea1b41eda07) · [`curl_easy_setopt_debugfunction`](#worked-capi_dddcfdf81bdd6edd) · [`curl_easy_setopt_errorbuffer`](#worked-capi_2c770dc064774799) · [`curl_easy_setopt_fnmatch_function`](#worked-capi_d1a8d3c433beab28)

[`curl_easy_setopt_hstsreadfunction`](#worked-capi_e183e38a563c16a1) · [`curl_easy_setopt_hstswritefunction`](#worked-capi_42f6fb76f9a66ed1) · [`curl_easy_setopt_httpheader`](#worked-capi_cd8c5be376c57fe5) · [`curl_easy_setopt_httppost`](#worked-capi_ad73eb4bd142e7b3)

[`curl_easy_setopt_infilesize_large`](#worked-capi_cb22c5eb1211a1a3) · [`curl_easy_setopt_interleavefunction`](#worked-capi_b62388d25c4691ec) · [`curl_easy_setopt_ioctlfunction`](#worked-capi_eb3aaa15c7b77d2b) · [`curl_easy_setopt_mimepost`](#worked-capi_7c8e58db67765ab8)

[`curl_easy_setopt_opensocketfunction`](#worked-capi_b9f3ab5aa48bb728) · [`curl_easy_setopt_postfields`](#worked-capi_df65aac35b6dd71d) · [`curl_easy_setopt_prereqfunction`](#worked-capi_851ec29a8dbf6da2) · [`curl_easy_setopt_progressfunction`](#worked-capi_f8c099c40fe319ba)

[`curl_easy_setopt_readfunction`](#worked-capi_a84a3d416eff9faa) · [`curl_easy_setopt_resolver_start_function`](#worked-capi_bb21757badaa54e4) · [`curl_easy_setopt_seekfunction`](#worked-capi_f66d72a3126c2e4c) · [`curl_easy_setopt_share`](#worked-capi_02e8c04c6270368e)

[`curl_easy_setopt_sockoptfunction`](#worked-capi_fff172a9e68896d7) · [`curl_easy_setopt_ssh_hostkeyfunction`](#worked-capi_1655242d77493420) · [`curl_easy_setopt_ssh_keyfunction`](#worked-capi_cba389d5d1d9133d) · [`curl_easy_setopt_ssl_ctx_function`](#worked-capi_20bddeea57719574)

[`curl_easy_setopt_stderr`](#worked-capi_a73dcead24380559) · [`curl_easy_setopt_stream_depends`](#worked-capi_4abbf7a853f41760) · [`curl_easy_setopt_timeout_ms`](#worked-capi_4917216838ac4ff3) · [`curl_easy_setopt_trailerfunction`](#worked-capi_fc270ae18b6eaf82)

[`curl_easy_setopt_url`](#worked-capi_979a7bf098201461) · [`curl_easy_setopt_writedata`](#worked-capi_39d6a2a49c67622e) · [`curl_easy_setopt_writefunction`](#worked-capi_f3bffa7b9a42dd97) · [`curl_easy_setopt_xferinfofunction`](#worked-capi_7dc95a54224e822a)

[`curl_easy_strerror`](#worked-capi_2f7fae68b63fb233) · [`curl_free`](#worked-capi_570104005b07b024) · [`curl_mime_filename`](#worked-capi_702a710aae35a2f4) · [`curl_multi_get_handles`](#worked-capi_8a04cab82b5f6cf5)

[`curl_multi_setopt_content_length_penalty_size`](#worked-capi_190857a67dbf4492) · [`curl_multi_setopt_max_total_connections`](#worked-capi_0df37b342782d84a) · [`curl_multi_setopt_notifyfunction`](#worked-capi_ff9b392e35f0d885) · [`curl_multi_setopt_pipelining_site_bl`](#worked-capi_64fb6b4273df88e3)

[`curl_multi_setopt_pushfunction`](#worked-capi_c0d61211967ca896) · [`curl_multi_setopt_socketdata`](#worked-capi_6d10a95f27f1aaf7) · [`curl_multi_setopt_socketfunction`](#worked-capi_ee648cfb5e74f23a) · [`curl_multi_setopt_timerfunction`](#worked-capi_43d9c9c1dd3b5942)

[`curl_pushheader_bynum`](#worked-capi_51bbd504ea7aa380) · [`curl_share_strerror`](#worked-capi_1696662a194137b0) · [`curl_version_info`](#worked-capi_8de366afb6fc7876) · [`curl_ws_meta`](#worked-capi_c968663621a573d8)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_225046a52fbf3ea1"></a>
## `curl_easy_cleanup`

curl_easy_cleanup() is the external interface to cleaning/freeing the given easy handle.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

```c
CURL_EXTERN void curl_easy_cleanup ( CURL * curl )
```

**Native result:** `void`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**Call shape [`curl_easy_cleanup`](../net.lm2#L3295):**

```lm2
net\curl\curl_easy_cleanup(input_curl)
```

**C implementation:** [easy.c:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-883)

Source: [easy.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-879) · [easy.h:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-44) · [LMX adapter: net.lm2:3290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3290) · [http-post.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_cleanup](https://curl.se/libcurl/c/curl_easy_cleanup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_beaf9af516f52561"></a>
## `curl_easy_duphandle`

NAME curl_easy_duphandle()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `@CURL`.

```c
CURL_EXTERN CURL * curl_easy_duphandle ( CURL * curl )
```

**Native result:** `CURL *`.

**Call shape [`curl_easy_duphandle`](../net.lm2#L3260):**

```lm2
net\curl\curl_easy_duphandle(input_curl)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Creates a new curl session handle with the same options set for the handle
passed in. Duplicating a handle could only be a matter of cloning data and
options, internal state info and things like persistent connections cannot
be transferred. It is useful in multi-threaded applications when you can run
curl_easy_duphandle() for each new thread to avoid a series of identical
curl_easy_setopt() invokes in every thread.

curl_easy_duphandle() is an external interface to allow duplication of a
given input easy handle. The returned handle will be a new working handle
with all options set exactly as the input source handle.

</details>

**C implementation:** [easy.c:1002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1002)

Source: [easy.c:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-997) · [easy.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-61) · [LMX adapter: net.lm2:3254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3254) · [easy.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-73) · [LMX adapter: net.lm2:3254](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_duphandle](https://curl.se/libcurl/c/curl_easy_duphandle.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d906f296f48c763b"></a>
## `curl_easy_escape`

NAME curl_easy_escape()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `string` | `const: @char` | Character data processed by this text operation. † |
| `length` | `int` | Number of input bytes to percent-encode/decode; zero requests a NUL-terminated input string. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_easy_escape ( CURL * curl , const char * string , int length )
```

**Native result:** `char *`.

**Call shape [`curl_easy_escape`](../net.lm2#L2760):**

```lm2
net\curl\curl_easy_escape(input_curl input_string input_length)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Escapes URL strings (converts all letters consider illegal in URLs to their
%XX versions). This function returns a new allocated string or NULL if an
error occurred.

Escapes for URL the given unescaped string of given length.
'data' is ignored since 7.82.0.

</details>

**C implementation:** [escape.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-156)

Source: [escape.c:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-153) · [curl.h:2719](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2719) · [LMX adapter: net.lm2:2750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2750) · [curl.h:2728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2728) · [LMX adapter: net.lm2:2750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2750)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_escape](https://curl.se/libcurl/c/curl_easy_escape.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_64e04b4d26bae66b"></a>
## `curl_easy_getinfo`

NAME curl_easy_getinfo()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `info` | `CURLINFO` | CURLINFO selector identifying the transfer information to retrieve. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_getinfo ( CURL * curl , CURLINFO info , ... )
```

**Native result:** `CURLcode`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Request internal information from the curl session with this function.
The third argument MUST be pointing to the specific type of the used option
which is documented in each man page of the option. The data pointed to
is filled in accordingly and can be relied upon only if the function
returns CURLE_OK. This function is intended to get used *AFTER* a performed
transfer, all results from this function are undefined until the transfer
is completed.

</details>

**C implementation:** [easy.c:902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

Source: [easy.h:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-46) · [LMX description: base_curl.lmx:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-193) · [easy.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-59) · [LMX description: base_curl.lmx:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-193) · [progressfunc.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fprogressfunc.c&lang=en#line-50)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_getinfo](https://curl.se/libcurl/c/curl_easy_getinfo.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_041bb469d3981de5"></a>
## `curl_easy_getinfo_activesocket`

Stores the active connection socket or CURL_SOCKET_BAD if no socket is available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `socket` | `@curl_socket_t` | Receives the socket descriptor. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_ACTIVESOCKET, socket);
```

**Call shape [`curl_easy_getinfo_activesocket`](../typed/curl.lm2#L425):**

```lm2
net\curl\curl_easy_getinfo_activesocket(input_easy input_socket)
```

<a id="worked-capi_041bb469d3981de5"></a>
**LMX example · `curl_easy_getinfo_activesocket`**

After the transfer, check whether the connection has an active socket.

```lm2
net\curl\curl_socket_t: socket
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_activesocket(easy, @socket)
int: connected := status = 0 && socket != CurlNative\CURL_SOCKET_BAD()
```

A successful query may still return `CURL_SOCKET_BAD`. In that case there is no socket for the event loop to monitor.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_71867c21a4060fd2"></a>
## `curl_easy_getinfo_certinfo`

Stores a pointer to the server certificate details. Enable CURLOPT_CERTINFO before the transfer to collect them.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `certificates` | `@@struct_curl_certinfo` | Receives the certificate chain information pointer. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_CERTINFO, certificates);
```

**Call shape [`curl_easy_getinfo_certinfo`](../typed/curl.lm2#L401):**

```lm2
net\curl\curl_easy_getinfo_certinfo(input_easy input_certificates)
```

<a id="worked-capi_71867c21a4060fd2"></a>
**LMX example · `curl_easy_getinfo_certinfo`**

Enable `CURLOPT_CERTINFO` before the HTTPS request and read the certificate chain details after the transfer.

```lm2
@net\curl\struct_curl_certinfo: chain
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_certinfo(easy, @chain)
int: readable := status = 0 && chain != 0
```

When `readable` is 1, check `num_of_certs` for the certificate count. It can be zero. Libcurl owns the storage.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_5bd8bd198bc578b7"></a>
## `curl_easy_getinfo_cookielist`

Writes the list of known cookies to cookies. The caller releases the list with curl_slist_free_all.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `cookies` | `@@struct_curl_slist` | Receives the cookie list pointer. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_COOKIELIST, cookies);
```

**Call shape [`curl_easy_getinfo_cookielist`](../typed/curl.lm2#L417):**

```lm2
net\curl\curl_easy_getinfo_cookielist(input_easy input_cookies)
```

<a id="worked-capi_5bd8bd198bc578b7"></a>
**LMX example · `curl_easy_getinfo_cookielist`**

Ask for a copy of the cookie list to find out whether libcurl has stored any cookies.

```lm2
@net\curl\struct_curl_slist: cookies
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_cookielist(easy, @cookies)
int: hasCookies := status = 0 && cookies != 0
if: hasCookies
    net\curl\curl_slist_free_all(cookies)
```

An empty list leaves `hasCookies` at 0. Release a nonempty list once the test is complete.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_7b203014f78d8912"></a>
## `curl_easy_getinfo_effective_url`

Stores a pointer to the last requested URL after redirects. The string belongs to libcurl.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `url` | `@@char` | Receives the effective URL string pointer. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_EFFECTIVE_URL, url);
```

**Call shape [`curl_easy_getinfo_effective_url`](../typed/curl.lm2#L457):**

```lm2
net\curl\curl_easy_getinfo_effective_url(input_easy input_url)
```

<a id="worked-capi_7b203014f78d8912"></a>
**LMX example · `curl_easy_getinfo_effective_url`**

After following a redirect from `/old` to `/new`, retrieve the final request URL.

```lm2
@char: finalUrl
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_effective_url(easy, @finalUrl)
int: canRead := status = 0 && finalUrl != 0
```

When `canRead` is 1, `finalUrl` points to the full URL. Copy the string if you need it after releasing the handle.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_cf6f10ba3fefb776"></a>
## `curl_easy_getinfo_response_code`

Stores the last server response code. The field is zero if no response has arrived.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `status` | `@long` | Receives the server response code. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_RESPONSE_CODE, status);
```

**Call shape [`curl_easy_getinfo_response_code`](../typed/curl.lm2#L449):**

```lm2
net\curl\curl_easy_getinfo_response_code(input_easy input_status)
```

<a id="worked-capi_cf6f10ba3fefb776"></a>
**LMX example · `curl_easy_getinfo_response_code`**

After an HTTP request, check whether the server returned 404. The easy handle retains details of the last transfer.

```lm2
long: response := 0
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_response_code(easy, @response)
int: notFound := status = 0 && response = 404
```

A zero status means the query succeeded. Only then do we compare the server response with 404.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_46f10466f2814998"></a>
## `curl_easy_getinfo_size_download_t`

Stores the size of the downloaded data in bytes, excluding headers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `bytes` | `@curl_off_t` | Receives the downloaded byte count. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_SIZE_DOWNLOAD_T, bytes);
```

**Call shape [`curl_easy_getinfo_size_download_t`](../typed/curl.lm2#L409):**

```lm2
net\curl\curl_easy_getinfo_size_download_t(input_easy input_bytes)
```

<a id="worked-capi_46f10466f2814998"></a>
**LMX example · `curl_easy_getinfo_size_download_t`**

Check the downloaded data against an expected length of 4,096 bytes using the easy handle after a transfer.

```lm2
net\curl\curl_off_t: bytes := 0
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_size_download_t(easy, @bytes)
int: completeLength := status = 0 && bytes = 4096
```

The check succeeds only if we obtained the length and it equals 4,096. Headers are excluded.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_1c543750085015d0"></a>
## `curl_easy_getinfo_tls_ssl_ptr`

Provides details of the current TLS session through a pointer owned by libcurl.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `session` | `@@struct_curl_tlssessioninfo` | Receives the TLS session information pointer. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_TLS_SSL_PTR, session);
```

**Call shape [`curl_easy_getinfo_tls_ssl_ptr`](../typed/curl.lm2#L433):**

```lm2
net\curl\curl_easy_getinfo_tls_ssl_ptr(input_easy input_session)
```

<a id="worked-capi_1c543750085015d0"></a>
**LMX example · `curl_easy_getinfo_tls_ssl_ptr`**

Query the TLS implementation during an HTTPS transfer.

```lm2
@net\curl\struct_curl_tlssessioninfo: session
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_tls_ssl_ptr(easy, @session)
int: hasInfo := status = 0 && session != 0
```

When `hasInfo` is 1, inspect the `internals` field. It can be null. Use the information pointer immediately while libcurl owns the data.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_24ad6ec9182dd704"></a>
## `curl_easy_getinfo_total_time`

Stores the total duration of the last transfer in seconds, including connection setup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `seconds` | `@double` | Receives elapsed time in seconds. |

**LMX result type:** `CURLcode`.

```c
curl_easy_getinfo(easy, CURLINFO_TOTAL_TIME, seconds);
```

**Call shape [`curl_easy_getinfo_total_time`](../typed/curl.lm2#L441):**

```lm2
net\curl\curl_easy_getinfo_total_time(input_easy input_seconds)
```

<a id="worked-capi_24ad6ec9182dd704"></a>
**LMX example · `curl_easy_getinfo_total_time`**

Did the last transfer on the easy handle take more than a quarter of a second?

```lm2
double: seconds := 0.0
net\curl\CURLcode: status := net\curl\curl_easy_getinfo_total_time(easy, @seconds)
int: slow := status = 0 && seconds > 0.25
```

A duration of 0.30 seconds exceeds the threshold. Exactly 0.25 seconds is within the limit.

**C implementation** [easy.c:902 (curl_easy_getinfo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-902)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d0c2ec1b38c6544e"></a>
## `curl_easy_header`

public API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `name` | `const: @char` | HTTP header field name to look up. † |
| `nameindex` | `size_t` | Zero-based occurrence of this header name among repeated fields. † |
| `origin` | `uint` | Mask of header origins to search: ordinary response, trailer, CONNECT, informational or pseudo-header. † |
| `request` | `int` | Request index within the transfer history whose headers are selected. † |
| `hout` | `@@struct_curl_header` | Receives the selected header record with its name, value, repetition count and origin. † |

**LMX result type:** `CURLHcode`.

```c
CURL_EXTERN CURLHcode curl_easy_header ( CURL * curl , const char * name , size_t nameindex , unsigned int origin , int request , struct curl_header * * hout )
```

**Native result:** `CURLHcode`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_easy_header`](../net.lm2#L2800):**

```lm2
net\curl\curl_easy_header(input_curl input_name input_nameindex input_origin input_request input_hout)
```

**C implementation — source variants:** [headers.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-56) · [headers.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-485)

Source: [headers.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-55) · [header.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=en#line-58) · [LMX adapter: net.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2782) · [headerapi.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fheaderapi.c&lang=en#line-65)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_header](https://curl.se/libcurl/c/curl_easy_header.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_bb3a1e7def17c747"></a>
## `curl_easy_init`

curl_easy_init() is the external interface to alloc, setup and init an easy handle that is returned. If anything goes wrong, NULL is returned.

### Arguments

No arguments.

**LMX result type:** `@CURL`.

```c
CURL_EXTERN CURL * curl_easy_init ( void )
```

**Native result:** `CURL *`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**Call shape [`curl_easy_init`](../net.lm2#L3195):**

```lm2
net\curl\curl_easy_init()
```

**C implementation:** [easy.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-368)

Source: [easy.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-364) · [easy.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-41) · [LMX adapter: net.lm2:3188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3188) · [http-post.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-43)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_init](https://curl.se/libcurl/c/curl_easy_init.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2a234657cd441322"></a>
## `curl_easy_nextheader`

public API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `origin` | `uint` | Mask of header origins to search: ordinary response, trailer, CONNECT, informational or pseudo-header. † |
| `request` | `int` | Request index within the transfer history whose headers are selected. † |
| `prev` | `@struct_curl_header` | Previous header record used to continue header enumeration. † |

**LMX result type:** `@struct_curl_header`.

```c
CURL_EXTERN struct curl_header * curl_easy_nextheader ( CURL * curl , unsigned int origin , int request , struct curl_header * prev )
```

**Native result:** `struct curl_header *`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_easy_nextheader`](../net.lm2#L2937):**

```lm2
net\curl\curl_easy_nextheader(input_curl input_origin input_request input_prev)
```

**C implementation — source variants:** [headers.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-218) · [headers.c:501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-501)

Source: [headers.c:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fheaders.c&lang=en#line-217) · [header.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fheader.h&lang=en#line-65) · [LMX adapter: net.lm2:2924](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2924) · [headerapi.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fheaderapi.c&lang=en#line-74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_nextheader](https://curl.se/libcurl/c/curl_easy_nextheader.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d83f346608fa9c1c"></a>
## `curl_easy_option_by_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `id` | `CURLoption` | CURLoption identifier whose metadata is requested. † |

**LMX result type:** `const: @struct_curl_easyoption`.

```c
CURL_EXTERN const struct curl_easyoption * curl_easy_option_by_id ( CURLoption id )
```

**Native result:** `const struct curl_easyoption *`.

**Call shape [`curl_easy_option_by_id`](../net.lm2#L2097):**

```lm2
net\curl\curl_easy_option_by_id(input_id)
```

**C implementation — source variants:** [easygetopt.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-59) · [easygetopt.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-85)

Source: [options.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=en#line-62) · [LMX adapter: net.lm2:2092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2092)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_by_id](https://curl.se/libcurl/c/curl_easy_option_by_id.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_aaf3d553857445ad"></a>
## `curl_easy_option_by_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Textual easy-option name to look up in the option registry. † |

**LMX result type:** `const: @struct_curl_easyoption`.

```c
CURL_EXTERN const struct curl_easyoption * curl_easy_option_by_name ( const char * name )
```

**Native result:** `const struct curl_easyoption *`.

**Call shape [`curl_easy_option_by_name`](../net.lm2#L2159):**

```lm2
net\curl\curl_easy_option_by_name(input_name)
```

**C implementation — source variants:** [easygetopt.c:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-53) · [easygetopt.c:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-79)

Source: [options.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=en#line-59) · [LMX adapter: net.lm2:2154](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_by_name](https://curl.se/libcurl/c/curl_easy_option_by_name.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_3631c6d89d8fbb87"></a>
## `curl_easy_option_next`

Iterates over available options

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `prev` | `const: @struct_curl_easyoption` | Previous option-metadata record used to continue enumeration. † |

**LMX result type:** `const: @struct_curl_easyoption`.

```c
CURL_EXTERN const struct curl_easyoption * curl_easy_option_next ( const struct curl_easyoption * prev )
```

**Native result:** `const struct curl_easyoption *`.

**Call shape [`curl_easy_option_next`](../net.lm2#L3387):**

```lm2
net\curl\curl_easy_option_next(input_prev)
```

**C implementation — source variants:** [easygetopt.c:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-65) · [easygetopt.c:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-91)

Source: [easygetopt.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasygetopt.c&lang=en#line-64) · [options.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Foptions.h&lang=en#line-65) · [LMX adapter: net.lm2:3381](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3381)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_option_next](https://curl.se/libcurl/c/curl_easy_option_next.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_ab559074f9c3151d"></a>
## `curl_easy_pause`

NAME curl_easy_pause()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `action` | `int` | Pause-state mask selecting whether sending and/or receiving are paused or resumed. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_pause ( CURL * curl , int action )
```

**Native result:** `CURLcode`.

**Call shape [`curl_easy_pause`](../net.lm2#L2851):**

```lm2
net\curl\curl_easy_pause(input_curl input_action)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

The curl_easy_pause function pauses or unpauses transfers. Select the new
state by setting the action bitmask, use the convenience defines below.

curl_easy_pause() allows an application to pause or unpause a specific
transfer and direction. This function sets the full new state for the
current connection this easy handle operates on.

NOTE: if you have the receiving paused and you call this function to remove
the pausing, you may get your write callback called at this point.

Action is a bitmask consisting of CURLPAUSE_* bits in curl/curl.h

NOTE: This is one of few API functions that are allowed to be called from
within a callback.

</details>

**C implementation:** [easy.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1194)

Source: [easy.c:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1181) · [curl.h:3273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3273) · [LMX adapter: net.lm2:2843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2843) · [curl.h:3282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3282) · [LMX adapter: net.lm2:2843](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2843)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_pause](https://curl.se/libcurl/c/curl_easy_pause.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_e6f36bbff10761af"></a>
## `curl_easy_perform`

curl_easy_perform() is the external interface that performs a blocking transfer as previously setup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_perform ( CURL * curl )
```

**Native result:** `CURLcode`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**Call shape [`curl_easy_perform`](../net.lm2#L3270):**

```lm2
net\curl\curl_easy_perform(input_curl)
```

**C implementation:** [easy.c:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-849)

Source: [easy.c:845](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-845) · [easy.h:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-43) · [LMX adapter: net.lm2:3264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3264) · [http-post.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-52)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_perform](https://curl.se/libcurl/c/curl_easy_perform.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_92223f22e4fb4985"></a>
## `curl_easy_recv`

NAME curl_easy_recv()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `buffer` | `@` | Destination byte buffer for received connection data. † |
| `buflen` | `size_t` | Capacity of the receive buffer in bytes. † |
| `n` | `@size_t` | Receives the number of bytes actually read into the buffer. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_recv ( CURL * curl , void * buffer , size_t buflen , size_t * n )
```

**Native result:** `CURLcode`.

**Call shape [`curl_easy_recv`](../net.lm2#L2868):**

```lm2
net\curl\curl_easy_recv(input_curl input_buffer input_buflen input_n)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Receives data from the connected socket. Use after successful
curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

</details>

**C implementation:** [easy.c:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1300)

Source: [easy.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-88) · [LMX adapter: net.lm2:2856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2856) · [easy.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-96) · [LMX adapter: net.lm2:2856](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2856)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_recv](https://curl.se/libcurl/c/curl_easy_recv.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_3a658951007c2916"></a>
## `curl_easy_reset`

NAME curl_easy_reset()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

```c
CURL_EXTERN void curl_easy_reset ( CURL * curl )
```

**Native result:** `void`.

**Call shape [`curl_easy_reset`](../net.lm2#L3301):**

```lm2
net\curl\curl_easy_reset(input_curl)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Re-initializes a curl handle to the default values. This puts back the
handle to the same state as it was in when it was created.

It does keep: live connections, the Session ID cache, the DNS cache and the
cookies.

curl_easy_reset() is an external interface that allows an app to re-
initialize a session handle to the default values.

</details>

**C implementation:** [easy.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1142)

Source: [easy.c:1138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1138) · [easy.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-75) · [LMX adapter: net.lm2:3290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3290) · [easy.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-86) · [LMX adapter: net.lm2:3290](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3290)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_reset](https://curl.se/libcurl/c/curl_easy_reset.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b9ff88788ecc8aaf"></a>
## `curl_easy_send`

NAME curl_easy_send()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `buffer` | `const: @` | Source bytes to send over the established connection. † |
| `buflen` | `size_t` | Number of source bytes offered in this send call. † |
| `n` | `@size_t` | Receives the number of source bytes actually accepted for sending. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_send ( CURL * curl , const void * buffer , size_t buflen , size_t * n )
```

**Native result:** `CURLcode`.

**Call shape [`curl_easy_send`](../net.lm2#L2817):**

```lm2
net\curl\curl_easy_send(input_curl input_buffer input_buflen input_n)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Sends data over the connected socket. Use after successful
curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

Sends data over the connected socket. Use after successful
curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

</details>

**C implementation:** [easy.c:1371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1371)

Source: [easy.c:1367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1367) · [easy.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-99) · [LMX adapter: net.lm2:2805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2805) · [easy.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-107) · [LMX adapter: net.lm2:2805](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2805)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_send](https://curl.se/libcurl/c/curl_easy_send.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_0aa67a0801ca23dc"></a>
## `curl_easy_setopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `option` | `CURLoption` | Typed option identifier selecting the handle setting and the required value contract. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_setopt ( CURL * curl , CURLoption option , ... )
```

**Native result:** `CURLcode`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**C implementation:** [setopt.c:2932](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

Source: [easy.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-42) · [LMX description: base_curl.lmx:206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-206) · [http-post.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-47)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_setopt](https://curl.se/libcurl/c/curl_easy_setopt.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2586e6260bf390c4"></a>
## `curl_easy_setopt_chunk_bgn_function`

Installs a callback for the start of each file in a wildcard transfer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `onBegin` | `curl_chunk_bgn_callback` | File transfer start callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CHUNK_BGN_FUNCTION, onBegin);
```

**Call shape [`curl_easy_setopt_chunk_bgn_function`](../typed/curl.lm2#L489):**

```lm2
net\curl\curl_easy_setopt_chunk_bgn_function(input_easy input_onBegin)
```

<a id="worked-capi_2586e6260bf390c4"></a>
**LMX example · `curl_easy_setopt_chunk_bgn_function`**

For a wildcard download, have `onBegin` check the size of each file before reading it.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_chunk_bgn_function(easy onBegin)
int: filterReady := status = 0
```

The callback can return `CURL_CHUNK_BGN_FUNC_SKIP` for an oversized file. The transfer then moves on to the next file.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_62f13ac2eff6708f"></a>
## `curl_easy_setopt_chunk_end_function`

Installs a callback for the end of each file in a wildcard transfer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `onEnd` | `curl_chunk_end_callback` | File transfer end callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CHUNK_END_FUNCTION, onEnd);
```

**Call shape [`curl_easy_setopt_chunk_end_function`](../typed/curl.lm2#L497):**

```lm2
net\curl\curl_easy_setopt_chunk_end_function(input_easy input_onEnd)
```

<a id="worked-capi_62f13ac2eff6708f"></a>
**LMX example · `curl_easy_setopt_chunk_end_function`**

Use `onEnd` to close the current output file during a wildcard download.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_chunk_end_function(easy onEnd)
int: finishReady := status = 0
```

Return `CURL_CHUNK_END_FUNC_OK` after handling the file successfully.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_e42afc6b152f409e"></a>
## `curl_easy_setopt_closesocketfunction`

Asks the application to close sockets that libcurl no longer needs.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `closeSocket` | `curl_closesocket_callback` | Socket close callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CLOSESOCKETFUNCTION, closeSocket);
```

**Call shape [`curl_easy_setopt_closesocketfunction`](../typed/curl.lm2#L505):**

```lm2
net\curl\curl_easy_setopt_closesocketfunction(input_easy input_closeSocket)
```

<a id="worked-capi_e42afc6b152f409e"></a>
**LMX example · `curl_easy_setopt_closesocketfunction`**

The application tracks open sockets. Register `closeSocket` to remove each socket from the list when it closes.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_closesocketfunction(easy closeSocket)
int: closeReady := status = 0
```

The callback closes the socket and removes its entry. It returns 0 on success.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_92b588d04ba30ab4"></a>
## `curl_easy_setopt_conv_from_network_function`

Passes the legacy network character conversion callback. This libcurl version returns CURLE_UNKNOWN_OPTION for this option.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `convert` | `curl_conv_callback` | Encoding conversion callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CONV_FROM_NETWORK_FUNCTION, convert);
```

**Call shape [`curl_easy_setopt_conv_from_network_function`](../typed/curl.lm2#L513):**

```lm2
net\curl\curl_easy_setopt_conv_from_network_function(input_easy input_convert)
```

<a id="worked-capi_92b588d04ba30ab4"></a>
**LMX example · `curl_easy_setopt_conv_from_network_function`**

Check whether the legacy `convert` callback can convert incoming data.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_conv_from_network_function(easy convert)
int: unsupported := status = CurlNative\CURLE_UNKNOWN_OPTION()
```

This library returns `CURLE_UNKNOWN_OPTION`. The application must convert the received bytes itself.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_1faa1ea1b41eda07"></a>
## `curl_easy_setopt_curlu`

Sets the request address from an existing CURLU handle.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `address` | `@CURLU` | Parsed transfer URL. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_CURLU, address);
```

**Call shape [`curl_easy_setopt_curlu`](../typed/curl.lm2#L561):**

```lm2
net\curl\curl_easy_setopt_curlu(input_easy input_address)
```

<a id="worked-capi_1faa1ea1b41eda07"></a>
**LMX example · `curl_easy_setopt_curlu`**

The application has assembled a host and path in the `CURLU` handle `address`. Pass the complete handle.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_curlu(easy address)
int: targetSet := status = 0
```

Libcurl will use that URL for the next request. Keep the handle alive until the transfer finishes.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_dddcfdf81bdd6edd"></a>
## `curl_easy_setopt_debugfunction`

Routes detailed diagnostics to the application callback when CURLOPT_VERBOSE is enabled.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `onDebug` | `curl_debug_callback` | Trace message callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_DEBUGFUNCTION, onDebug);
```

**Call shape [`curl_easy_setopt_debugfunction`](../typed/curl.lm2#L569):**

```lm2
net\curl\curl_easy_setopt_debugfunction(input_easy input_onDebug)
```

<a id="worked-capi_dddcfdf81bdd6edd"></a>
**LMX example · `curl_easy_setopt_debugfunction`**

With `CURLOPT_VERBOSE` enabled, have `onDebug` count incoming response headers.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_debugfunction(easy onDebug)
int: traceReady := status = 0
```

Filter by the `CURLINFO_HEADER_IN` message type. A separate argument supplies the data length.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2c770dc064774799"></a>
## `curl_easy_setopt_errorbuffer`

Supplies a writable error buffer of at least CURL_ERROR_SIZE bytes. Keep it valid until detached or until the handle is cleaned up.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `buffer` | `@char` | Error message buffer of at least CURL_ERROR_SIZE bytes. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_ERRORBUFFER, buffer);
```

**Call shape [`curl_easy_setopt_errorbuffer`](../typed/curl.lm2#L577):**

```lm2
net\curl\curl_easy_setopt_errorbuffer(input_easy input_buffer)
```

<a id="worked-capi_2c770dc064774799"></a>
**LMX example · `curl_easy_setopt_errorbuffer`**

Reserve 256 bytes for diagnostic text, matching `CURL_ERROR_SIZE` in the library header.

```lm2
[256]char: message
net\curl\CURLcode: status := net\curl\curl_easy_setopt_errorbuffer(easy, @message[0])
int: attached := status = 0
```

When `attached = 1`, keep the buffer alive until detached or until the handle is released. On failure, read the message if present.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d1a8d3c433beab28"></a>
## `curl_easy_setopt_fnmatch_function`

Supplies the filename matcher for wildcard transfers.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `match` | `curl_fnmatch_callback` | File name pattern matcher. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_FNMATCH_FUNCTION, match);
```

**Call shape [`curl_easy_setopt_fnmatch_function`](../typed/curl.lm2#L585):**

```lm2
net\curl\curl_easy_setopt_fnmatch_function(input_easy input_match)
```

<a id="worked-capi_d1a8d3c433beab28"></a>
**LMX example · `curl_easy_setopt_fnmatch_function`**

For a wildcard transfer using `*.csv`, have `match` treat `csv` and `CSV` as equivalent.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_fnmatch_function(easy match)
int: matcherReady := status = 0
```

For `table.CSV` this callback returns `CURL_FNMATCHFUNC_MATCH`.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_e183e38a563c16a1"></a>
## `curl_easy_setopt_hstsreadfunction`

Tells libcurl how to read stored HTTP Strict Transport Security rules one entry at a time.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `readEntry` | `curl_hstsread_callback` | Callback to load an HSTS entry. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HSTSREADFUNCTION, readEntry);
```

**Call shape [`curl_easy_setopt_hstsreadfunction`](../typed/curl.lm2#L593):**

```lm2
net\curl\curl_easy_setopt_hstsreadfunction(input_easy input_readEntry)
```

<a id="worked-capi_e183e38a563c16a1"></a>
**LMX example · `curl_easy_setopt_hstsreadfunction`**

Enable HSTS to require HTTPS for known hosts. Use `readEntry` to restore saved rules.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_hstsreadfunction(easy readEntry)
int: readerReady := status = 0
```

The callback supplies one entry per call and returns `CURLSTS_DONE` when it reaches the end.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_42f6fb76f9a66ed1"></a>
## `curl_easy_setopt_hstswritefunction`

Installs a callback to save HTTP Strict Transport Security rules from the libcurl cache.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `writeEntry` | `curl_hstswrite_callback` | Callback to save an HSTS entry. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HSTSWRITEFUNCTION, writeEntry);
```

**Call shape [`curl_easy_setopt_hstswritefunction`](../typed/curl.lm2#L601):**

```lm2
net\curl\curl_easy_setopt_hstswritefunction(input_easy input_writeEntry)
```

<a id="worked-capi_42f6fb76f9a66ed1"></a>
**LMX example · `curl_easy_setopt_hstswritefunction`**

Use `writeEntry` to save each host name and the expiry time of its HTTPS requirement in the HSTS cache.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_hstswritefunction(easy writeEntry)
int: writerReady := status = 0
```

The library supplies one entry at a time. Copy the fields that must survive the callback.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_cd8c5be376c57fe5"></a>
## `curl_easy_setopt_httpheader`

Supplies HTTP request headers. Keep the list alive while a transfer uses it.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `headers` | `@struct_curl_slist` | HTTP header list. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HTTPHEADER, headers);
```

**Call shape [`curl_easy_setopt_httpheader`](../typed/curl.lm2#L553):**

```lm2
net\curl\curl_easy_setopt_httpheader(input_easy input_headers)
```

<a id="worked-capi_cd8c5be376c57fe5"></a>
**LMX example · `curl_easy_setopt_httpheader`**

The headers list contains an Accept header requesting JSON. Attach the list to the easy handle.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_httpheader(easy headers)
int: attached := status = 0
```

A zero status means the list was attached. Keep it alive while libcurl uses these headers.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_ad73eb4bd142e7b3"></a>
## `curl_easy_setopt_httppost`

Sets a multipart HTTP form in the legacy format. Use CURLOPT_MIMEPOST for a curl_mime form.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `form` | `@struct_curl_httppost` | Form fields to send. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_HTTPPOST, form);
```

**Call shape [`curl_easy_setopt_httppost`](../typed/curl.lm2#L529):**

```lm2
net\curl\curl_easy_setopt_httppost(input_easy input_form)
```

<a id="worked-capi_ad73eb4bd142e7b3"></a>
**LMX example · `curl_easy_setopt_httppost`**

In an older client, `form` points to an existing `curl_httppost` field list. Attach it to the request.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_httppost(easy form)
int: attached := status = 0
```

Keep the list alive through the transfer. New forms can use `curl_easy_setopt_mimepost` with a `curl_mime` object.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_cb22c5eb1211a1a3"></a>
## `curl_easy_setopt_infilesize_large`

Specifies the upload file size in bytes. The curl_off_t type accommodates large files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `bytes` | `curl_off_t` | Size in bytes. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_INFILESIZE_LARGE, bytes);
```

**Call shape [`curl_easy_setopt_infilesize_large`](../typed/curl.lm2#L545):**

```lm2
net\curl\curl_easy_setopt_infilesize_large(input_easy input_bytes)
```

<a id="worked-capi_cb22c5eb1211a1a3"></a>
**LMX example · `curl_easy_setopt_infilesize_large`**

Set the upload size on easy before sending an 8 MiB file.

```lm2
net\curl\curl_off_t: bytes := 8388608
net\curl\CURLcode: status := net\curl\curl_easy_setopt_infilesize_large(easy bytes)
int: sizeSet := status = 0
```

One mebibyte is 1,048,576 bytes. The option supplies the length of 8,388,608 bytes. A callback reads the data later.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b62388d25c4691ec"></a>
## `curl_easy_setopt_interleavefunction`

Delivers RTP data interleaved with RTSP commands on the same connection.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `receiveFrame` | `curl_write_callback` | Interleaved RTSP frame callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_INTERLEAVEFUNCTION, receiveFrame);
```

**Call shape [`curl_easy_setopt_interleavefunction`](../typed/curl.lm2#L609):**

```lm2
net\curl\curl_easy_setopt_interleavefunction(input_easy input_receiveFrame)
```

<a id="worked-capi_b62388d25c4691ec"></a>
**LMX example · `curl_easy_setopt_interleavefunction`**

A camera sends RTP media over its RTSP control connection. Route these data blocks to `receiveFrame`.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_interleavefunction(easy receiveFrame)
int: receiverReady := status = 0
```

The callback receives the block with its channel header and returns the number of bytes consumed.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_eb3aaa15c7b77d2b"></a>
## `curl_easy_setopt_ioctlfunction`

Sets the legacy I/O control callback. To rewind a source, use CURLOPT_SEEKFUNCTION.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `onControl` | `curl_ioctl_callback` | I/O control callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_IOCTLFUNCTION, onControl);
```

**Call shape [`curl_easy_setopt_ioctlfunction`](../typed/curl.lm2#L617):**

```lm2
net\curl\curl_easy_setopt_ioctlfunction(input_easy input_onControl)
```

<a id="worked-capi_eb3aaa15c7b77d2b"></a>
**LMX example · `curl_easy_setopt_ioctlfunction`**

An older client may resend a file after a redirect. Register `onControl` to restart reading from the beginning.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_ioctlfunction(easy onControl)
int: controlReady := status = 0
```

The `CURLIOCMD_RESTARTREAD` command requests a restart. A new client can use `curl_easy_setopt_seekfunction` to reposition the file.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_7c8e58db67765ab8"></a>
## `curl_easy_setopt_mimepost`

Sets the MIME parts to send. Keep the form alive until the transfer ends.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `form` | `@curl_mime` | Form fields to send. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_MIMEPOST, form);
```

**Call shape [`curl_easy_setopt_mimepost`](../typed/curl.lm2#L537):**

```lm2
net\curl\curl_easy_setopt_mimepost(input_easy input_form)
```

<a id="worked-capi_7c8e58db67765ab8"></a>
**LMX example · `curl_easy_setopt_mimepost`**

Attach a photo to a report. Assume `form` contains two MIME parts, the text and the image file.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_mimepost(easy form)
int: attached := status = 0
```

Status 0 confirms that the form is attached. Starting the transfer sends both parts. Keep the form alive until it finishes.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b9f3ab5aa48bb728"></a>
## `curl_easy_setopt_opensocketfunction`

Asks the application to create a socket for a connection to the given address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `openSocket` | `curl_opensocket_callback` | Socket creation callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_OPENSOCKETFUNCTION, openSocket);
```

**Call shape [`curl_easy_setopt_opensocketfunction`](../typed/curl.lm2#L633):**

```lm2
net\curl\curl_easy_setopt_opensocketfunction(input_easy input_openSocket)
```

<a id="worked-capi_b9f3ab5aa48bb728"></a>
**LMX example · `curl_easy_setopt_opensocketfunction`**

Use `openSocket` to create sockets and log the descriptors in the application.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_opensocketfunction(easy openSocket)
int: openerReady := status = 0
```

Return the new socket descriptor, or `CURL_SOCKET_BAD` if socket creation failed.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_df65aac35b6dd71d"></a>
## `curl_easy_setopt_postfields`

Supplies a POST body without copying it. Keep the buffer alive through the transfer and specify a length separately for binary data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `body` | `@char` | Pointer to the request body. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_POSTFIELDS, body);
```

**Call shape [`curl_easy_setopt_postfields`](../typed/curl.lm2#L641):**

```lm2
net\curl\curl_easy_setopt_postfields(input_easy input_body)
```

<a id="worked-capi_df65aac35b6dd71d"></a>
**LMX example · `curl_easy_setopt_postfields`**

Let `body` point to the null-terminated C string `page=2&limit=10`. Use it as the POST request body.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_postfields(easy body)
int: bodySet := status = 0
```

The library retains the pointer. Keep these bytes unchanged until the transfer ends.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_851ec29a8dbf6da2"></a>
## `curl_easy_setopt_prereqfunction`

Installs a callback that runs after connection setup and before the request is sent.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `beforeRequest` | `curl_prereq_callback` | Pre-request callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_PREREQFUNCTION, beforeRequest);
```

**Call shape [`curl_easy_setopt_prereqfunction`](../typed/curl.lm2#L649):**

```lm2
net\curl\curl_easy_setopt_prereqfunction(input_easy input_beforeRequest)
```

<a id="worked-capi_851ec29a8dbf6da2"></a>
**LMX example · `curl_easy_setopt_prereqfunction`**

The client logs the peer address after connecting. Register `beforeRequest` for this step.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_prereqfunction(easy beforeRequest)
int: checkReady := status = 0
```

The address is available when the callback runs. Returning `CURL_PREREQFUNC_OK` allows the request to proceed.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_f8c099c40fe319ba"></a>
## `curl_easy_setopt_progressfunction`

Installs the legacy progress callback with double counters. Use CURLOPT_XFERINFOFUNCTION for integer counters.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `onProgress` | `curl_progress_callback` | Transfer progress callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_PROGRESSFUNCTION, onProgress);
```

**Call shape [`curl_easy_setopt_progressfunction`](../typed/curl.lm2#L657):**

```lm2
net\curl\curl_easy_setopt_progressfunction(input_easy input_onProgress)
```

<a id="worked-capi_f8c099c40fe319ba"></a>
**LMX example · `curl_easy_setopt_progressfunction`**

A legacy progress display `onProgress` takes `double` counters. Register it with `CURLOPT_NOPROGRESS` disabled.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_progressfunction(easy onProgress)
int: progressReady := status = 0
```

When the total size is unknown, display only the bytes received. For integer counters use `curl_easy_setopt_xferinfofunction`.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_a84a3d416eff9faa"></a>
## `curl_easy_setopt_readfunction`

Installs a callback to fill the upload buffer with data to send.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `readBody` | `curl_read_callback` | Upload data reader. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_READFUNCTION, readBody);
```

**Call shape [`curl_easy_setopt_readfunction`](../typed/curl.lm2#L665):**

```lm2
net\curl\curl_easy_setopt_readfunction(input_easy input_readBody)
```

<a id="worked-capi_a84a3d416eff9faa"></a>
**LMX example · `curl_easy_setopt_readfunction`**

Send a file in chunks. Use `readBody` to fill the next buffer supplied by libcurl.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_readfunction(easy readBody)
int: readerReady := status = 0
```

The callback returns the number of bytes placed in the buffer. Zero signals the end of the input.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_bb21757badaa54e4"></a>
## `curl_easy_setopt_resolver_start_function`

Sets the callback that runs before a host name is resolved to a network address.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `beforeResolve` | `curl_resolver_start_callback` | Callback before name resolution. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_RESOLVER_START_FUNCTION, beforeResolve);
```

**Call shape [`curl_easy_setopt_resolver_start_function`](../typed/curl.lm2#L673):**

```lm2
net\curl\curl_easy_setopt_resolver_start_function(input_easy input_beforeResolve)
```

<a id="worked-capi_bb21757badaa54e4"></a>
**LMX example · `curl_easy_setopt_resolver_start_function`**

Use `beforeResolve` to record when the lookup of a host address starts.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_resolver_start_function(easy beforeResolve)
int: clockReady := status = 0
```

The timestamp is taken when libcurl starts name resolution. A cache hit may avoid a new lookup.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_f66d72a3126c2e4c"></a>
## `curl_easy_setopt_seekfunction`

Allows libcurl to reposition the upload source when it needs to resend data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `seek` | `curl_seek_callback` | Input seek callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SEEKFUNCTION, seek);
```

**Call shape [`curl_easy_setopt_seekfunction`](../typed/curl.lm2#L681):**

```lm2
net\curl\curl_easy_setopt_seekfunction(input_easy input_seek)
```

<a id="worked-capi_f66d72a3126c2e4c"></a>
**LMX example · `curl_easy_setopt_seekfunction`**

Resending a file may require reading earlier data again. Register `seek` to reposition the file.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_seekfunction(easy seek)
int: seekReady := status = 0
```

Return `CURL_SEEKFUNC_OK` after reaching the requested position.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_02e8c04c6270368e"></a>
## `curl_easy_setopt_share`

Attaches a shared data handle to a transfer. Several transfers can use the same CURLSH.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `share` | `@CURLSH` | Data shared across transfers. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SHARE, share);
```

**Call shape [`curl_easy_setopt_share`](../typed/curl.lm2#L465):**

```lm2
net\curl\curl_easy_setopt_share(input_easy input_share)
```

<a id="worked-capi_02e8c04c6270368e"></a>
**LMX example · `curl_easy_setopt_share`**

Attach a `share` handle configured for a shared DNS cache.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_share(easy share)
int: sharedDns := status = 0
```

Other transfers using that handle can reuse the cached records. Detach every transfer before releasing the shared handle.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_fff172a9e68896d7"></a>
## `curl_easy_setopt_sockoptfunction`

Installs a socket setup callback that runs after socket creation and before connection.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `configureSocket` | `curl_sockopt_callback` | Socket configuration callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SOCKOPTFUNCTION, configureSocket);
```

**Call shape [`curl_easy_setopt_sockoptfunction`](../typed/curl.lm2#L689):**

```lm2
net\curl\curl_easy_setopt_sockoptfunction(input_easy input_configureSocket)
```

<a id="worked-capi_fff172a9e68896d7"></a>
**LMX example · `curl_easy_setopt_sockoptfunction`**

Let `configureSocket` choose the socket buffer size before connecting.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_sockoptfunction(easy configureSocket)
int: setupReady := status = 0
```

Libcurl supplies the socket descriptor. Return `CURL_SOCKOPT_OK` once setup is complete.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_1655242d77493420"></a>
## `curl_easy_setopt_ssh_hostkeyfunction`

Asks the application to check an SSH server key before the connection proceeds.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `checkHostKey` | `curl_sshhostkeycallback` | SSH host key checker. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SSH_HOSTKEYFUNCTION, checkHostKey);
```

**Call shape [`curl_easy_setopt_ssh_hostkeyfunction`](../typed/curl.lm2#L697):**

```lm2
net\curl\curl_easy_setopt_ssh_hostkeyfunction(input_easy input_checkHostKey)
```

<a id="worked-capi_1655242d77493420"></a>
**LMX example · `curl_easy_setopt_ssh_hostkeyfunction`**

For an SFTP connection, delegate host key verification to `checkHostKey` with a known expected key.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssh_hostkeyfunction(easy checkHostKey)
int: checkReady := status = 0
```

The callback compares the key type, length and bytes. It returns `CURLE_OK` to accept a match.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_cba389d5d1d9133d"></a>
## `curl_easy_setopt_ssh_keyfunction`

Installs a callback to compare an SSH server key against the known-host record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `compareKeys` | `curl_sshkeycallback` | SSH key comparison callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SSH_KEYFUNCTION, compareKeys);
```

**Call shape [`curl_easy_setopt_ssh_keyfunction`](../typed/curl.lm2#L705):**

```lm2
net\curl\curl_easy_setopt_ssh_keyfunction(input_easy input_compareKeys)
```

<a id="worked-capi_cba389d5d1d9133d"></a>
**LMX example · `curl_easy_setopt_ssh_keyfunction`**

With a `known_hosts` file configured, have `compareKeys` check the server key against the stored key.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssh_keyfunction(easy compareKeys)
int: comparisonReady := status = 0
```

If the key differs, the callback can reject the connection with `CURLKHSTAT_REJECT`.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_20bddeea57719574"></a>
## `curl_easy_setopt_ssl_ctx_function`

Allows the application to configure the TLS context before the handshake.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `configureTls` | `curl_ssl_ctx_callback` | TLS context callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_SSL_CTX_FUNCTION, configureTls);
```

**Call shape [`curl_easy_setopt_ssl_ctx_function`](../typed/curl.lm2#L713):**

```lm2
net\curl\curl_easy_setopt_ssl_ctx_function(input_easy input_configureTls)
```

<a id="worked-capi_20bddeea57719574"></a>
**LMX example · `curl_easy_setopt_ssl_ctx_function`**

The application supplies a set of trusted certificates. Use `configureTls` to add them to the TLS context.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_ssl_ctx_function(easy configureTls)
int: setupReady := status = 0
```

The callback receives the context before the TLS handshake. The TLS backend determines how to add certificates.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_a73dcead24380559"></a>
## `curl_easy_setopt_stderr`

Directs libcurl diagnostics to an open stream.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `stream` | `@FILE` | Diagnostic output stream. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_STDERR, stream);
```

**Call shape [`curl_easy_setopt_stderr`](../typed/curl.lm2#L473):**

```lm2
net\curl\curl_easy_setopt_stderr(input_easy input_stream)
```

<a id="worked-capi_a73dcead24380559"></a>
**LMX example · `curl_easy_setopt_stderr`**

Choose an open file stream `stream` for diagnostic output.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_stderr(easy stream)
int: logSelected := status = 0
```

With verbose output enabled, the stream receives the messages. Keep it open until logging finishes.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_4abbf7a853f41760"></a>
## `curl_easy_setopt_stream_depends`

Passes the former dependency on another transfer. This version accepts the option without changing priorities.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `parentTransfer` | `@CURL` | Parent transfer handle. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_STREAM_DEPENDS, parentTransfer);
```

**Call shape [`curl_easy_setopt_stream_depends`](../typed/curl.lm2#L521):**

```lm2
net\curl\curl_easy_setopt_stream_depends(input_easy input_parentTransfer)
```

<a id="worked-capi_4abbf7a853f41760"></a>
**LMX example · `curl_easy_setopt_stream_depends`**

A legacy client marks an image transfer as dependent on the page transfer `parentTransfer`.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_stream_depends(easy parentTransfer)
int: accepted := status = 0
```

The library accepts this option for compatibility. Even with `accepted = 1` either request can finish first.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_4917216838ac4ff3"></a>
## `curl_easy_setopt_timeout_ms`

Sets the time limit for the entire transfer in milliseconds. Zero removes this limit.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `milliseconds` | `long` | Transfer timeout in milliseconds. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_TIMEOUT_MS, milliseconds);
```

**Call shape [`curl_easy_setopt_timeout_ms`](../typed/curl.lm2#L625):**

```lm2
net\curl\curl_easy_setopt_timeout_ms(input_easy input_milliseconds)
```

<a id="worked-capi_4917216838ac4ff3"></a>
**LMX example · `curl_easy_setopt_timeout_ms`**

Allow one and a half seconds for the next request on easy, including connection setup.

```lm2
long: milliseconds := 1500
net\curl\CURLcode: status := net\curl\curl_easy_setopt_timeout_ms(easy milliseconds)
int: configured := status = 0
```

The limit is expressed in milliseconds. A zero status means libcurl accepted the setting.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_fc270ae18b6eaf82"></a>
## `curl_easy_setopt_trailerfunction`

Supplies a callback to build trailing headers sent after the request body.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `appendHeaders` | `curl_trailer_callback` | HTTP trailer producer. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_TRAILERFUNCTION, appendHeaders);
```

**Call shape [`curl_easy_setopt_trailerfunction`](../typed/curl.lm2#L729):**

```lm2
net\curl\curl_easy_setopt_trailerfunction(input_easy input_appendHeaders)
```

<a id="worked-capi_fc270ae18b6eaf82"></a>
**LMX example · `curl_easy_setopt_trailerfunction`**

The checksum becomes known only after reading the entire file. Use `appendHeaders` to add it to the trailing headers.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_trailerfunction(easy appendHeaders)
int: trailerReady := status = 0
```

For a chunked HTTP upload, the callback builds the list of headers following the body and returns `CURL_TRAILERFUNC_OK` on success.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_979a7bf098201461"></a>
## `curl_easy_setopt_url`

Sets the URL for the next transfer. Libcurl copies the null-terminated string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `url` | `@char` | Request URL as a null-terminated string. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_URL, url);
```

**Call shape [`curl_easy_setopt_url`](../typed/curl.lm2#L721):**

```lm2
net\curl\curl_easy_setopt_url(input_easy input_url)
```

<a id="worked-capi_979a7bf098201461"></a>
**LMX example · `curl_easy_setopt_url`**

Let `url` point to the null-terminated C string `https://example.org/`. Start the request once libcurl accepts the address.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_url(easy url)
if: status = 0
    status := net\curl\curl_easy_perform(easy)
```

A setup failure skips the request. Otherwise `status` holds the transfer result. Query the HTTP response code separately.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_39d6a2a49c67622e"></a>
## `curl_easy_setopt_writedata`

Supplies application data to the write callback. Keep the context alive while the callback can run.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `context` | `@` | Application data passed to the callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_WRITEDATA, context);
```

**Call shape [`curl_easy_setopt_writedata`](../typed/curl.lm2#L481):**

```lm2
net\curl\curl_easy_setopt_writedata(input_easy input_context)
```

<a id="worked-capi_39d6a2a49c67622e"></a>
**LMX example · `curl_easy_setopt_writedata`**

The installed write callback adds each block size to a counter. Supply the address of `received` through the transfer handle.

```lm2
size_t: received := 0
net\curl\CURLcode: status := net\curl\curl_easy_setopt_writedata(easy, @received)
```

Two 512-byte blocks bring the count to 1024. Keep the counter alive throughout the callbacks.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_f3bffa7b9a42dd97"></a>
## `curl_easy_setopt_writefunction`

Installs the callback that receives each block of downloaded data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `receiveBody` | `curl_write_callback` | Response data receiver. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_WRITEFUNCTION, receiveBody);
```

**Call shape [`curl_easy_setopt_writefunction`](../typed/curl.lm2#L737):**

```lm2
net\curl\curl_easy_setopt_writefunction(input_easy input_receiveBody)
```

<a id="worked-capi_f3bffa7b9a42dd97"></a>
**LMX example · `curl_easy_setopt_writefunction`**

Collect the response in memory. Register `receiveBody` to append each block to the bytes already stored.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_writefunction(easy receiveBody)
int: receiverReady := status = 0
```

Block sizes vary. After storing a 512-byte block successfully, the callback returns 512.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_7dc95a54224e822a"></a>
## `curl_easy_setopt_xferinfofunction`

Sets a progress callback with integer byte counts. Disable CURLOPT_NOPROGRESS to receive notifications.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | Handle for one transfer. |
| `onProgress` | `curl_xferinfo_callback` | Transfer progress callback. |

**LMX result type:** `CURLcode`.

```c
curl_easy_setopt(easy, CURLOPT_XFERINFOFUNCTION, onProgress);
```

**Call shape [`curl_easy_setopt_xferinfofunction`](../typed/curl.lm2#L745):**

```lm2
net\curl\curl_easy_setopt_xferinfofunction(input_easy input_onProgress)
```

<a id="worked-capi_7dc95a54224e822a"></a>
**LMX example · `curl_easy_setopt_xferinfofunction`**

Report download progress in bytes using `onProgress`. Disable `CURLOPT_NOPROGRESS` first.

```lm2
net\curl\CURLcode: status := net\curl\curl_easy_setopt_xferinfofunction(easy onProgress)
int: progressReady := status = 0
```

Receiving 512 of 2048 bytes gives 25% progress. Skip the division when the total is unknown.

**C implementation** [setopt.c:2932 (curl_easy_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fsetopt.c&lang=en#line-2932)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_fbe67489847645ac"></a>
## `curl_easy_ssls_export`

NAME curl_easy_ssls_export()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `export_fn` | `@curl_ssls_export_cb` | Callback receiving each cached TLS session/ticket and its associated metadata for export. † |
| `userptr` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_ssls_export ( CURL * curl , curl_ssls_export_cb * export_fn , void * userptr )
```

**Native result:** `CURLcode`.

**Call shape [`curl_easy_ssls_export`](../net.lm2#L2904):**

```lm2
net\curl\curl_easy_ssls_export(input_curl input_export_fn input_userptr)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

The curl_easy_ssls_export function iterates over all SSL sessions stored
in the easy handle (or underlying share) and invokes the passed
callback.

</details>

**C implementation:** [easy.c:1437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1437)

Source: [curl.h:3322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3322) · [LMX adapter: net.lm2:2893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2893) · [curl.h:3332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3332) · [LMX adapter: net.lm2:2893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2893)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_ssls_export](https://curl.se/libcurl/c/curl_easy_ssls_export.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b214fdcd95bfb5d9"></a>
## `curl_easy_ssls_import`

NAME curl_easy_ssls_import()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `session_key` | `const: @char` | Cache key identifying the connection context of the exported TLS session. † |
| `shmac` | `const: @uchar` | Authentication/HMAC data accompanying the exported TLS session. † |
| `shmac_len` | `size_t` | Length or extent of the data referenced by `shmac`. † |
| `sdata` | `const: @uchar` | Serialized TLS session/ticket bytes to import into the session cache. † |
| `sdata_len` | `size_t` | Length or extent of the data referenced by `sdata`. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_ssls_import ( CURL * curl , const char * session_key , const unsigned char * shmac , size_t shmac_len , const unsigned char * sdata , size_t sdata_len )
```

**Native result:** `CURLcode`.

**Call shape [`curl_easy_ssls_import`](../net.lm2#L2745):**

```lm2
net\curl\curl_easy_ssls_import(input_curl input_session_key input_shmac input_shmac_len input_sdata input_sdata_len)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

The curl_easy_ssls_import function adds a previously exported SSL session
to the SSL session cache of the easy handle (or the underlying share).

</details>

**C implementation:** [easy.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1409)

Source: [curl.h:3293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3293) · [LMX adapter: net.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2729) · [curl.h:3301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3301) · [LMX adapter: net.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2729)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_ssls_import](https://curl.se/libcurl/c/curl_easy_ssls_import.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2f7fae68b63fb233"></a>
## `curl_easy_strerror`

NAME curl_easy_strerror()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `CURLcode` | Error/status code in this curl API family whose human-readable explanation is requested. † |

**LMX result type:** `const: @char`.

```c
CURL_EXTERN const char * curl_easy_strerror ( CURLcode error )
```

**Native result:** `const char *`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**Call shape [`curl_easy_strerror`](../net.lm2#L2077):**

```lm2
net\curl\curl_easy_strerror(input_error)
```

<a id="worked-capi_2f7fae68b63fb233"></a>
**LMX example · `curl_easy_strerror`**

Save the address returned by `curl_easy_strerror` and check it before accessing the data.

```lm2
const: @char: address := net\curl\curl_easy_strerror(givenError)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

The curl_easy_strerror function may be used to turn a CURLcode value
into the equivalent human readable error string. This is useful
for printing meaningful error messages.

</details>

**C implementation:** [strerror.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-34)

Source: [curl.h:3251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3251) · [LMX adapter: net.lm2:2071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2071) · [curl.h:3260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3260) · [LMX adapter: net.lm2:2071](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2071) · [http-post.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_strerror](https://curl.se/libcurl/c/curl_easy_strerror.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_31b6df92ceabde26"></a>
## `curl_easy_unescape`

NAME curl_easy_unescape()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `string` | `const: @char` | Character data processed by this text operation. † |
| `inlength` | `int` | Number of input bytes to percent-encode/decode; zero requests a NUL-terminated input string. † |
| `outlength` | `@int` | Receives the decoded byte length, which can include embedded NUL bytes. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_easy_unescape ( CURL * curl , const char * string , int inlength , int * outlength )
```

**Native result:** `char *`.

**Call shape [`curl_easy_unescape`](../net.lm2#L2777):**

```lm2
net\curl\curl_easy_unescape(input_curl input_string input_inlength input_outlength)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Unescapes URL encoding in strings (converts all %XX codes to their 8-bit
versions). This function returns a new allocated string or NULL if an error
occurred.
Conversion

Note: On non-ASCII platforms the ASCII %XX codes are
converted into the host encoding.

Unescapes the given URL escaped string of given length. Returns a
pointer to a malloced string with length given in *olen.
If length == 0, the length is assumed to be strlen(string).
If olen == NULL, no output length is stored.
'data' is ignored since 7.82.0.

</details>

**C implementation:** [escape.c:312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-312)

Source: [escape.c:305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-305) · [curl.h:2736](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2736) · [LMX adapter: net.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2765) · [curl.h:2747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2747) · [LMX adapter: net.lm2:2765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2765)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_unescape](https://curl.se/libcurl/c/curl_easy_unescape.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_e4c4e2223f807aab"></a>
## `curl_easy_upkeep`

NAME curl_easy_upkeep()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_easy_upkeep ( CURL * curl )
```

**Native result:** `CURLcode`.

**Call shape [`curl_easy_upkeep`](../net.lm2#L3276):**

```lm2
net\curl\curl_easy_upkeep(input_curl)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Performs connection upkeep for the given session handle.

Performs connection upkeep for the given session handle.

</details>

**C implementation:** [easy.c:1396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1396)

Source: [easy.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-1393) · [easy.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-110) · [LMX adapter: net.lm2:3264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3264) · [easy.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Feasy.h&lang=en#line-117) · [LMX adapter: net.lm2:3264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_easy_upkeep](https://curl.se/libcurl/c/curl_easy_upkeep.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_da64c0f3926c796e"></a>
## `curl_escape`

the previous version:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @char` | Character data processed by this text operation. † |
| `length` | `int` | Number of input bytes to percent-encode/decode; zero requests a NUL-terminated input string. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_escape ( const char * string , int length )
```

**Native result:** `char *`.

**Call shape [`curl_escape`](../net.lm2#L2403):**

```lm2
net\curl\curl_escape(input_string input_length)
```

<details>
<summary>Details from the library documentation</summary>

for ABI-compatibility with previous versions

</details>

**C implementation:** [escape.c:36](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-36)

Source: [escape.c:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-35) · [curl.h:2732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2732) · [LMX adapter: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2395) · [curl.h:2733](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2733) · [LMX adapter: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_escape](https://curl.se/libcurl/c/curl_escape.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d7429ac70a754f82"></a>
## `curl_formadd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `httppost` | `@@struct_curl_httppost` | Address of the first record in the legacy multipart form list, updated while adding a part. † |
| `last_post` | `@@struct_curl_httppost` | Address of the last multipart-form record, maintained while appending parts. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
CURL_EXTERN CURLFORMcode CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_init()" ) curl_formadd ( struct curl_httppost * * httppost , struct curl_httppost * * last_post , ... )
```

**Native result:** `CURLFORMcode CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_init()" )`.

**Call form `curl_formadd`:** variadic arguments require a finite typed specialization; the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation — source variants:** [formdata.c:615](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-615) · [formdata.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-850)

Source: [curl.h:2662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2662) · [LMX description: base_curl.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-216)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formadd](https://curl.se/libcurl/c/curl_formadd.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_ca5c02049f0b8508"></a>
## `curl_formfree`

curl_formfree() is an external function to free up a whole form post chain

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `form` | `@struct_curl_httppost` | Legacy multipart form list with field descriptions and body sources. † |

```c
CURL_EXTERN void CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_free()" ) curl_formfree ( struct curl_httppost * form )
```

**Native result:** `void CURL_DEPRECATED ( 7.56 . 0 , "Use curl_mime_free()" )`.

**Call form `curl_formfree`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation — source variants:** [formdata.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-671) · [formdata.c:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-867)

Source: [formdata.c:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-667) · [curl.h:2698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2698) · [LMX description: base_curl.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formfree](https://curl.se/libcurl/c/curl_formfree.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_5d96da4dee86cf7b"></a>
## `curl_formget`

curl_formget() Serialize a curl_httppost struct. Returns 0 on success.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `form` | `@struct_curl_httppost` | Legacy multipart form list with field descriptions and body sources. † |
| `arg` | `@` | Application context passed to the callback consuming serialized form bytes. † |
| `append` | `curl_formget_callback` | Callback consuming chunks of the serialized multipart form. † |

```c
CURL_EXTERN int CURL_DEPRECATED ( 7.56 . 0 , "" ) curl_formget ( struct curl_httppost * form , void * arg , curl_formget_callback append )
```

**Native result:** `int CURL_DEPRECATED ( 7.56 . 0 , "" )`.

**Call form `curl_formget`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation — source variants:** [formdata.c:633](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-633) · [formdata.c:858](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-858)

Source: [formdata.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fformdata.c&lang=en#line-626) · [curl.h:2688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2688) · [LMX description: base_curl.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-218)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_formget](https://curl.se/libcurl/c/curl_formget.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_570104005b07b024"></a>
## `curl_free`

NAME curl_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@` | Memory allocated by a curl API and returned to the caller for eventual release. † |

```c
CURL_EXTERN void curl_free ( void * p )
```

**Native result:** `void`.

**Call shape [`curl_free`](../net.lm2#L3249):**

```lm2
net\curl\curl_free(input_p)
```

<a id="worked-capi_570104005b07b024"></a>
**LMX example · `curl_free`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    net\curl\curl_free(p)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `curl_free`.

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Provided for de-allocation in the same translation unit that did the
allocation. Added in libcurl 7.10

For operating systems/environments that use different malloc/free
systems for the app and for this library, we provide a free that uses
the library's memory system

</details>

**C implementation:** [escape.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-339)

Source: [escape.c:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-336) · [curl.h:2756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2756) · [LMX adapter: net.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3244) · [curl.h:2764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2764) · [LMX adapter: net.lm2:3244](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3244)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_free](https://curl.se/libcurl/c/curl_free.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_025e62202beef778"></a>
## `curl_getdate`

NAME curl_getdate()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `const: @char` | Textual date/time to parse into a Unix timestamp. † |
| `unused` | `const: @time_t` | Unused compatibility parameter; it does not supply the current time to this implementation. † |

**LMX result type:** `time_t`.

```c
CURL_EXTERN time_t curl_getdate ( const char * p , const time_t * unused )
```

**Native result:** `time_t`.

**Call shape [`curl_getdate`](../net.lm2#L2424):**

```lm2
net\curl\curl_getdate(input_p input_unused)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Returns the time, in seconds since 1 Jan 1970 of the time string given in
the first argument. The time argument in the second parameter is unused
and should be set to NULL.

</details>

**C implementation:** [parsedate.c:718](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fparsedate.c&lang=en#line-718)

Source: [curl.h:2890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2890) · [LMX adapter: net.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2415) · [curl.h:2899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2899) · [LMX adapter: net.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2415)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_getdate](https://curl.se/libcurl/c/curl_getdate.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_c02ce1a818ab347d"></a>
## `curl_getenv`

NAME curl_getenv()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `variable` | `const: @char` | Environment-variable name whose value is requested. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_getenv ( const char * variable )
```

**Native result:** `char *`.

**Call shape [`curl_getenv`](../net.lm2#L2181):**

```lm2
net\curl\curl_getenv(input_variable)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Returns a malloc()'ed string that MUST be curl_free()ed after usage is
complete. DEPRECATED - see lib/README.curlx

</details>

**C implementation:** [getenv.c:26](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fgetenv.c&lang=en#line-26)

Source: [curl.h:2700](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2700) · [LMX adapter: net.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2175) · [curl.h:2708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2708) · [LMX adapter: net.lm2:2175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_getenv](https://curl.se/libcurl/c/curl_getenv.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_393d7668044fb391"></a>
## `curl_global_cleanup`

NAME curl_global_cleanup()

### Arguments

No arguments.

```c
CURL_EXTERN void curl_global_cleanup ( void )
```

**Native result:** `void`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**Call shape [`curl_global_cleanup`](../net.lm2#L3239):**

```lm2
net\curl\curl_global_cleanup()
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

curl_global_cleanup() should be invoked exactly once for each application
that uses libcurl

curl_global_cleanup() globally cleanups curl.

</details>

**C implementation:** [easy.c:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-289)

Source: [easy.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-286) · [curl.h:2799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2799) · [LMX adapter: net.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3234) · [curl.h:2807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2807) · [LMX adapter: net.lm2:3234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3234) · [http-post.c:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-61)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_cleanup](https://curl.se/libcurl/c/curl_global_cleanup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_0f3b55fc07f96b64"></a>
## `curl_global_init`

NAME curl_global_init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `long` | Mask selecting global libcurl initialization facilities. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_global_init ( long flags )
```

**Native result:** `CURLcode`.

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

Replace `postit.example.com` with the address of your POST handler. Example license — curl; COPYING retained.

**Call shape [`curl_global_init`](../net.lm2#L2362):**

```lm2
net\curl\curl_global_init(input_flags)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

curl_global_init() should be invoked exactly once for each application that
uses libcurl and before any call of other libcurl functions.

This function is thread-safe if CURL_VERSION_THREADSAFE is set in the
curl_version_info_data.features flag (fetch by curl_version_info()).

curl_global_init() globally initializes curl given a bitwise set of the
different features of what to initialize.

</details>

**C implementation:** [easy.c:233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-233)

Source: [easy.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-229) · [curl.h:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2766) · [LMX adapter: net.lm2:2356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2356) · [curl.h:2777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2777) · [LMX adapter: net.lm2:2356](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2356) · [http-post.c:38](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttp-post.c&lang=en#line-38)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_init](https://curl.se/libcurl/c/curl_global_init.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_963668ef3b257294"></a>
## `curl_global_init_mem`

NAME curl_global_init_mem()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `long` | Mask selecting global libcurl initialization facilities. † |
| `m` | `curl_malloc_callback` | Replacement malloc callback for library memory allocation. † |
| `f` | `curl_free_callback` | Replacement free callback for releasing library memory. † |
| `r` | `curl_realloc_callback` | Replacement realloc callback for resizing library allocations. † |
| `s` | `curl_strdup_callback` | Replacement strdup callback for copying strings into allocated storage. † |
| `c` | `curl_calloc_callback` | Replacement calloc callback for zero-initialized allocations. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_global_init_mem ( long flags , curl_malloc_callback m , curl_free_callback f , curl_realloc_callback r , curl_strdup_callback s , curl_calloc_callback c )
```

**Native result:** `CURLcode`.

**Call shape [`curl_global_init_mem`](../net.lm2#L2499):**

```lm2
net\curl\curl_global_init_mem(input_flags input_m input_f input_r input_s input_c)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

curl_global_init() or curl_global_init_mem() should be invoked exactly once
for each application that uses libcurl. This function can be used to
initialize libcurl and set user defined memory management callback
functions. Users can implement memory management routines to check for
memory leaks, check for misuse of the curl library etc. User registered
callback routines is invoked by this library instead of the system
memory management routines like malloc, free etc.

curl_global_init_mem() globally initializes curl and also registers the
user provided callback routines.

</details>

**C implementation:** [easy.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-249)

Source: [easy.c:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-245) · [curl.h:2779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2779) · [LMX adapter: net.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2483) · [curl.h:2792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2792) · [LMX adapter: net.lm2:2483](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2483)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_init_mem](https://curl.se/libcurl/c/curl_global_init_mem.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_a4f0df4269109bcd"></a>
## `curl_global_sslset`

curl_global_sslset() globally initializes the SSL backend to use.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `id` | `curl_sslbackend` | TLS backend identifier requested for global selection. † |
| `name` | `const: @char` | TLS backend name requested for global selection. † |
| `avail` | `const: @@@curl_ssl_backend` | Receives the list of available TLS backends. † |

**LMX result type:** `CURLsslset`.

```c
CURL_EXTERN CURLsslset curl_global_sslset ( curl_sslbackend id , const char * name , const curl_ssl_backend * * * avail )
```

**Native result:** `CURLsslset`.

**Call shape [`curl_global_sslset`](../net.lm2#L2478):**

```lm2
net\curl\curl_global_sslset(input_id input_name input_avail)
```

**C implementation:** [easy.c:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-350)

Source: [easy.c:347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-347) · [curl.h:2867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2867) · [LMX adapter: net.lm2:2468](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2468)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transport Layer Security](https://en.wikipedia.org/wiki/Transport_Layer_Security) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_sslset](https://curl.se/libcurl/c/curl_global_sslset.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_9b1e58ae188d4e29"></a>
## `curl_global_trace`

NAME curl_global_trace()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `const: @char` | Text configuration selecting libcurl trace components. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_global_trace ( const char * config )
```

**Native result:** `CURLcode`.

**Call shape [`curl_global_trace`](../net.lm2#L2150):**

```lm2
net\curl\curl_global_trace(input_config)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

curl_global_trace() can be invoked at application start to
configure which components in curl should participate in tracing.

This function is thread-safe if CURL_VERSION_THREADSAFE is set in the
curl_version_info_data.features flag (fetch by curl_version_info()).

curl_global_trace() globally initializes curl logging.

</details>

**C implementation:** [easy.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-330)

Source: [easy.c:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Feasy.c&lang=en#line-327) · [curl.h:2809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2809) · [LMX adapter: net.lm2:2144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2144) · [curl.h:2820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2820) · [LMX adapter: net.lm2:2144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2144)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_global_trace](https://curl.se/libcurl/c/curl_global_trace.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_c617cd188add3188"></a>
## `curl_maprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_maprintf ( const char * format , ... ) CURL_TEMP_PRINTF ( 1 , 2 )
```

**Native result:** `char *`.

**Call form `curl_maprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [mprintf.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1417)

Source: [mprintf.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-74) · [LMX description: base_curl.lmx:234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-234)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_maprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_edabcf503cdc9b8e"></a>
## `curl_mfprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `@FILE` | C file stream used by the operation. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_mfprintf ( FILE * fd , const char * format , ... ) CURL_TEMP_PRINTF ( 2 , 3 )
```

**Native result:** `int`.

**Call form `curl_mfprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [mprintf.c:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1488)

Source: [mprintf.h:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-58) · [LMX description: base_curl.lmx:235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-235)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_9b1e48e1140819a7"></a>
## `curl_mime_addpart`

NAME curl_mime_addpart()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mime` | `@curl_mime` | MIME multipart body containing parts, headers and their data sources. † |

**LMX result type:** `@curl_mimepart`.

```c
CURL_EXTERN curl_mimepart * curl_mime_addpart ( curl_mime * mime )
```

**Native result:** `curl_mimepart *`.

**Call shape [`curl_mime_addpart`](../net.lm2#L3398):**

```lm2
net\curl\curl_mime_addpart(input_mime)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Append a new empty part to the given mime context and return a handle to
the created part.

Create a mime part and append it to a mime handle's part list.

</details>

**C implementation — source variants:** [mime.c:1278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1278) · [mime.c:2245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2245)

Source: [mime.c:1277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1277) · [curl.h:2482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2482) · [LMX adapter: net.lm2:3392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3392) · [curl.h:2490](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2490) · [LMX adapter: net.lm2:3392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3392)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_addpart](https://curl.se/libcurl/c/curl_mime_addpart.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_6cc3058b3d13ee35"></a>
## `curl_mime_data`

NAME curl_mime_data()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `data` | `const: @char` | In-memory payload to use as this MIME part body. † |
| `datasize` | `size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_data ( curl_mimepart * part , const char * data , size_t datasize )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_data`](../net.lm2#L3093):**

```lm2
net\curl\curl_mime_data(input_part input_data input_datasize)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part data source from memory data,

Set mime part content from memory data.

</details>

**C implementation — source variants:** [mime.c:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1337) · [mime.c:2279](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2279)

Source: [mime.c:1336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1336) · [curl.h:2530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2530) · [LMX adapter: net.lm2:3082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3082) · [curl.h:2537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2537) · [LMX adapter: net.lm2:3082](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3082)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_data](https://curl.se/libcurl/c/curl_mime_data.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_91ae41d0baab0760"></a>
## `curl_mime_data_cb`

NAME curl_mime_data_cb()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `datasize` | `curl_off_t` | Known payload size in bytes, or the API unknown-size sentinel for a streamed part. † |
| `readfunc` | `curl_read_callback` | Callback supplying body bytes for this MIME part. † |
| `seekfunc` | `curl_seek_callback` | Callback repositioning the MIME body data source when retrying or seeking. † |
| `freefunc` | `curl_free_callback` | Callback releasing the application data-source context when the part is cleaned up. † |
| `arg` | `@` | Application data-source context passed to this part read, seek and cleanup callbacks. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_data_cb ( curl_mimepart * part , curl_off_t datasize , curl_read_callback readfunc , curl_seek_callback seekfunc , curl_free_callback freefunc , void * arg )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_data_cb`](../net.lm2#L3116):**

```lm2
net\curl\curl_mime_data_cb(input_part input_datasize input_readfunc input_seekfunc input_freefunc input_arg)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part data source from callback function.

Set mime part content from callback.

</details>

**C implementation — source variants:** [mime.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1479) · [mime.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2294)

Source: [mime.c:1478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1478) · [curl.h:2550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2550) · [LMX adapter: net.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3098) · [curl.h:2557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2557) · [LMX adapter: net.lm2:3098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3098)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_data_cb](https://curl.se/libcurl/c/curl_mime_data_cb.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_930fa55d6f440a7f"></a>
## `curl_mime_encoder`

NAME curl_mime_encoder()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `encoding` | `const: @char` | Content-transfer encoding name applied to the MIME part. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_encoder ( curl_mimepart * part , const char * encoding )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_encoder`](../net.lm2#L3030):**

```lm2
net\curl\curl_mime_encoder(input_part input_encoding)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime data transfer encoder.

Set mime data transfer encoder.

</details>

**C implementation — source variants:** [mime.c:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1438) · [mime.c:2272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2272)

Source: [mime.c:1437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1437) · [curl.h:2520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2520) · [LMX adapter: net.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3021) · [curl.h:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2527) · [LMX adapter: net.lm2:3021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3021)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_encoder](https://curl.se/libcurl/c/curl_mime_encoder.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_09ee675dbb504652"></a>
## `curl_mime_filedata`

NAME curl_mime_filedata()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_filedata ( curl_mimepart * part , const char * filename )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_filedata`](../net.lm2#L3043):**

```lm2
net\curl\curl_mime_filedata(input_part input_filename)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part data source from named file.

Set mime part content from named local file.

</details>

**C implementation — source variants:** [mime.c:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1364) · [mime.c:2287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2287)

Source: [mime.c:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1363) · [curl.h:2540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2540) · [LMX adapter: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3034) · [curl.h:2547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2547) · [LMX adapter: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3034)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_filedata](https://curl.se/libcurl/c/curl_mime_filedata.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_702a710aae35a2f4"></a>
## `curl_mime_filename`

NAME curl_mime_filename()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `filename` | `const: @char` | File name advertised for the MIME part. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_filename ( curl_mimepart * part , const char * filename )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_filename`](../net.lm2#L3051):**

```lm2
net\curl\curl_mime_filename(input_part input_filename)
```

<a id="worked-capi_702a710aae35a2f4"></a>
**LMX example · `curl_mime_filename`**

Collect the inputs of `curl_mime_filename` in one method description.

```lm2
ReadCurlMimeFilename:
    @net\curl\curl_mimepart: part
    const: @char: filename
    return: net\curl\CURLcode
    run:
        return: net\curl\curl_mime_filename(part filename)
```

Calling `run` yields a `CURLcode` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part remote filename.

Set mime part remote filename.

</details>

**C implementation — source variants:** [mime.c:1320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1320) · [mime.c:2258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2258)

Source: [mime.c:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1319) · [curl.h:2501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2501) · [LMX adapter: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3034) · [curl.h:2508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2508) · [LMX adapter: net.lm2:3034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3034)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_filename](https://curl.se/libcurl/c/curl_mime_filename.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b481787d032f339a"></a>
## `curl_mime_free`

NAME curl_mime_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mime` | `@curl_mime` | MIME multipart body containing parts, headers and their data sources. † |

```c
CURL_EXTERN void curl_mime_free ( curl_mime * mime )
```

**Native result:** `void`.

**Call shape [`curl_mime_free`](../net.lm2#L3407):**

```lm2
net\curl\curl_mime_free(input_mime)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

release a mime handle and its substructures.

Non-recursively delete a mime handle and its parts.

</details>

**C implementation — source variants:** [mime.c:1094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1094) · [mime.c:2240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2240)

Source: [mime.c:1093](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1093) · [curl.h:2473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2473) · [LMX adapter: net.lm2:3402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3402) · [curl.h:2480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2480) · [LMX adapter: net.lm2:3402](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3402)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_free](https://curl.se/libcurl/c/curl_mime_free.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_830f31febd312f8f"></a>
## `curl_mime_headers`

NAME curl_mime_headers()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `headers` | `@struct_curl_slist` | Linked list of strings used by libcurl. † |
| `take_ownership` | `int` | Whether the MIME part assumes responsibility for freeing the supplied header list. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_headers ( curl_mimepart * part , struct curl_slist * headers , int take_ownership )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_headers`](../net.lm2#L3146):**

```lm2
net\curl\curl_mime_headers(input_part input_headers input_take_ownership)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part headers.

Set mime part headers.

</details>

**C implementation — source variants:** [mime.c:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1461) · [mime.c:2316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2316)

Source: [mime.c:1460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1460) · [curl.h:2573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2573) · [LMX adapter: net.lm2:3135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3135) · [curl.h:2580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2580) · [LMX adapter: net.lm2:3135](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_headers](https://curl.se/libcurl/c/curl_mime_headers.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_3632f1ce8af6a479"></a>
## `curl_mime_init`

NAME curl_mime_init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `easy` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `@curl_mime`.

```c
CURL_EXTERN curl_mime * curl_mime_init ( CURL * easy )
```

**Native result:** `curl_mime *`.

**Call shape [`curl_mime_init`](../net.lm2#L3311):**

```lm2
net\curl\curl_mime_init(input_easy)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Create a mime context and return its handle. The easy parameter is the
target handle.

Mime not compiled in: define stubs for externally-referenced functions.

</details>

**C implementation — source variants:** [mime.c:1246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1246) · [mime.c:2234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2234)

Source: [mime.c:2233](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2233) · [curl.h:2463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2463) · [LMX adapter: net.lm2:3305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3305) · [curl.h:2471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2471) · [LMX adapter: net.lm2:3305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3305)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_init](https://curl.se/libcurl/c/curl_mime_init.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_e64a5792f2125256"></a>
## `curl_mime_name`

NAME curl_mime_name()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `name` | `const: @char` | Form field name advertised for this MIME part. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_name ( curl_mimepart * part , const char * name )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_name`](../net.lm2#L3077):**

```lm2
net\curl\curl_mime_name(input_part input_name)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime/form part name.

Set mime part name.

</details>

**C implementation — source variants:** [mime.c:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1303) · [mime.c:2251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2251)

Source: [mime.c:1302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1302) · [curl.h:2492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2492) · [LMX adapter: net.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3068) · [curl.h:2499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2499) · [LMX adapter: net.lm2:3068](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3068)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_name](https://curl.se/libcurl/c/curl_mime_name.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_af47510b16345f1c"></a>
## `curl_mime_subparts`

NAME curl_mime_subparts()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `subparts` | `@curl_mime` | MIME multipart body containing parts, headers and their data sources. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_subparts ( curl_mimepart * part , curl_mime * subparts )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_subparts`](../net.lm2#L3130):**

```lm2
net\curl\curl_mime_subparts(input_part input_subparts)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part data source from subparts.

</details>

**C implementation — source variants:** [mime.c:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1553) · [mime.c:2309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2309)

Source: [curl.h:2564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2564) · [LMX adapter: net.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3121) · [curl.h:2571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2571) · [LMX adapter: net.lm2:3121](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3121)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_subparts](https://curl.se/libcurl/c/curl_mime_subparts.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_09eb18e37e6575a5"></a>
## `curl_mime_type`

NAME curl_mime_type()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `part` | `@curl_mimepart` | One MIME body part whose name, content, media type, encoding and headers are being configured. † |
| `mimetype` | `const: @char` | Media type advertised in this part Content-Type header. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_mime_type ( curl_mimepart * part , const char * mimetype )
```

**Native result:** `CURLcode`.

**Call shape [`curl_mime_type`](../net.lm2#L3064):**

```lm2
net\curl\curl_mime_type(input_part input_mimetype)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Set mime part type.

Set mime part type.

</details>

**C implementation — source variants:** [mime.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1412) · [mime.c:2265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-2265)

Source: [mime.c:1411](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmime.c&lang=en#line-1411) · [curl.h:2511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2511) · [LMX adapter: net.lm2:3055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3055) · [curl.h:2518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2518) · [LMX adapter: net.lm2:3055](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3055)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mime_type](https://curl.se/libcurl/c/curl_mime_type.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_861cfc914dec0395"></a>
## `curl_mprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_mprintf ( const char * format , ... ) CURL_TEMP_PRINTF ( 1 , 2 )
```

**Native result:** `int`.

**Call form `curl_mprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [mprintf.c:1498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1498)

Source: [mprintf.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-56) · [LMX description: base_curl.lmx:248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-248)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_6e51b34b7b5738b3"></a>
## `curl_msnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | Destination for the formatted output text. † |
| `maxlength` | `size_t` | Maximum destination-buffer size in bytes, including the terminating NUL. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_msnprintf ( char * buffer , size_t maxlength , const char * format , ... ) CURL_TEMP_PRINTF ( 3 , 4 )
```

**Native result:** `int`.

**Call form `curl_msnprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [mprintf.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1272)

Source: [mprintf.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-62) · [LMX description: base_curl.lmx:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-249)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_msnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_33c81082a283eab3"></a>
## `curl_msprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | Destination for the formatted output text. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_msprintf ( char * buffer , const char * format , ... ) CURL_TEMP_PRINTF ( 2 , 3 )
```

**Native result:** `int`.

**Call form `curl_msprintf`:** variadic arguments require a finite typed specialization

**C implementation:** [mprintf.c:1444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1444)

Source: [mprintf.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-60) · [LMX description: base_curl.lmx:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_msprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_6221abd410beecac"></a>
## `curl_multi_add_handle`

Name: curl_multi_add_handle()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_add_handle ( CURLM * m , CURL * curl )
```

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_multi_add_handle`](../net.lm2#L2561):**

```lm2
net\curl\curl_multi_add_handle(input_m input_curl)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    add a standard curl handle to the multi stack

</details>

**C implementation:** [multi.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-573)

Source: [multi.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-128) · [LMX adapter: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2552) · [multi.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-135) · [LMX adapter: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2552) · [multi-single.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=en#line-59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_add_handle](https://curl.se/libcurl/c/curl_multi_add_handle.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_cb05bf14aa944f2f"></a>
## `curl_multi_assign`

Name: curl_multi_assign()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `sockfd` | `curl_socket_t` | Socket descriptor to associate with application socket state. † |
| `sockp` | `@` | Application socket state later supplied to the multi socket callback. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_assign ( CURLM * m , curl_socket_t sockfd , void * sockp )
```

**Result:** CURLM error code.

**Call shape [`curl_multi_assign`](../net.lm2#L2547):**

```lm2
net\curl\curl_multi_assign(input_m input_sockfd input_sockp)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    This function sets an association in the multi handle between the
given socket and a private pointer of the application. This is
(only) useful for curl_multi_socket uses.

</details>

**C implementation:** [multi.c:3835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3835)

Source: [multi.h:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-441) · [LMX adapter: net.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2536) · [multi.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-450) · [LMX adapter: net.lm2:2536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_assign](https://curl.se/libcurl/c/curl_multi_assign.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2b628589caaae459"></a>
## `curl_multi_cleanup`

Name: curl_multi_cleanup()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_cleanup ( CURLM * m )
```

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_multi_cleanup`](../net.lm2#L3323):**

```lm2
net\curl\curl_multi_cleanup(input_m)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    Cleans up and removes a whole multi stack. It does not free or
touch any individual easy handles in any way. We need to define
in what state those handles are going to be if this function is
called in the middle of a transfer.

</details>

**C implementation:** [multi.c:2984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-2984)

Source: [multi.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-219) · [LMX adapter: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3316) · [multi.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-229) · [LMX adapter: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3316) · [multi-single.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=en#line-78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_cleanup](https://curl.se/libcurl/c/curl_multi_cleanup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_6894d80b99b9bf51"></a>
## `curl_multi_fdset`

Name: curl_multi_fdset()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `read_fd_set` | `@fd_set` | Read/write/exception descriptor set populated with sockets relevant to the multi transfers. † |
| `write_fd_set` | `@fd_set` | Read/write/exception descriptor set populated with sockets relevant to the multi transfers. † |
| `exc_fd_set` | `@fd_set` | Read/write/exception descriptor set populated with sockets relevant to the multi transfers. † |
| `max_fd` | `@int` | Receives the highest socket descriptor in the returned sets. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_fdset ( CURLM * m , fd_set * read_fd_set , fd_set * write_fd_set , fd_set * exc_fd_set , int * max_fd )
```

**Result:** CURLMcode type, general multi error code.

**Call shape [`curl_multi_fdset`](../net.lm2#L2592):**

```lm2
net\curl\curl_multi_fdset(input_m input_read_fd_set input_write_fd_set input_exc_fd_set input_max_fd)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    Ask curl for its fd_set sets. The app can use these to select() or
poll() on. We want curl_multi_perform() called as soon as one of
them are ready.

</details>

**C implementation:** [multi.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1240)

Source: [multi.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-148) · [LMX adapter: net.lm2:2574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2574) · [multi.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-157) · [LMX adapter: net.lm2:2574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2574)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_fdset](https://curl.se/libcurl/c/curl_multi_fdset.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_8a04cab82b5f6cf5"></a>
## `curl_multi_get_handles`

Name: curl_multi_get_handles()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |

**LMX result type:** `@@CURL`.

```c
CURL_EXTERN CURL * * curl_multi_get_handles ( CURLM * m )
```

**Result:** NULL on failure, otherwise a CURL **array pointer

**Call shape [`curl_multi_get_handles`](../net.lm2#L3341):**

```lm2
net\curl\curl_multi_get_handles(input_m)
```

<a id="worked-capi_8a04cab82b5f6cf5"></a>
**LMX example · `curl_multi_get_handles`**

Save the address returned by `curl_multi_get_handles` and check it before accessing the data.

```lm2
@@net\curl\CURL: address := net\curl\curl_multi_get_handles(m)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Desc:    Returns an allocated array holding all handles currently added to
the multi handle. Marks the final entry with a NULL pointer. If
there is no easy handle added to the multi handle, this function
returns an array with the first entry as a NULL pointer.

</details>

**C implementation:** [multi.c:3916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3916)

Source: [multi.h:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-453) · [LMX adapter: net.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3334) · [multi.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-463) · [LMX adapter: net.lm2:3334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3334)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_get_handles](https://curl.se/libcurl/c/curl_multi_get_handles.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_76cacf19caab702f"></a>
## `curl_multi_get_offt`

Name: curl_multi_get_offt()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `info` | `CURLMinfo_offt` | Selector of the multi-handle numeric information to retrieve. † |
| `pvalue` | `@curl_off_t` | Receives the selected multi-handle numeric value. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_get_offt ( CURLM * m , CURLMinfo_offt info , curl_off_t * pvalue )
```

**Result:** CULRM_OK or error when value could not be obtained.

**Call shape [`curl_multi_get_offt`](../net.lm2#L2515):**

```lm2
net\curl\curl_multi_get_offt(input_m input_info input_pvalue)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    Retrieves a numeric value for the `CURLMINFO_*` enums.

</details>

**C implementation:** [multi.c:3946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3946)

Source: [multi.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-485) · [LMX adapter: net.lm2:2504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2504) · [multi.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-492) · [LMX adapter: net.lm2:2504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2504)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_get_offt](https://curl.se/libcurl/c/curl_multi_get_offt.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_4f4cb555673f7a53"></a>
## `curl_multi_info_read`

Name: curl_multi_info_read()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `msgs_in_queue` | `@int` | Receives the number of completion messages still queued after this read. † |

**LMX result type:** `@CURLMsg`.

```c
CURL_EXTERN CURLMsg * curl_multi_info_read ( CURLM * m , int * msgs_in_queue )
```

**Result:** A pointer to a filled-in struct, or NULL if it failed or ran out
of structs. It also writes the number of messages left in the
queue (after this read) in the integer the second argument points
to.

**Call shape [`curl_multi_info_read`](../net.lm2#L2607):**

```lm2
net\curl\curl_multi_info_read(input_m input_msgs_in_queue)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    Ask the multi handle if there is any messages/informationals from
the individual transfers. Messages include informationals such as
error code from the transfer or the fact that a transfer is
completed. More details on these should be written down as well.

Repeated calls to this function return a new struct each time,
until a special "end of msgs" struct is returned as a signal that
there is no more to get at this point.

The data the returned pointer points to does not survive calling
curl_multi_cleanup().

The 'CURLMsg' struct is meant to be simple and only contain basic
information. If more involved information is wanted, we provide
the particular "transfer handle" in that struct and that
should/could/would be used in subsequent curl_easy_getinfo() calls
(or similar). The point being that we must never expose complex
structs to applications, as then we undoubtably get backwards
compatibility problems in the future.

curl_multi_info_read()

This function is the primary way for a multi/multi_socket application to
figure out if a transfer has ended.

</details>

**C implementation:** [multi.c:3094](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3094)

Source: [multi.c:3087](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3087) · [multi.h:231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-231) · [LMX adapter: net.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2597) · [multi.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-259) · [LMX adapter: net.lm2:2597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2597)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_info_read](https://curl.se/libcurl/c/curl_multi_info_read.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_75f95689eb694736"></a>
## `curl_multi_init`

Name: curl_multi_init()

### Arguments

No arguments.

**LMX result type:** `@CURLM`.

```c
CURL_EXTERN CURLM * curl_multi_init ( void )
```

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_multi_init`](../net.lm2#L3205):**

```lm2
net\curl\curl_multi_init()
```

<details>
<summary>Details from the library documentation</summary>

Desc:    initialize multi-style curl usage

</details>

**C implementation:** [multi.c:377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-377)

Source: [multi.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-119) · [LMX adapter: net.lm2:3198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3198) · [multi.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-126) · [LMX adapter: net.lm2:3198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3198) · [multi-single.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=en#line-55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_init](https://curl.se/libcurl/c/curl_multi_init.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_cbe9e8522921dcf7"></a>
## `curl_multi_notify_disable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `notification` | `uint` | Notification category to enable or disable for the multi handle. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_notify_disable ( CURLM * m , unsigned int notification )
```

**Native result:** `CURLMcode`.

**Call shape [`curl_multi_notify_disable`](../net.lm2#L2700):**

```lm2
net\curl\curl_multi_notify_disable(input_m input_notification)
```

**C implementation:** [multi.c:4226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-4226)

Source: [multi.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-551) · [LMX adapter: net.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2693)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_notify_disable](https://curl.se/libcurl/c/curl_multi_notify_disable.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_c0f53e28574d6bb9"></a>
## `curl_multi_notify_enable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `notification` | `uint` | Notification category to enable or disable for the multi handle. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_notify_enable ( CURLM * m , unsigned int notification )
```

**Native result:** `CURLMcode`.

**Call shape [`curl_multi_notify_enable`](../net.lm2#L2706):**

```lm2
net\curl\curl_multi_notify_enable(input_m input_notification)
```

**C implementation:** [multi.c:4214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-4214)

Source: [multi.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-554) · [LMX adapter: net.lm2:2693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2693)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_notify_enable](https://curl.se/libcurl/c/curl_multi_notify_enable.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_eaefb387b512de84"></a>
## `curl_multi_perform`

Name: curl_multi_perform()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `running_handles` | `@int` | Receives the number of easy handles whose transfers are still running. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_perform ( CURLM * m , int * running_handles )
```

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_multi_perform`](../net.lm2#L2621):**

```lm2
net\curl\curl_multi_perform(input_m input_running_handles)
```

<details>
<summary>Details from the library documentation</summary>

Desc: When the app thinks there is data available for curl it calls this
function to read/write whatever there is right now. This returns
as soon as the reads and writes are done. This function does not
require that there actually is data available for reading or that
data can be written, it can be called. It returns the number of
handles that still transfer data in the second argument's
integer-pointer.

</details>

**C implementation:** [multi.c:2972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-2972)

Source: [multi.h:200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-200) · [LMX adapter: net.lm2:2611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2611) · [multi.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-216) · [LMX adapter: net.lm2:2611](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2611) · [multi-single.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=en#line-62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_perform](https://curl.se/libcurl/c/curl_multi_perform.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d0627e579b718477"></a>
## `curl_multi_poll`

Name: curl_multi_poll()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `extra_fds` | `@[]struct_curl_waitfd` | Additional application socket descriptors and requested/returned readiness events to include in the wait. † |
| `extra_nfds` | `uint` | Number of additional descriptor records in extra_fds. † |
| `timeout_ms` | `int` | Timeout or duration expressed in milliseconds. † |
| `ret` | `@int` | Receives the number of descriptors reporting readiness events. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_poll ( CURLM * m , struct curl_waitfd extra_fds [ ] , unsigned int extra_nfds , int timeout_ms , int * ret )
```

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_multi_poll`](../net.lm2#L2676):**

```lm2
net\curl\curl_multi_poll(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
```

<details>
<summary>Details from the library documentation</summary>

Desc:     Poll on all fds within a CURLM set as well as any
additional fds passed to the function.

</details>

**C implementation:** [multi.c:1660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1660)

Source: [multi.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-177) · [LMX adapter: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2660) · [multi.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-185) · [LMX adapter: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2660) · [multi-single.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=en#line-66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_poll](https://curl.se/libcurl/c/curl_multi_poll.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_834406933edd29b2"></a>
## `curl_multi_remove_handle`

Name: curl_multi_remove_handle()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_remove_handle ( CURLM * m , CURL * curl )
```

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_multi_remove_handle`](../net.lm2#L2569):**

```lm2
net\curl\curl_multi_remove_handle(input_m input_curl)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    removes a curl handle from the multi stack again

</details>

**C implementation:** [multi.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-884)

Source: [multi.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-138) · [LMX adapter: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2552) · [multi.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-145) · [LMX adapter: net.lm2:2552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2552) · [multi-single.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fmulti-single.c&lang=en#line-76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_remove_handle](https://curl.se/libcurl/c/curl_multi_remove_handle.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_e68ae901e3f85f95"></a>
## `curl_multi_setopt`

Name: curl_multi_setopt()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `option` | `CURLMoption` | Typed option identifier selecting the handle setting and the required value contract. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_setopt ( CURLM * m , CURLMoption option , ... )
```

**Result:** CURLM error code.

**Call form `curl_multi_setopt`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

Desc:    Sets options for the multi handle.

</details>

**C implementation:** [multi.c:3330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

Source: [multi.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-431) · [LMX description: base_curl.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-264) · [multi.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-438) · [LMX description: base_curl.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_setopt](https://curl.se/libcurl/c/curl_multi_setopt.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_190857a67dbf4492"></a>
## `curl_multi_setopt_content_length_penalty_size`

Passes the former HTTP pipelining response size threshold. This option has no scheduling effect in this version.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `bytes` | `curl_off_t` | Size in bytes. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_CONTENT_LENGTH_PENALTY_SIZE, bytes);
```

**Call shape [`curl_multi_setopt_content_length_penalty_size`](../typed/curl.lm2#L769):**

```lm2
net\curl\curl_multi_setopt_content_length_penalty_size(input_multi input_bytes)
```

<a id="worked-capi_190857a67dbf4492"></a>
**LMX example · `curl_multi_setopt_content_length_penalty_size`**

A legacy HTTP pipeline used a 1 MiB response threshold. Check whether libcurl still accepts it.

```lm2
net\curl\curl_off_t: bytes := 1048576
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_content_length_penalty_size(multi bytes)
```

The status is 0. The option remains for compatibility and no longer changes the scheduling of requests.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_0df37b342782d84a"></a>
## `curl_multi_setopt_max_total_connections`

Limits the total number of simultaneous connections for a transfer group. Zero removes the limit.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `limit` | `long` | Maximum connection count. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_MAX_TOTAL_CONNECTIONS, limit);
```

**Call shape [`curl_multi_setopt_max_total_connections`](../typed/curl.lm2#L777):**

```lm2
net\curl\curl_multi_setopt_max_total_connections(input_multi input_limit)
```

<a id="worked-capi_0df37b342782d84a"></a>
**LMX example · `curl_multi_setopt_max_total_connections`**

Limit the multi handle to six simultaneous connections.

```lm2
long: limit := 6
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_max_total_connections(multi limit)
int: configured := status = 0
```

Once configured, new connections beyond the limit wait for capacity. Several requests may share a connection.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_ff9b392e35f0d885"></a>
## `curl_multi_setopt_notifyfunction`

Registers a notification callback for the transfer group. Select the events of interest separately.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `onNotify` | `curl_notify_callback` | Multi-event notification callback. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_NOTIFYFUNCTION, onNotify);
```

**Call shape [`curl_multi_setopt_notifyfunction`](../typed/curl.lm2#L785):**

```lm2
net\curl\curl_multi_setopt_notifyfunction(input_multi input_onNotify)
```

<a id="worked-capi_ff9b392e35f0d885"></a>
**LMX example · `curl_multi_setopt_notifyfunction`**

Let `onNotify` wake the event loop when transfer completion messages arrive.

```lm2
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_notifyfunction(multi onNotify)
int: notifierReady := status = 0
```

After registering the callback, enable `CURLMNOTIFY_INFO_READ` with `curl_multi_notify_enable`. Registration and event selection are separate steps.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_64fb6b4273df88e3"></a>
## `curl_multi_setopt_pipelining_site_bl`

Passes the former HTTP pipelining exclusion list. This version accepts the list without changing its behaviour.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `sites` | `@@char` | Null-terminated list of host names. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_PIPELINING_SITE_BL, sites);
```

**Call shape [`curl_multi_setopt_pipelining_site_bl`](../typed/curl.lm2#L761):**

```lm2
net\curl\curl_multi_setopt_pipelining_site_bl(input_multi input_sites)
```

<a id="worked-capi_64fb6b4273df88e3"></a>
**LMX example · `curl_multi_setopt_pipelining_site_bl`**

A legacy client passes a null-terminated list `sites` of hosts excluded from HTTP pipelining.

```lm2
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_pipelining_site_bl(multi sites)
int: accepted := status = 0
```

Libcurl accepts the list for compatibility and leaves request scheduling unchanged.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_c0d61211967ca896"></a>
## `curl_multi_setopt_pushfunction`

Lets the application accept or decline a transfer offered by an HTTP/2 server.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `onPush` | `curl_push_callback` | HTTP/2 server push callback. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_PUSHFUNCTION, onPush);
```

**Call shape [`curl_multi_setopt_pushfunction`](../typed/curl.lm2#L793):**

```lm2
net\curl\curl_multi_setopt_pushfunction(input_multi input_onPush)
```

<a id="worked-capi_c0d61211967ca896"></a>
**LMX example · `curl_multi_setopt_pushfunction`**

An HTTP/2 server offers additional files. Register `onPush` to accept only resources the client needs.

```lm2
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_pushfunction(multi onPush)
int: pushReady := status = 0
```

For a file that is already cached, the callback can decline the offer with `CURL_PUSH_DENY`.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_6d10a95f27f1aaf7"></a>
## `curl_multi_setopt_socketdata`

Supplies the socket callback with application data shared by the transfer group.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `context` | `@` | Application data passed to the callback. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_SOCKETDATA, context);
```

**Call shape [`curl_multi_setopt_socketdata`](../typed/curl.lm2#L753):**

```lm2
net\curl\curl_multi_setopt_socketdata(input_multi input_context)
```

<a id="worked-capi_6d10a95f27f1aaf7"></a>
**LMX example · `curl_multi_setopt_socketdata`**

One event loop manages the transfer group. Pass the pointer `context` to the socket callback.

```lm2
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_socketdata(multi context)
int: contextSet := status = 0
```

Each event delivers that same pointer to the callback. Keep the data available for every call.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_ee648cfb5e74f23a"></a>
## `curl_multi_setopt_socketfunction`

Tells the event loop when to start or stop monitoring a socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `onSocket` | `curl_socket_callback` | Socket event callback. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_SOCKETFUNCTION, onSocket);
```

**Call shape [`curl_multi_setopt_socketfunction`](../typed/curl.lm2#L801):**

```lm2
net\curl\curl_multi_setopt_socketfunction(input_multi input_onSocket)
```

<a id="worked-capi_ee648cfb5e74f23a"></a>
**LMX example · `curl_multi_setopt_socketfunction`**

Integrate the transfer group into an event loop. Use `onSocket` to update the list of watched sockets.

```lm2
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_socketfunction(multi onSocket)
int: watcherReady := status = 0
```

On `CURL_POLL_REMOVE` the callback stops watching that socket. Libcurl manages its lifetime.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_43d9c9c1dd3b5942"></a>
## `curl_multi_setopt_timerfunction`

Tells the event loop when to schedule the timer for its next call to libcurl.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `multi` | `@CURLM` | Handle for a group of concurrent transfers. |
| `onTimer` | `curl_multi_timer_callback` | Timer scheduling callback. |

**LMX result type:** `CURLMcode`.

```c
curl_multi_setopt(multi, CURLMOPT_TIMERFUNCTION, onTimer);
```

**Call shape [`curl_multi_setopt_timerfunction`](../typed/curl.lm2#L809):**

```lm2
net\curl\curl_multi_setopt_timerfunction(input_multi input_onTimer)
```

<a id="worked-capi_43d9c9c1dd3b5942"></a>
**LMX example · `curl_multi_setopt_timerfunction`**

Attach the onTimer callback to multi so it can update the event loop timer.

```lm2
net\curl\CURLMcode: status := net\curl\curl_multi_setopt_timerfunction(multi onTimer)
int: installed := status = 0
```

A zero result confirms registration. When libcurl supplies an interval of −1, the callback should cancel the previous timer.

**C implementation** [multi.c:3330 (curl_multi_setopt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_dcd9e803d8780000"></a>
## `curl_multi_socket`

we define curl_multi_socket() in the public multi.h header

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `s` | `curl_socket_t` | Socket whose readiness is being processed, or the curl timeout sentinel. † |
| `running_handles` | `@int` | Receives the number of easy handles whose transfers are still running. † |

```c
CURL_EXTERN CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" ) curl_multi_socket ( CURLM * m , curl_socket_t s , int * running_handles )
```

**Native result:** `CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" )`.

**Call form `curl_multi_socket`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [multi.c:3464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3464)

Source: [multi.c:3461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3461) · [multi.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-317) · [LMX description: base_curl.lmx:266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-266)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket](https://curl.se/libcurl/c/curl_multi_socket.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_522636ed3c383508"></a>
## `curl_multi_socket_action`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `s` | `curl_socket_t` | Socket whose readiness is being processed, or the curl timeout sentinel. † |
| `ev_bitmask` | `int` | Bit mask of observed socket readiness/error events supplied to the multi state machine. † |
| `running_handles` | `@int` | Receives the number of easy handles whose transfers are still running. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_socket_action ( CURLM * m , curl_socket_t s , int ev_bitmask , int * running_handles )
```

**Native result:** `CURLMcode`.

**Call shape [`curl_multi_socket_action`](../net.lm2#L2531):**

```lm2
net\curl\curl_multi_socket_action(input_m input_s input_ev_bitmask input_running_handles)
```

**C implementation:** [multi.c:3476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3476)

Source: [multi.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-319) · [LMX adapter: net.lm2:2520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2520)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket_action](https://curl.se/libcurl/c/curl_multi_socket_action.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2f751f4889c267db"></a>
## `curl_multi_socket_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `running_handles` | `@int` | Receives the number of easy handles whose transfers are still running. † |

```c
CURL_EXTERN CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" ) curl_multi_socket_all ( CURLM * m , int * running_handles )
```

**Native result:** `CURLMcode CURL_DEPRECATED ( 7.19 . 5 , "Use curl_multi_socket_action()" )`.

**Call form `curl_multi_socket_all`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [multi.c:3489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3489)

Source: [multi.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-325) · [LMX description: base_curl.lmx:269](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-269)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_socket_all](https://curl.se/libcurl/c/curl_multi_socket_all.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_27f1032fcae3c447"></a>
## `curl_multi_strerror`

Name: curl_multi_strerror()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `CURLMcode` | Error/status code in this curl API family whose human-readable explanation is requested. † |

**LMX result type:** `const: @char`.

```c
CURL_EXTERN const char * curl_multi_strerror ( CURLMcode error )
```

**Result:** A pointer to a null-terminated error message.

**Call shape [`curl_multi_strerror`](../net.lm2#L1943):**

```lm2
net\curl\curl_multi_strerror(input_error)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    The curl_multi_strerror function may be used to turn a CURLMcode
value into the equivalent human readable error string. This is
useful for printing meaningful error messages.

</details>

**C implementation:** [strerror.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-326)

Source: [multi.h:262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-262) · [LMX adapter: net.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1936) · [multi.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-271) · [LMX adapter: net.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1936)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_strerror](https://curl.se/libcurl/c/curl_multi_strerror.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_5ce1f93c1fee37d8"></a>
## `curl_multi_timeout`

Name: curl_multi_timeout()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `timeout_ms` | `@long` | Receives the maximum recommended wait in milliseconds before the next multi timeout action. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_timeout ( CURLM * m , long * timeout_ms )
```

**Result:** CURLM error code.

**Call shape [`curl_multi_timeout`](../net.lm2#L2636):**

```lm2
net\curl\curl_multi_timeout(input_m input_timeout_ms)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    Returns the maximum number of milliseconds the app is allowed to
wait before curl_multi_socket() or curl_multi_perform() must be
called (to allow libcurl's timed events to take place).

</details>

**C implementation:** [multi.c:3562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-3562)

Source: [multi.h:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-334) · [LMX adapter: net.lm2:2626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2626) · [multi.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-343) · [LMX adapter: net.lm2:2626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2626)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_timeout](https://curl.se/libcurl/c/curl_multi_timeout.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_ba9e42482d3e61cd"></a>
## `curl_multi_wait`

Name: curl_multi_wait()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `extra_fds` | `@[]struct_curl_waitfd` | Additional application socket descriptors and requested/returned readiness events to include in the wait. † |
| `extra_nfds` | `uint` | Number of additional descriptor records in extra_fds. † |
| `timeout_ms` | `int` | Timeout or duration expressed in milliseconds. † |
| `ret` | `@int` | Receives the number of descriptors reporting readiness events. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_wait ( CURLM * m , struct curl_waitfd extra_fds [ ] , unsigned int extra_nfds , int timeout_ms , int * ret )
```

**Result:** CURLMcode type, general multi error code.

**Call shape [`curl_multi_wait`](../net.lm2#L2688):**

```lm2
net\curl\curl_multi_wait(input_m input_extra_fds input_extra_nfds input_timeout_ms input_ret)
```

<details>
<summary>Details from the library documentation</summary>

Desc:     Poll on all fds within a CURLM set as well as any
additional fds passed to the function.

</details>

**C implementation:** [multi.c:1644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1644)

Source: [multi.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-163) · [LMX adapter: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2660) · [multi.h:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-171) · [LMX adapter: net.lm2:2660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2660)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_wait](https://curl.se/libcurl/c/curl_multi_wait.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b5834e5ab3ef66e6"></a>
## `curl_multi_waitfds`

Name: curl_multi_waitfds()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |
| `ufds` | `@struct_curl_waitfd` | Destination array for socket descriptors and readiness interests used by the multi handle. † |
| `size` | `uint` | Capacity of the supplied curl_waitfd array in elements. † |
| `fd_count` | `@uint` | Receives the number of socket records required by the multi handle. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_waitfds ( CURLM * m , struct curl_waitfd * ufds , unsigned int size , unsigned int * fd_count )
```

**Result:** CURLMcode type, general multi error code.

**Call shape [`curl_multi_waitfds`](../net.lm2#L2655):**

```lm2
net\curl\curl_multi_waitfds(input_m input_ufds input_size input_fd_count)
```

<details>
<summary>Details from the library documentation</summary>

Desc:    Ask curl for fds for polling. The app can use these to poll on.
We want curl_multi_perform() called as soon as one of them are
ready. Passing zero size allows to get a number of fds.

</details>

**C implementation:** [multi.c:1295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1295)

Source: [multi.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-522) · [LMX adapter: net.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2641) · [multi.h:531](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-531) · [LMX adapter: net.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2641)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_waitfds](https://curl.se/libcurl/c/curl_multi_waitfds.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_469c91b150b07d33"></a>
## `curl_multi_wakeup`

Name: curl_multi_wakeup()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@CURLM` | libcurl multi handle coordinating several transfers. † |

**LMX result type:** `CURLMcode`.

```c
CURL_EXTERN CURLMcode curl_multi_wakeup ( CURLM * m )
```

**Result:** CURLMcode type, general multi error code.

**Call shape [`curl_multi_wakeup`](../net.lm2#L3330):**

```lm2
net\curl\curl_multi_wakeup(input_m)
```

<details>
<summary>Details from the library documentation</summary>

Desc:     wakes up a sleeping curl_multi_poll call.

</details>

**C implementation:** [multi.c:1676](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmulti.c&lang=en#line-1676)

Source: [multi.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-191) · [LMX adapter: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3316) · [multi.h:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-198) · [LMX adapter: net.lm2:3316](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3316)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_multi_wakeup](https://curl.se/libcurl/c/curl_multi_wakeup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b6cb9c4558a62f17"></a>
## `curl_mvaprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_mvaprintf ( const char * format , va_list args ) CURL_TEMP_PRINTF ( 1 , 0 )
```

**Native result:** `char *`.

**Call shape [`curl_mvaprintf`](../net.lm2#L2447):**

```lm2
net\curl\curl_mvaprintf(input_format input_args)
```

**C implementation:** [mprintf.c:1395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1395)

Source: [mprintf.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-76) · [LMX adapter: net.lm2:2440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2440)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvaprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_2c55277186ea4d38"></a>
## `curl_mvfprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `@FILE` | C file stream used by the operation. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_mvfprintf ( FILE * fd , const char * format , va_list args ) CURL_TEMP_PRINTF ( 2 , 0 )
```

**Native result:** `int`.

**Call shape [`curl_mvfprintf`](../net.lm2#L2951):**

```lm2
net\curl\curl_mvfprintf(input_fd input_format input_args)
```

**C implementation:** [mprintf.c:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1476)

Source: [mprintf.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-67) · [LMX adapter: net.lm2:2942](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2942)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvfprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b47b652328fdee2b"></a>
## `curl_mvprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_mvprintf ( const char * format , va_list args ) CURL_TEMP_PRINTF ( 1 , 0 )
```

**Native result:** `int`.

**Call shape [`curl_mvprintf`](../net.lm2#L2436):**

```lm2
net\curl\curl_mvprintf(input_format input_args)
```

**C implementation:** [mprintf.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1515)

Source: [mprintf.h:65](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-65) · [LMX adapter: net.lm2:2429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2429)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d2cc9e88a0d69e8e"></a>
## `curl_mvsnprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | Destination for the formatted output text. † |
| `maxlength` | `size_t` | Maximum destination-buffer size in bytes, including the terminating NUL. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_mvsnprintf ( char * buffer , size_t maxlength , const char * format , va_list args ) CURL_TEMP_PRINTF ( 3 , 0 )
```

**Native result:** `int`.

**Call shape [`curl_mvsnprintf`](../net.lm2#L2997):**

```lm2
net\curl\curl_mvsnprintf(input_buffer input_maxlength input_format input_args)
```

**C implementation:** [mprintf.c:1247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1247)

Source: [mprintf.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-71) · [LMX adapter: net.lm2:2986](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2986)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvsnprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_57feed99c313c3b5"></a>
## `curl_mvsprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | Destination for the formatted output text. † |
| `format` | `const: @char` | Format string describing the conversion of values to or from text. † |
| `args` | `va_list` | Native variable-argument list used by this operation. † |

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_mvsprintf ( char * buffer , const char * format , va_list args ) CURL_TEMP_PRINTF ( 2 , 0 )
```

**Native result:** `int`.

**Call shape [`curl_mvsprintf`](../net.lm2#L2981):**

```lm2
net\curl\curl_mvsprintf(input_buffer input_format input_args)
```

**C implementation:** [mprintf.c:1508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fmprintf.c&lang=en#line-1508)

Source: [mprintf.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmprintf.h&lang=en#line-69) · [LMX adapter: net.lm2:2972](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2972)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_mvsprintf](https://curl.se/libcurl/c/curl_mprintf.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_3f88402d7ade763e"></a>
## `curl_pushheader_byname`

push header access function. Only to be used from within the push callback

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `@struct_curl_pushheaders` | HTTP/2 server-push header collection supplied to the push callback. † |
| `name` | `const: @char` | Header field name to retrieve from the pushed request. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_pushheader_byname ( struct curl_pushheaders * h , const char * name )
```

**Native result:** `char *`.

**Call shape [`curl_pushheader_byname`](../net.lm2#L3159):**

```lm2
net\curl\curl_pushheader_byname(input_h input_name)
```

**C implementation — source variants:** [http2.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-696) · [http2.c:3009](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-3009)

Source: [http2.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-693) · [multi.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-513) · [LMX adapter: net.lm2:3151](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_pushheader_byname](https://curl.se/libcurl/c/curl_pushheader_byname.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_51bbd504ea7aa380"></a>
## `curl_pushheader_bynum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `@struct_curl_pushheaders` | HTTP/2 server-push header collection supplied to the push callback. † |
| `num` | `size_t` | Zero-based index of the pushed request header to retrieve. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_pushheader_bynum ( struct curl_pushheaders * h , size_t num )
```

**Native result:** `char *`.

**Call shape [`curl_pushheader_bynum`](../net.lm2#L3171):**

```lm2
net\curl\curl_pushheader_bynum(input_h input_num)
```

<a id="worked-capi_51bbd504ea7aa380"></a>
**LMX example · `curl_pushheader_bynum`**

Save the address returned by `curl_pushheader_bynum` and check it before accessing the data.

```lm2
@char: address := net\curl\curl_pushheader_bynum(h num)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation — source variants:** [http2.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-680) · [http2.c:3002](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fhttp2.c&lang=en#line-3002)

Source: [multi.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fmulti.h&lang=en#line-511) · [LMX adapter: net.lm2:3164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_pushheader_bynum](https://curl.se/libcurl/c/curl_pushheader_bynum.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_688125b227f6fc79"></a>
## `curl_share_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sh` | `@CURLSH` | Share handle controlling which caches/state are shared by participating easy handles and their locking callbacks. † |

**LMX result type:** `CURLSHcode`.

```c
CURL_EXTERN CURLSHcode curl_share_cleanup ( CURLSH * sh )
```

**Native result:** `CURLSHcode`.

**Call shape [`curl_share_cleanup`](../net.lm2#L3352):**

```lm2
net\curl\curl_share_cleanup(input_sh)
```

**C implementation:** [curl_share.c:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-359)

Source: [curl.h:3111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3111) · [LMX adapter: net.lm2:3346](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_cleanup](https://curl.se/libcurl/c/curl_share_cleanup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d160282d49209f43"></a>
## `curl_share_init`

### Arguments

No arguments.

**LMX result type:** `@CURLSH`.

```c
CURL_EXTERN CURLSH * curl_share_init ( void )
```

**Native result:** `CURLSH *`.

**Call shape [`curl_share_init`](../net.lm2#L3213):**

```lm2
net\curl\curl_share_init()
```

**C implementation:** [curl_share.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-71)

Source: [curl.h:3109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3109) · [LMX adapter: net.lm2:3208](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_init](https://curl.se/libcurl/c/curl_share_init.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_81698f100422a8a8"></a>
## `curl_share_setopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sh` | `@CURLSH` | Share handle controlling which caches/state are shared by participating easy handles and their locking callbacks. † |
| `option` | `CURLSHoption` | Typed option identifier selecting the handle setting and the required value contract. † |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `CURLSHcode`.

```c
CURL_EXTERN CURLSHcode curl_share_setopt ( CURLSH * sh , CURLSHoption option , ... )
```

**Native result:** `CURLSHcode`.

**Call form `curl_share_setopt`:** variadic arguments require a finite typed specialization

**C implementation:** [curl_share.c:194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fcurl_share.c&lang=en#line-194)

Source: [curl.h:3110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3110) · [LMX description: base_curl.lmx:294](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_curl.lmx&lang=en#line-294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_setopt](https://curl.se/libcurl/c/curl_share_setopt.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_1696662a194137b0"></a>
## `curl_share_strerror`

NAME curl_share_strerror()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `CURLSHcode` | Error/status code in this curl API family whose human-readable explanation is requested. † |

**LMX result type:** `const: @char`.

```c
CURL_EXTERN const char * curl_share_strerror ( CURLSHcode error )
```

**Native result:** `const char *`.

**Call shape [`curl_share_strerror`](../net.lm2#L2004):**

```lm2
net\curl\curl_share_strerror(input_error)
```

<a id="worked-capi_1696662a194137b0"></a>
**LMX example · `curl_share_strerror`**

Save the address returned by `curl_share_strerror` and check it before accessing the data.

```lm2
const: @char: address := net\curl\curl_share_strerror(givenError)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

The curl_share_strerror function may be used to turn a CURLSHcode value
into the equivalent human readable error string. This is useful
for printing meaningful error messages.

</details>

**C implementation:** [strerror.c:385](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-385)

Source: [curl.h:3262](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3262) · [LMX adapter: net.lm2:1998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1998) · [curl.h:3271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3271) · [LMX adapter: net.lm2:1998](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1998)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_share_strerror](https://curl.se/libcurl/c/curl_share_strerror.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_77ed6ee7f7815598"></a>
## `curl_slist_append`

NAME curl_slist_append()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@struct_curl_slist` | Linked list of strings used by libcurl. † |
| `data` | `const: @char` | NUL-terminated text to copy into the new string-list entry. † |

**LMX result type:** `@struct_curl_slist`.

```c
CURL_EXTERN struct curl_slist * curl_slist_append ( struct curl_slist * list , const char * data )
```

**Native result:** `struct curl_slist *`.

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

Provide a local HTTP server or replace the localhost address in the source. Example license — curl; COPYING retained.

**Call shape [`curl_slist_append`](../net.lm2#L3184):**

```lm2
net\curl\curl_slist_append(input_list input_data)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Appends a string to a linked list. If no list exists, it is created first.
Returns the new list, after appending.

curl_slist_append() appends a string to the linked list. It always returns
the address of the first record, so that you can use this function as an
initialization function as well as an append function. If you find this
bothersome, then create a separate _init function and call it
appropriately from within the program.

</details>

**C implementation:** [slist.c:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-85)

Source: [slist.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-78) · [curl.h:2870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2870) · [LMX adapter: net.lm2:3176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3176) · [curl.h:2878](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2878) · [LMX adapter: net.lm2:3176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3176) · [httpcustomheader.c:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttpcustomheader.c&lang=en#line-45)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_slist_append](https://curl.se/libcurl/c/curl_slist_append.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_92dbb5fb8e17cde2"></a>
## `curl_slist_free_all`

NAME curl_slist_free_all()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@struct_curl_slist` | Linked list of strings used by libcurl. † |

```c
CURL_EXTERN void curl_slist_free_all ( struct curl_slist * list )
```

**Native result:** `void`.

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

Provide a local HTTP server or replace the localhost address in the source. Example license — curl; COPYING retained.

**Call shape [`curl_slist_free_all`](../net.lm2#L3417):**

```lm2
net\curl\curl_slist_free_all(input_list)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

free a previously built curl_slist.

be nice and clean up resources

</details>

**C implementation:** [slist.c:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-124)

Source: [slist.c:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fslist.c&lang=en#line-123) · [curl.h:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2881) · [LMX adapter: net.lm2:3412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3412) · [curl.h:2888](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2888) · [LMX adapter: net.lm2:3412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3412) · [httpcustomheader.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fhttpcustomheader.c&lang=en#line-73)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_slist_free_all](https://curl.se/libcurl/c/curl_slist_free_all.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_24a6fc47304e058f"></a>
## `curl_strequal`

curl_strequal() and curl_strnequal() are subject for removal in a future release

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @char` | One of the two input strings compared without regard to case. † |
| `s2` | `const: @char` | One of the two input strings compared without regard to case. † |

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_strequal ( const char * s1 , const char * s2 )
```

**Native result:** `int`.

**Call shape [`curl_strequal`](../net.lm2#L2171):**

```lm2
net\curl\curl_strequal(input_s1 input_s2)
```

<details>
<summary>Details from the library documentation</summary>

--- public function ---

</details>

**C implementation:** [strequal.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-76)

Source: [strequal.c:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-75) · [curl.h:2451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2451) · [LMX adapter: net.lm2:2163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2163) · [curl.h:2453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2453) · [LMX adapter: net.lm2:2163](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2163)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_strequal](https://curl.se/libcurl/c/curl_strequal.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_fbbdc53a0aa06eeb"></a>
## `curl_strnequal`

--- public function ---

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `const: @char` | One of the two input strings compared without regard to case. † |
| `s2` | `const: @char` | One of the two input strings compared without regard to case. † |
| `n` | `size_t` | Maximum number of string bytes to compare. † |

**LMX result type:** `int`.

```c
CURL_EXTERN int curl_strnequal ( const char * s1 , const char * s2 , size_t n )
```

**Native result:** `int`.

**Call shape [`curl_strnequal`](../net.lm2#L2390):**

```lm2
net\curl\curl_strnequal(input_s1 input_s2 input_n)
```

**C implementation:** [strequal.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-87)

Source: [strequal.c:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrequal.c&lang=en#line-86) · [curl.h:2454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2454) · [LMX adapter: net.lm2:2380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2380)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_strnequal](https://curl.se/libcurl/c/curl_strnequal.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_9c8f34182d0750e1"></a>
## `curl_unescape`

the previous version

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string` | `const: @char` | Character data processed by this text operation. † |
| `length` | `int` | Number of input bytes to percent-encode/decode; zero requests a NUL-terminated input string. † |

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_unescape ( const char * string , int length )
```

**Native result:** `char *`.

**Call shape [`curl_unescape`](../net.lm2#L2410):**

```lm2
net\curl\curl_unescape(input_string input_length)
```

<details>
<summary>Details from the library documentation</summary>

for ABI-compatibility with previous versions

</details>

**C implementation:** [escape.c:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-42)

Source: [escape.c:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fescape.c&lang=en#line-41) · [curl.h:2752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2752) · [LMX adapter: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2395) · [curl.h:2753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2753) · [LMX adapter: net.lm2:2395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_unescape](https://curl.se/libcurl/c/curl_unescape.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_c6d8a63c6aafabe5"></a>
## `curl_url`

curl_url() creates a new CURLU handle and returns a pointer to it. Must be freed with curl_url_cleanup().

### Arguments

No arguments.

**LMX result type:** `@CURLU`.

```c
CURL_EXTERN CURLU * curl_url ( void )
```

**Native result:** `CURLU *`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_url`](../net.lm2#L3222):**

```lm2
net\curl\curl_url()
```

**C implementation:** [urlapi.c:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1412)

Source: [urlapi.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-110) · [LMX adapter: net.lm2:3216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3216) · [urlapi.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-114) · [LMX adapter: net.lm2:3216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3216) · [urlapi.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=en#line-46)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url](https://curl.se/libcurl/c/curl_url.html) · [Repository: curl](https://github.com/curl/curl)

<a id="scenario-more_systems_curl_url_parts"></a>
**Change a URL path with correct escaping**

Parse a URL containing a/../b, then replace its path with “/red blue”. curl stores URL components separately and escapes the space when setting the path.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/base_curl.lm2"

MoreSystemsCurlUrlParts:
    return: int
    run:
        @net\curl\CURLU: url := net\curl\curl_url()
        Standard\assert(url != 0)
        Standard\assert(net\curl\curl_url_set(url CurlNative\CURLUPART_URL() "https://example.test/a/../b" 0) = CurlNative\CURLUE_OK())
        @char: text := 0
        Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_PATH() @text 0) = CurlNative\CURLUE_OK() && Standard\strcmp(text "/b") = 0)
        net\curl\curl_free(text)
        Standard\assert(net\curl\curl_url_set(url CurlNative\CURLUPART_PATH() "/red blue" CurlNative\CURLU_URLENCODE()) = CurlNative\CURLUE_OK())
        Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_URL() @text 0) = CurlNative\CURLUE_OK())
        Standard\assert(Standard\strcmp(text "https://example.test/red%20blue") = 0)
        net\curl\curl_free(text)
        Standard\assert(net\curl\curl_url_get(url CurlNative\CURLUPART_PATH() @text CurlNative\CURLU_URLDECODE()) = CurlNative\CURLUE_OK())
        Standard\assert(Standard\strcmp(text "/red blue") = 0)
        net\curl\curl_free(text)
        net\curl\curl_url_cleanup(url)
        Standard\puts("URL = https://example.test/red%20blue")
        return: 0
```

The initial path normalizes to /b. The full URL becomes https://example.test/red%20blue, while requesting a decoded path returns “/red blue”.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_curl_url_parts.lm3&lang=en&ref=main#line-1)


<a id="method-capi_4c6a748e9b425ef1"></a>
## `curl_url_cleanup`

curl_url_cleanup() frees the CURLU handle and related resources used for the URL parsing. It does not free strings previously returned with the URL API.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u` | `@CURLU` | Parsed URL object with separately stored scheme, authority, path, query and fragment components. † |

```c
CURL_EXTERN void curl_url_cleanup ( CURLU * u )
```

**Native result:** `void`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_url_cleanup`](../net.lm2#L3363):**

```lm2
net\curl\curl_url_cleanup(input_u)
```

**C implementation:** [urlapi.c:1417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1417)

Source: [urlapi.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-116) · [LMX adapter: net.lm2:3357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3357) · [urlapi.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-121) · [LMX adapter: net.lm2:3357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3357) · [urlapi.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=en#line-73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_cleanup](https://curl.se/libcurl/c/curl_url_cleanup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_d77164632747734a"></a>
## `curl_url_dup`

curl_url_dup() duplicates a CURLU handle and returns a new copy. The new handle must also be freed with curl_url_cleanup().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `const: @CURLU` | Parsed URL object with separately stored scheme, authority, path, query and fragment components. † |

**LMX result type:** `@CURLU`.

```c
CURL_EXTERN CURLU * curl_url_dup ( const CURLU * in )
```

**Native result:** `CURLU *`.

**Call shape [`curl_url_dup`](../net.lm2#L3376):**

```lm2
net\curl\curl_url_dup(input_in)
```

**C implementation:** [urlapi.c:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1434)

Source: [urlapi.h:123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-123) · [LMX adapter: net.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3368) · [urlapi.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-127) · [LMX adapter: net.lm2:3368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_dup](https://curl.se/libcurl/c/curl_url_dup.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_9361f87c1683fde4"></a>
## `curl_url_get`

curl_url_get() extracts a specific part of the URL from a CURLU handle. Returns error code. The returned pointer MUST be freed with curl_free() afterwards.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u` | `const: @CURLU` | Parsed URL object with separately stored scheme, authority, path, query and fragment components. † |
| `what` | `CURLUPart` | URL component selector, such as the whole URL, scheme, host, path or query. † |
| `part` | `@@char` | Receives the selected URL component as an allocated string. † |
| `flags` | `uint` | URL API flags controlling parsing, encoding and component formatting for this operation. † |

**LMX result type:** `CURLUcode`.

```c
CURL_EXTERN CURLUcode curl_url_get ( const CURLU * u , CURLUPart what , char * * part , unsigned int flags )
```

**Native result:** `CURLUcode`.

**Call shape [`curl_url_get`](../net.lm2#L3016):**

```lm2
net\curl\curl_url_get(input_u input_what input_part input_flags)
```

**C implementation:** [urlapi.c:1682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-1682)

Source: [urlapi.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-129) · [LMX adapter: net.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3002) · [urlapi.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-134) · [LMX adapter: net.lm2:3002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3002)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_get](https://curl.se/libcurl/c/curl_url_get.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_f5e5d0ca05df4fe6"></a>
## `curl_url_set`

curl_url_set() sets a specific part of the URL in a CURLU handle. Returns error code. The passed in string is copied. Passing a NULL instead of a part string, clears that part.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `u` | `@CURLU` | Parsed URL object with separately stored scheme, authority, path, query and fragment components. † |
| `what` | `CURLUPart` | URL component selector, such as the whole URL, scheme, host, path or query. † |
| `part` | `const: @char` | New textual value of the selected URL component. † |
| `flags` | `uint` | URL API flags controlling parsing, encoding and component formatting for this operation. † |

**LMX result type:** `CURLUcode`.

```c
CURL_EXTERN CURLUcode curl_url_set ( CURLU * u , CURLUPart what , const char * part , unsigned int flags )
```

**Native result:** `CURLUcode`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_url_set`](../net.lm2#L2724):**

```lm2
net\curl\curl_url_set(input_u input_what input_part input_flags)
```

**C implementation:** [urlapi.c:2090](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Furlapi.c&lang=en#line-2090)

Source: [urlapi.h:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-137) · [LMX adapter: net.lm2:2711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2711) · [urlapi.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-142) · [LMX adapter: net.lm2:2711](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2711) · [urlapi.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=en#line-47)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_set](https://curl.se/libcurl/c/curl_url_set.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_f8fddac1b197a527"></a>
## `curl_url_strerror`

curl_url_strerror() turns a CURLUcode value into the equivalent human readable error string. This is useful for printing meaningful error messages.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `error` | `CURLUcode` | Error/status code in this curl API family whose human-readable explanation is requested. † |

**LMX result type:** `const: @char`.

```c
CURL_EXTERN const char * curl_url_strerror ( CURLUcode error )
```

**Native result:** `const char *`.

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

The source specifies the server URL. HTTPS needs a trusted certificate bundle. Example license — curl; COPYING retained.

**Call shape [`curl_url_strerror`](../net.lm2#L2056):**

```lm2
net\curl\curl_url_strerror(input_error)
```

**C implementation:** [strerror.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fstrerror.c&lang=en#line-420)

Source: [urlapi.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-145) · [LMX adapter: net.lm2:2049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2049) · [urlapi.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Furlapi.h&lang=en#line-150) · [LMX adapter: net.lm2:2049](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2049) · [urlapi.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Furlapi.c&lang=en#line-51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: HTTP](https://en.wikipedia.org/wiki/HTTP) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_url_strerror](https://curl.se/libcurl/c/curl_url_strerror.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_73b66e32017748d9"></a>
## `curl_version`

NAME curl_version()

### Arguments

No arguments.

**LMX result type:** `@char`.

```c
CURL_EXTERN char * curl_version ( void )
```

**Native result:** `char *`.

**Call shape [`curl_version`](../net.lm2#L3231):**

```lm2
net\curl\curl_version()
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Returns a static ASCII string of the libcurl version.

curl_version() returns a pointer to a static buffer.

It is implemented to work multi-threaded by making sure repeated invokes
generate the exact same string and never write any temporary data like
zeros in the data.

</details>

**C implementation:** [version.c:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-140)

Source: [version.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-130) · [curl.h:2710](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2710) · [LMX adapter: net.lm2:3225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3225) · [curl.h:2717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-2717) · [LMX adapter: net.lm2:3225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_version](https://curl.se/libcurl/c/curl_version.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_8de366afb6fc7876"></a>
## `curl_version_info`

NAME curl_version_info()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `stamp` | `CURLversion` | Version-info structure generation understood by the caller. † |

**LMX result type:** `@curl_version_info_data`.

```c
CURL_EXTERN curl_version_info_data * curl_version_info ( CURLversion stamp )
```

**Native result:** `curl_version_info_data *`.

**Call shape [`curl_version_info`](../net.lm2#L2128):**

```lm2
net\curl\curl_version_info(input_stamp)
```

<a id="worked-capi_8de366afb6fc7876"></a>
**LMX example · `curl_version_info`**

Save the address returned by `curl_version_info` and check it before accessing the data.

```lm2
@net\curl\curl_version_info_data: address := net\curl\curl_version_info(stamp)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

This function returns a pointer to a static copy of the version info
struct. See above.

</details>

**C implementation:** [version.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fversion.c&lang=en#line-574)

Source: [curl.h:3241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3241) · [LMX adapter: net.lm2:2122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2122) · [curl.h:3249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fcurl.h&lang=en#line-3249) · [LMX adapter: net.lm2:2122](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2122)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_version_info](https://curl.se/libcurl/c/curl_version_info.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_c968663621a573d8"></a>
## `curl_ws_meta`

bits for the CURLOPT_WS_OPTIONS bitmask:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |

**LMX result type:** `const: @struct_curl_ws_frame`.

```c
CURL_EXTERN const struct curl_ws_frame * curl_ws_meta ( CURL * curl )
```

**Native result:** `const struct curl_ws_frame *`.

**Call shape [`curl_ws_meta`](../net.lm2#L3286):**

```lm2
net\curl\curl_ws_meta(input_curl)
```

<a id="worked-capi_c968663621a573d8"></a>
**LMX example · `curl_ws_meta`**

Save the address returned by `curl_ws_meta` and check it before accessing the data.

```lm2
const: @net\curl\struct_curl_ws_frame: address := net\curl\curl_ws_meta(curl)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation — source variants:** [ws.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1948) · [ws.c:2060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2060)

Source: [websockets.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-88) · [LMX adapter: net.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3280) · [websockets.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-92) · [LMX adapter: net.lm2:3280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-3280)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_meta](https://curl.se/libcurl/c/curl_ws_meta.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_7269e28ba48a2bf5"></a>
## `curl_ws_recv`

NAME curl_ws_recv()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `buffer` | `@` | Destination byte buffer for received connection data. † |
| `buflen` | `size_t` | Capacity of the receive buffer in bytes. † |
| `recv` | `@size_t` | Receives the number of bytes actually read into the buffer. † |
| `metap` | `const: @@struct_curl_ws_frame` | Receives WebSocket frame metadata: type flags, data offset, remaining bytes and current chunk length. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_ws_recv ( CURL * curl , void * buffer , size_t buflen , size_t * recv , const struct curl_ws_frame * * metap )
```

**Native result:** `CURLcode`.

**Call shape [`curl_ws_recv`](../net.lm2#L2888):**

```lm2
net\curl\curl_ws_recv(input_curl input_buffer input_buflen input_recv input_metap)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Receives data from the websocket connection. Use after successful
curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

</details>

**C implementation — source variants:** [ws.c:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1596) · [ws.c:2034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2034)

Source: [websockets.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-47) · [LMX adapter: net.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2873) · [websockets.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-55) · [LMX adapter: net.lm2:2873](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2873)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_recv](https://curl.se/libcurl/c/curl_ws_recv.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_bf206ba5de51853b"></a>
## `curl_ws_send`

NAME curl_ws_send()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `buffer_arg` | `const: @` | Source bytes to send over the established connection. † |
| `buflen` | `size_t` | Number of source bytes offered in this send call. † |
| `sent` | `@size_t` | Receives the number of source bytes actually accepted for sending. † |
| `fragsize` | `curl_off_t` | Full frame payload size for a frame sent in partial calls using CURLWS_OFFSET. † |
| `flags` | `uint` | WebSocket frame flags selecting text/binary, continuation or control-frame behaviour. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_ws_send ( CURL * curl , const void * buffer_arg , size_t buflen , size_t * sent , curl_off_t fragsize , unsigned int flags )
```

**Native result:** `CURLcode`.

**Call shape [`curl_ws_send`](../net.lm2#L2838):**

```lm2
net\curl\curl_ws_send(input_curl input_buffer_arg input_buflen input_sent input_fragsize input_flags)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Sends data over the websocket connection. Use after successful
curl_easy_perform() with CURLOPT_CONNECT_ONLY option.

</details>

**C implementation — source variants:** [ws.c:1855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1855) · [ws.c:2046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2046)

Source: [websockets.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-62) · [LMX adapter: net.lm2:2822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2822) · [websockets.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-70) · [LMX adapter: net.lm2:2822](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2822)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_send](https://curl.se/libcurl/c/curl_ws_send.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_9583a41df0c18242"></a>
## `curl_ws_start_frame`

NAME curl_ws_start_frame()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `curl` | `@CURL` | libcurl easy handle describing one transfer and its options. † |
| `flags` | `uint` | WebSocket frame flags selecting text/binary, continuation or control-frame behaviour. † |
| `frame_len` | `curl_off_t` | Payload length in bytes advertised in the new WebSocket frame header. † |

**LMX result type:** `CURLcode`.

```c
CURL_EXTERN CURLcode curl_ws_start_frame ( CURL * curl , unsigned int flags , curl_off_t frame_len )
```

**Native result:** `CURLcode`.

**Call shape [`curl_ws_start_frame`](../net.lm2#L2919):**

```lm2
net\curl\curl_ws_start_frame(input_curl input_flags input_frame_len)
```

<details>
<summary>Details from the library documentation</summary>

DESCRIPTION

Buffers a websocket frame header with the given flags and length.
Errors when a previous frame is not complete, e.g. not all its
payload has been added.

</details>

**C implementation — source variants:** [ws.c:1963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-1963) · [ws.c:2066](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Flib%2Fws.c&lang=en#line-2066)

Source: [websockets.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-75) · [LMX adapter: net.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2909) · [websockets.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fwebsockets.h&lang=en#line-84) · [LMX adapter: net.lm2:2909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2909)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Documentation: curl_ws_start_frame](https://curl.se/libcurl/c/curl_ws_start_frame.html) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_0163eb10f6af60f4"></a>
## `fread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `@` | Destination for elements read from the input FILE stream. † |
| `arg2` | `size_t` | Size of one stream element in bytes. † |
| `arg3` | `size_t` | Number of elements requested for the stream transfer. † |
| `arg4` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `size_t`.

```c
size_t fread ( void * , size_t , size_t , FILE * )
```

**Native result:** `size_t`.

**Call shape [`fread`](../net.lm2#L2967):**

```lm2
net\curl\fread(input_arg1 input_arg2 input_arg3 input_arg4)
```

Source: [stdcheaders.h:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-29) · [LMX adapter: net.lm2:2956](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2956)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_91398fd9669fc0ef"></a>
## `fwrite`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @` | Source elements to write to the output FILE stream. † |
| `arg2` | `size_t` | Size of one stream element in bytes. † |
| `arg3` | `size_t` | Number of elements requested for the stream transfer. † |
| `arg4` | `@FILE` | C file stream used by the operation. † |

**LMX result type:** `size_t`.

```c
size_t fwrite ( const void * , size_t , size_t , FILE * )
```

**Native result:** `size_t`.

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

Use an SSH/SFTP server, an account and an SSH agent holding a key supported by libssh2. Example license — curl; COPYING retained.

**Call shape [`fwrite`](../net.lm2#L2463):**

```lm2
net\curl\fwrite(input_arg1 input_arg2 input_arg3 input_arg4)
```

Source: [stdcheaders.h:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-30) · [LMX adapter: net.lm2:2452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2452) · [sftpget.c:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fcurl%2Fdocs%2Fexamples%2Fsftpget.c&lang=en#line-62)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_1899621977d001ce"></a>
## `strcasecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | One of the two input strings compared without regard to case. † |
| `arg2` | `const: @char` | One of the two input strings compared without regard to case. † |

**LMX result type:** `int`.

```c
int strcasecmp ( const char * , const char * )
```

**Native result:** `int`.

**Call shape [`strcasecmp`](../net.lm2#L2140):**

```lm2
net\curl\strcasecmp(input_arg1 input_arg2)
```

Source: [stdcheaders.h:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-32) · [LMX adapter: net.lm2:2133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)


<a id="method-capi_b62ca0d2b02e9f8c"></a>
## `strncasecmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg1` | `const: @char` | One of the two input strings compared without regard to case. † |
| `arg2` | `const: @char` | One of the two input strings compared without regard to case. † |
| `arg3` | `size_t` | Maximum number of string bytes to compare. † |

**LMX result type:** `int`.

```c
int strncasecmp ( const char * , const char * , size_t )
```

**Native result:** `int`.

**Call shape [`strncasecmp`](../net.lm2#L2376):**

```lm2
net\curl\strncasecmp(input_arg1 input_arg2 input_arg3)
```

Source: [stdcheaders.h:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcurl%2Finclude%2Fcurl%2Fstdcheaders.h&lang=en#line-33) · [LMX adapter: net.lm2:2367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-2367)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: CURL](https://en.wikipedia.org/wiki/CURL) · [Repository: curl](https://github.com/curl/curl)
