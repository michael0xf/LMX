# platform_extra:apr_util — method reference

Pinned source version: `1.6.6`. License: Apache-2.0; bundled permissive notices retained.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a9549b41b334e9a4"></a>
## `apr_base64_decode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plain_dst` | `@char` | The destination string for the plain text |
| `coded_src` | `const_char_ptr` | The encoded string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )
```

Decode a string to plain text

**Result:** the length of the plain text string

**Call shape [`apr_base64_decode`](../document.lm2#L583):**

```lm2
document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_base64.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-145)

Source: [apr_base64.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L91) · [apr_base64.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L97)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_998d539a33ca6761"></a>
## `apr_base64_decode_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plain_dst` | `@uchar` | The destination string for the plain text |
| `coded_src` | `const_char_ptr` | The encoded string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )
```

Decode an EBCDIC string to plain text

**Result:** the length of the plain text string

**Call shape [`apr_base64_decode_binary`](../document.lm2#L629):**

```lm2
document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_base64.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-165)

Source: [apr_base64.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L99) · [apr_base64.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L105)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_00006c3595fd9839"></a>
## `apr_base64_decode_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coded_src` | `const_char_ptr` | The encoded string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )
```

Determine the maximum buffer length required to decode the plain text string given the encoded string.

**Result:** the maximum required buffer length for the plain text string

**Call shape [`apr_base64_decode_len`](../document.lm2#L557):**

```lm2
document\binary\apr_util\base64_decode_len(input_coded_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_base64.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-132)

Source: [apr_base64.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L83) · [apr_base64.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L89)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_becddb92e2c387dc"></a>
## `apr_base64_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coded_dst` | `@char` | The destination string for the encoded string. |
| `plain_src` | `const_char_ptr` | The original string in plain text |
| `len_plain_src` | `int` | The length of the plain text string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )
```

Encode a text string using base64encoding.

**Result:** the length of the encoded string

**Call shape [`apr_base64_encode`](../document.lm2#L599):**

```lm2
document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_base64.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-216)

Source: [apr_base64.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L62) · [apr_base64.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L69)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbd6edc84e2fb2f8"></a>
## `apr_base64_encode_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coded_dst` | `@char` | The destination string for the encoded string. |
| `plain_src` | `const_uchar_ptr` | The original string in plain text |
| `len_plain_src` | `int` | The length of the plain text string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )
```

Encode an EBCDIC string using base64encoding.

**Result:** the length of the encoded string

**Call shape [`apr_base64_encode_binary`](../document.lm2#L615):**

```lm2
document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_base64.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-257)

Source: [apr_base64.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L72) · [apr_base64.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L79)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4995926417c4fdcd"></a>
## `apr_base64_encode_len`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `int` | the length of an unencoded string. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_len ( int len )
```

Given the length of an un-encoded string, get the length of the encoded string.

**Result:** the length of the string after it is encoded, including the
trailing \0

**Call shape [`apr_base64_encode_len`](../document.lm2#L569):**

```lm2
document\binary\apr_util\base64_encode_len(input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_base64.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-209)

Source: [apr_base64.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L53) · [apr_base64.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_base64.h#L60)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5046a88d088390b0"></a>
## `apr_bcrypt_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pw` | `const_char_ptr` | Password text from which the bcrypt password hash is generated. † |
| `count` | `uint` | The cost of the encoding, possible values are 4 to 31 |
| `salt` | `const_uchar_ptr` | Pointer to binary data to be used as salt for the encoding |
| `salt_len` | `apr_size_t` | The size of the salt data (must be >= 16) |
| `out` | `@char` | The string to store the encoded password in |
| `out_len` | `apr_size_t` | The size of the result buffer (must be >= 61) |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bcrypt_encode ( const char * pw , unsigned int count , const unsigned char * salt , apr_size_t salt_len , char * out , apr_size_t out_len )
```

Encode a password using the bcrypt algorithm

**Native result:** `apr_status_t`.

**Call shape [`apr_bcrypt_encode`](../hash.lm2#L154):**

```lm2
hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_passwd.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=en#line-302)

Source: [apr_md5.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L142) · [apr_md5.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_189a4962e07b8dbe"></a>
## `apr_brigade_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The bucket brigade to clean up |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_cleanup ( void * data )
```

empty out an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list. This is similar to apr_brigade_destroy(), except that it does not deregister the brigade's pool cleanup function. Generally, you should use apr_brigade_destroy(). This function can be useful in situations where you have a single brigade that you wish to reuse many times by destroying all of the buckets in the brigade and putting new buckets into it later.

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_cleanup`](../seq.lm2#L1966):**

```lm2
seq\apr_util\brigade_cleanup(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-37)

Source: [apr_buckets.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L670) · [apr_buckets.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L681)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0617cc82c392d856"></a>
## `apr_brigade_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to associate with the brigade.  Data is not allocated out of the pool, but a cleanup is registered. |
| `list` | `@apr_bucket_alloc_t` | The bucket allocator to use |

**LMX result type:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_create ( apr_pool_t * p , apr_bucket_alloc_t * list )
```

Create a new bucket brigade. The bucket brigade is originally empty.

**Result:** The empty bucket brigade

**Call shape [`apr_brigade_create`](../seq.lm2#L1772):**

```lm2
seq\apr_util\brigade_create(input_p input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-56)

Source: [apr_buckets.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L653) · [apr_buckets.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L660)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_447e3fcca0986361"></a>
## `apr_brigade_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to destroy |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_destroy ( apr_bucket_brigade * b )
```

destroy an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list.

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_destroy`](../seq.lm2#L2067):**

```lm2
seq\apr_util\brigade_destroy(input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-50)

Source: [apr_buckets.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L663) · [apr_buckets.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L668)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e491dc485252c07"></a>
## `apr_brigade_flatten`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | The bucket brigade to create the char* from |
| `c` | `@char` | The char* to write into |
| `len` | `@apr_size_t` | The maximum length of the char array. On return, it is the actual length of the char array. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_flatten ( apr_bucket_brigade * bb , char * c , apr_size_t * len )
```

Take a bucket brigade and store the data in a flat char*

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_flatten`](../seq.lm2#L1442):**

```lm2
seq\apr_util\brigade_flatten(input_bb input_c input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-223)

Source: [apr_buckets.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L744) · [apr_buckets.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L751)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1bc42ae65b22cf34"></a>
## `apr_brigade_insert_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | the brigade to insert into |
| `f` | `@apr_file_t` | the file to insert |
| `start` | `apr_off_t` | the offset of the start of the segment |
| `len` | `apr_off_t` | the length of the segment of the file to insert |
| `p` | `@apr_pool_t` | pool from which file buckets are allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_brigade_insert_file ( apr_bucket_brigade * bb , apr_file_t * f , apr_off_t start , apr_off_t len , apr_pool_t * p )
```

Utility function to insert a file (or a segment of a file) onto the end of the brigade. The file is split into multiple buckets if it is larger than the maximum size which can be represented by a single bucket.

**Result:** the last bucket inserted

**Call shape [`apr_brigade_insert_file`](../seq.lm2#L1426):**

```lm2
seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-717)

Source: [apr_buckets.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L914) · [apr_buckets.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L926)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_94d289b68256a79d"></a>
## `apr_brigade_length`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | The brigade to compute the length of |
| `read_all` | `int` | Read unknown-length buckets to force a size |
| `length` | `@apr_off_t` | Returns the length of the brigade (up to the end, or up to a bucket read error), or -1 if the brigade has buckets of indeterminate length and read_all is 0. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_length ( apr_bucket_brigade * bb , int read_all , apr_off_t * length )
```

Return the total length of the brigade.

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_length`](../seq.lm2#L1353):**

```lm2
seq\apr_util\brigade_length(input_bb input_read_all input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-190)

Source: [apr_buckets.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L732) · [apr_buckets.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L740)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef131b778bbf9bd"></a>
## `apr_brigade_partition`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to partition |
| `point` | `apr_off_t` | The offset at which to partition the brigade |
| `after_point` | `@@apr_bucket` | Returns a pointer to the first bucket after the partition |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_partition ( apr_bucket_brigade * b , apr_off_t point , apr_bucket * * after_point )
```

Partition a bucket brigade at a given offset (in bytes from the start of the brigade). This is useful whenever a filter wants to use known ranges of bytes from the brigade; the ranges can even overlap. if APR_INCOMPLETE is returned, `after_point` will be set to the brigade sentinel.

**Result:** APR_SUCCESS on success, APR_INCOMPLETE if the contents of the
brigade were shorter than `point`, or an error code.

**Call shape [`apr_brigade_partition`](../seq.lm2#L1337):**

```lm2
seq\apr_util\brigade_partition(input_b input_point input_after_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-104)

Source: [apr_buckets.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L716) · [apr_buckets.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L728)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4017f4a198db6b8e"></a>
## `apr_brigade_pflatten`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | The bucket brigade to create the char array from |
| `c` | `@@char` | On return, the allocated char array |
| `len` | `@apr_size_t` | On return, the length of the char array. |
| `pool` | `@apr_pool_t` | The pool to allocate the string from. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_pflatten ( apr_bucket_brigade * bb , char * * c , apr_size_t * len , apr_pool_t * pool )
```

Creates a pool-allocated string representing a flat bucket brigade

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_pflatten`](../seq.lm2#L1459):**

```lm2
seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-270)

Source: [apr_buckets.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L755) · [apr_buckets.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L762)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14bed5b213762021"></a>
## `apr_brigade_printf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to write to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `fmt` | `const_char_ptr` | The format of the string to write |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_printf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , ... ) __attribute__ ( ( format ( printf , 4 , 5 ) ) )
```

Evaluate a printf and put the resulting string at the end of the bucket brigade. ... The arguments to fill out the format

**Result:** APR_SUCCESS or error code

**Call form `apr_brigade_printf`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_brigade.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-639)

Source: [apr_buckets.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L883) · [apr_buckets.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L893)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16d79b2ed9bfbb43"></a>
## `apr_brigade_putc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `c` | `const_char` | The character to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_putc ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char c )
```

This function writes a character into a bucket brigade.

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_putc`](../seq.lm2#L1222):**

```lm2
seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-432)

Source: [apr_buckets.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L859) · [apr_buckets.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L867)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29fbe6564f9a7346"></a>
## `apr_brigade_puts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `str` | `const_char_ptr` | The string to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_puts ( apr_bucket_brigade * bb , apr_brigade_flush flush , void * ctx , const char * str )
```

This function writes a string into a bucket brigade.

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_puts`](../seq.lm2#L1240):**

```lm2
seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-619)

Source: [apr_buckets.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L847) · [apr_buckets.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L855)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_930c0b1f076e2e2e"></a>
## `apr_brigade_putstrs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_putstrs ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , ... )
```

This function writes an unspecified number of strings into a bucket brigade. ... The strings to add

**Result:** APR_SUCCESS or error code

**Call form `apr_brigade_putstrs`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_brigade.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-626)

Source: [apr_buckets.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L871) · [apr_buckets.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L879)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b96fa0f5966f6f"></a>
## `apr_brigade_split`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to split |
| `e` | `@apr_bucket` | The first bucket to move |

**LMX result type:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split ( apr_bucket_brigade * b , apr_bucket * e )
```

Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade. Buckets from e to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade.

**Result:** The new brigade

warning: Note that this function always allocates a new brigade
so memory consumption should be carefully considered.

**Call shape [`apr_brigade_split`](../seq.lm2#L1368):**

```lm2
seq\apr_util\brigade_split(input_b input_e)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-98)

Source: [apr_buckets.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L702) · [apr_buckets.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L713)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_295c5b2a8dee77da"></a>
## `apr_brigade_split_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to split |
| `e` | `@apr_bucket` | The first bucket to move |
| `a` | `@apr_bucket_brigade` | The brigade which should be used for the result or NULL if a new brigade should be created. The brigade `a` will be cleared if it is not empty. |

**LMX result type:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split_ex ( apr_bucket_brigade * b , apr_bucket * e , apr_bucket_brigade * a )
```

Move the buckets from the tail end of the existing brigade `b` into the brigade `a.` If `a` is NULL a new brigade is created. Buckets from `e` to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade `a.`

**Result:** The brigade supplied in `a` or a new one if `a` was NULL.

warning: Note that this function allocates a new brigade if `a` is
NULL so memory consumption should be carefully considered.

**Call shape [`apr_brigade_split_ex`](../seq.lm2#L1405):**

```lm2
seq\apr_util\brigade_split_ex(input_b input_e input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-71)

Source: [apr_buckets.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L683) · [apr_buckets.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L698)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_af1b891db5d65d5e"></a>
## `apr_brigade_split_line`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bbOut` | `@apr_bucket_brigade` | The bucket brigade that will have the LF line appended to. |
| `bbIn` | `@apr_bucket_brigade` | The input bucket brigade to search for a LF-line. |
| `block` | `apr_read_type_e` | The blocking mode to be used to split the line. |
| `maxbytes` | `apr_off_t` | The maximum bytes to read.  If this many bytes are seen without a LF, the brigade will contain a partial line. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_split_line ( apr_bucket_brigade * bbOut , apr_bucket_brigade * bbIn , apr_read_type_e block , apr_off_t maxbytes )
```

Split a brigade to represent one LF line.

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_split_line`](../seq.lm2#L1386):**

```lm2
seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-306)

Source: [apr_buckets.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L767) · [apr_buckets.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L775)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3a9458a92a269002"></a>
## `apr_brigade_to_iovec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to create the iovec from |
| `vec` | `@struct_iovec` | The iovec to create |
| `nvec` | `@int` | The number of elements in the iovec. On return, it is the number of iovec elements actually filled out. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_to_iovec ( apr_bucket_brigade * b , struct iovec * vec , int * nvec )
```

Create an iovec of the elements in a bucket_brigade... return number of elements used. This is useful for writing to a file or to the network efficiently.

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_to_iovec`](../seq.lm2#L1476):**

```lm2
seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-364)

Source: [apr_buckets.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L780) · [apr_buckets.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L789)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e6e791eab13941b"></a>
## `apr_brigade_vprintf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to write to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `fmt` | `const_char_ptr` | The format of the string to write |
| `va` | `va_list` | The arguments to fill out the format |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vprintf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , va_list va )
```

Evaluate a printf and put the resulting string at the end of the bucket brigade.

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_vprintf`](../seq.lm2#L1280):**

```lm2
seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-687)

Source: [apr_buckets.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L899) · [apr_buckets.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L909)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c258f019b916cec6"></a>
## `apr_brigade_vputstrs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `va` | `va_list` | A list of strings to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vputstrs ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , va_list va )
```

This function writes a list of strings into a bucket brigade.

**Result:** APR_SUCCESS or error code.

**Call shape [`apr_brigade_vputstrs`](../seq.lm2#L1318):**

```lm2
seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-399)

Source: [apr_buckets.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L792) · [apr_buckets.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L800)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e51269f3b37d21a"></a>
## `apr_brigade_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `str` | `const_char_ptr` | The string to add |
| `nbyte` | `apr_size_t` | The number of bytes to write |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_write ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * str , apr_size_t nbyte )
```

This function writes a string into a bucket brigade.

The apr_brigade_write function attempts to be efficient with the
handling of heap buckets. Regardless of the amount of data stored
inside a heap bucket, heap buckets are a fixed size to promote their
reuse.

If an attempt is made to write a string to a brigade that already
ends with a heap bucket, this function will attempt to pack the
string into the remaining space in the previous heap bucket, before
allocating a new heap bucket.

This function always returns APR_SUCCESS, unless a flush function is
passed, in which case the return value of the flush function will be
returned if used.

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_write`](../seq.lm2#L1260):**

```lm2
seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-439)

Source: [apr_buckets.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L805) · [apr_buckets.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L828)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eb1f1773734938e"></a>
## `apr_brigade_writev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `vec` | `@const_struct_iovec` | The strings to add (address plus length for each) |
| `nvec` | `apr_size_t` | The number of entries in iovec |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_writev ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const struct iovec * vec , apr_size_t nvec )
```

This function writes multiple strings into a bucket brigade.

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_writev`](../seq.lm2#L1300):**

```lm2
seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_brigade.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-498)

Source: [apr_buckets.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L832) · [apr_buckets.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa38629d5d1b489"></a>
## `apr_bucket_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `apr_size_t` | The amount to allocate. |
| `list` | `@apr_bucket_alloc_t` | The allocator from which to allocate the memory. |

**LMX result type:** `@`.

```c
APU_DECLARE_NONSTD ( void * ) apr_bucket_alloc ( apr_size_t size , apr_bucket_alloc_t * list )
```

Allocate memory for use by the buckets.

**Native result:** `void *`.

**Call shape [`apr_bucket_alloc`](../seq.lm2#L1072):**

```lm2
seq\apr_util\bucket_alloc(input_size input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_alloc.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-156)

Source: [apr_buckets.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L978) · [apr_buckets.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L983)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c12bf88b69b8a5"></a>
## `apr_bucket_alloc_aligned_floor`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The allocator from which to the memory would be allocated. |
| `size` | `apr_size_t` | The requested size. |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE_NONSTD ( apr_size_t ) apr_bucket_alloc_aligned_floor ( apr_bucket_alloc_t * list , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.

**Result:** The corresponding aligned/floored size.

**Call shape [`apr_bucket_alloc_aligned_floor`](../seq.lm2#L1151):**

```lm2
seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_alloc.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-125)

Source: [apr_buckets.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L966) · [apr_buckets.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L974)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_495c547084212257"></a>
## `apr_bucket_alloc_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | This pool's underlying apr_allocator_t is used to allocate memory for the bucket allocator.  When the pool is destroyed, the bucket allocator's cleanup routine will free all memory that has been allocated from it. |

**LMX result type:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create ( apr_pool_t * p )
```

Create a bucket allocator. The reason the allocator gets its memory from the pool's apr_allocator_t rather than from the pool itself is because the bucket allocator will free large memory blocks back to the allocator when it's done with them, thereby preventing memory footprint growth that would occur if we allocated from the pool.

**Native result:** `apr_bucket_alloc_t *`.

warning: The allocator must never be used by more than one thread at a time.

**Call shape [`apr_bucket_alloc_create`](../seq.lm2#L2082):**

```lm2
seq\apr_util\bucket_alloc_create(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_alloc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-63)

Source: [apr_buckets.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L935) · [apr_buckets.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L948)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fcd663738e803ff"></a>
## `apr_bucket_alloc_create_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | This apr_allocator_t is used to allocate both the bucket allocator and all memory handed out by the bucket allocator.  The caller is responsible for destroying the bucket allocator and the apr_allocator_t -- no automatic cleanups will happen. |

**LMX result type:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create_ex ( apr_allocator_t * allocator )
```

Create a bucket allocator.

**Native result:** `apr_bucket_alloc_t *`.

warning: The allocator must never be used by more than one thread at a time.

**Call shape [`apr_bucket_alloc_create_ex`](../seq.lm2#L2004):**

```lm2
seq\apr_util\bucket_alloc_create_ex(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_alloc.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-92)

Source: [apr_buckets.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L950) · [apr_buckets.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L958)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cbe29002b4e8233a"></a>
## `apr_bucket_alloc_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The allocator to be destroyed |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_alloc_destroy ( apr_bucket_alloc_t * list )
```

Destroy a bucket allocator.

**Native result:** `void`.

**Call shape [`apr_bucket_alloc_destroy`](../seq.lm2#L2055):**

```lm2
seq\apr_util\bucket_alloc_destroy(input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_alloc.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-112)

Source: [apr_buckets.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L960) · [apr_buckets.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L964)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_465f71e3af48ea5c"></a>
## `apr_bucket_copy_notimpl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@apr_bucket` | The bucket to copy |
| `c` | `@@apr_bucket` | Returns a pointer to the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_copy_notimpl ( apr_bucket * e , apr_bucket * * c )
```

A place holder function that signifies that the copy function was not implemented for this bucket

**Result:** APR_ENOTIMPL

**Call shape [`apr_bucket_copy_notimpl`](../seq.lm2#L1701):**

```lm2
seq\apr_util\bucket_copy_notimpl(input_e input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-37)

Source: [apr_buckets.h:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1152) · [apr_buckets.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c8accfc0286e9c2e"></a>
## `apr_bucket_destroy_noop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The bucket data to destroy |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_destroy_noop ( void * data )
```

A place holder function that signifies that this bucket does not need to do anything special to be destroyed. That's only the case for buckets that either have no data (metadata buckets) or buckets whose data pointer points to something that's not a bucket-type-specific structure, as with simple buckets where data points to a string and pipe buckets where data points directly to the apr_file_t.

**Native result:** `void`.

**Call shape [`apr_bucket_destroy_noop`](../seq.lm2#L1991):**

```lm2
seq\apr_util\bucket_destroy_noop(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-43)

Source: [apr_buckets.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1162) · [apr_buckets.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1171)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b809c9baf30197b2"></a>
## `apr_bucket_eos_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_create ( apr_bucket_alloc_t * list )
```

Create an End of Stream bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_eos_create`](../seq.lm2#L2038):**

```lm2
seq\apr_util\bucket_eos_create(input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_eos.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-37)

Source: [apr_buckets.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1337) · [apr_buckets.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6f00a40ef700cb3"></a>
## `apr_bucket_eos_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into an EOS bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_make ( apr_bucket * b )
```

Make the bucket passed in an EOS bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_eos_make`](../seq.lm2#L2017):**

```lm2
seq\apr_util\bucket_eos_make(input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_eos.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-27)

Source: [apr_buckets.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1345) · [apr_buckets.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1352)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ef445fe02ca12a5"></a>
## `apr_bucket_file_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `@apr_file_t` | The file to put in the bucket |
| `offset` | `apr_off_t` | The offset where the data of interest begins in the file |
| `len` | `apr_size_t` | The amount of data in the file we are interested in |
| `p` | `@apr_pool_t` | The pool into which any needed structures should be created while reading from this file bucket |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_file_create ( apr_file_t * fd , apr_off_t offset , apr_size_t len , apr_pool_t * p , apr_bucket_alloc_t * list )
```

Create a bucket referring to a file. If the file is truncated such that the segment of the file referenced by the bucket no longer exists, an attempt to read from the bucket will fail with APR_EOF. apr_brigade_insert_file() should generally be used to insert files into brigades, since that function can correctly handle large file issues.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_file_create`](../seq.lm2#L1725):**

```lm2
seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_file.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-174)

Source: [apr_buckets.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1537) · [apr_buckets.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1553)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_958f6e27605bd115"></a>
## `apr_bucket_file_enable_mmap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket |
| `enabled` | `int` | Whether memory-mapping should be enabled |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_enable_mmap ( apr_bucket * b , int enabled )
```

Enable or disable memory-mapping for a FILE bucket (default is enabled)

**Result:** APR_SUCCESS normally, or an error code if the operation fails

**Call shape [`apr_bucket_file_enable_mmap`](../seq.lm2#L1552):**

```lm2
seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_file.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-187)

Source: [apr_buckets.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1573) · [apr_buckets.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1579)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8857cc632d12dd5e"></a>
## `apr_bucket_file_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a FILE bucket |
| `fd` | `@apr_file_t` | The file to put in the bucket |
| `offset` | `apr_off_t` | The offset where the data of interest begins in the file |
| `len` | `apr_size_t` | The amount of data in the file we are interested in |
| `p` | `@apr_pool_t` | The pool into which any needed structures should be created while reading from this file bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_file_make ( apr_bucket * b , apr_file_t * fd , apr_off_t offset , apr_size_t len , apr_pool_t * p )
```

Make the bucket passed in a bucket refer to a file

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_file_make`](../seq.lm2#L1607):**

```lm2
seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_file.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-154)

Source: [apr_buckets.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1559) · [apr_buckets.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1569)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58719e0168f97e21"></a>
## `apr_bucket_file_set_buf_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket |
| `size` | `apr_size_t` | Size of the allocated buffers |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_set_buf_size ( apr_bucket * b , apr_size_t size )
```

Set the size of the read buffer allocated by a FILE bucket (default is `APR_BUCKET_BUFF_SIZE`) memory-mapping is disabled only) Relevant/used only when memory-mapping is disabled (@see apr_bucket_file_enable_mmap)

**Result:** APR_SUCCESS normally, or an error code if the operation fails

**Call shape [`apr_bucket_file_set_buf_size`](../seq.lm2#L1191):**

```lm2
seq\apr_util\bucket_file_set_buf_size(input_b input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_file.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-199)

Source: [apr_buckets.h:1582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1582) · [apr_buckets.h:1592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1592)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16b38b973d744f16"></a>
## `apr_bucket_flush_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_create ( apr_bucket_alloc_t * list )
```

Create a flush bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_flush_create`](../seq.lm2#L2046):**

```lm2
seq\apr_util\bucket_flush_create(input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_flush.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-37)

Source: [apr_buckets.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1354) · [apr_buckets.h:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1361)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c852c4c74faf88dd"></a>
## `apr_bucket_flush_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a FLUSH bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_make ( apr_bucket * b )
```

Make the bucket passed in a FLUSH bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_flush_make`](../seq.lm2#L2025):**

```lm2
seq\apr_util\bucket_flush_make(input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_flush.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-27)

Source: [apr_buckets.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1363) · [apr_buckets.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1370)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bd5c5da21d4da640"></a>
## `apr_bucket_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `block` | `@` | The block of memory to be freed. |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_free ( void * block )
```

Free memory previously allocated with apr_bucket_alloc().

**Native result:** `void`.

**Call shape [`apr_bucket_free`](../seq.lm2#L1953):**

```lm2
seq\apr_util\bucket_free(input_block)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_alloc.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-221)

Source: [apr_buckets.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L985) · [apr_buckets.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L989)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bb4b1b2cbd3241ef"></a>
## `apr_bucket_heap_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | The buffer to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the buffer to insert. |
| `free_func` | `apr_bucket_heap_create_free_func_callback` | Function to use to free the data; NULL indicates that the bucket should make a copy of the data |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_create ( const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) , apr_bucket_alloc_t * list )
```

Create a bucket referring to memory on the heap. If the caller asks for the data to be copied, this function always allocates 4K of memory so that more data can be added to the bucket without requiring another allocation. Therefore not all the data may be put into the bucket. If copying is not requested then the bucket takes over responsibility for free()ing the memory.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_heap_create`](../seq.lm2#L1093):**

```lm2
seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_heap.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-76)

Source: [apr_buckets.h:1416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1416) · [apr_buckets.h:1430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1430)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_28aed4ba2b764747"></a>
## `apr_bucket_heap_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a HEAP bucket |
| `buf` | `const_char_ptr` | The buffer to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the buffer to insert. |
| `free_func` | `apr_bucket_heap_make_free_func_callback` | Function to use to free the data; NULL indicates that the bucket should make a copy of the data |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_make ( apr_bucket * b , const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) )
```

Make the bucket passed in a bucket refer to heap data

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_heap_make`](../seq.lm2#L1520):**

```lm2
seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_heap.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-43)

Source: [apr_buckets.h:1434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1434) · [apr_buckets.h:1443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d4bf645cd002b30f"></a>
## `apr_bucket_immortal_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

Create a bucket referring to long-lived data.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_immortal_create`](../seq.lm2#L1109):**

```lm2
seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_simple.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-68)

Source: [apr_buckets.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1372) · [apr_buckets.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1379)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4559eed0add1a882"></a>
## `apr_bucket_immortal_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a IMMORTAL bucket |
| `buf` | `const_char_ptr` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

Make the bucket passed in a bucket refer to long-lived data

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_immortal_make`](../seq.lm2#L1492):**

```lm2
seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_simple.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-56)

Source: [apr_buckets.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1383) · [apr_buckets.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa53ccef35c61dcb"></a>
## `apr_bucket_mmap_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mm` | `@apr_mmap_t` | The mmap to insert into the bucket |
| `start` | `apr_off_t` | The offset of the first byte in the mmap that this bucket refers to |
| `length` | `apr_size_t` | The number of bytes referred to by this bucket |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_mmap_create ( apr_mmap_t * mm , apr_off_t start , apr_size_t length , apr_bucket_alloc_t * list )
```

Create a bucket referring to mmap()ed memory.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_mmap_create`](../seq.lm2#L1757):**

```lm2
seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_mmap.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-90)

Source: [apr_buckets.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1474) · [apr_buckets.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1483)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85dce27e290cab57"></a>
## `apr_bucket_mmap_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a MMAP bucket |
| `mm` | `@apr_mmap_t` | The mmap to insert into the bucket |
| `start` | `apr_off_t` | The offset of the first byte in the mmap that this bucket refers to |
| `length` | `apr_size_t` | The number of bytes referred to by this bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_mmap_make ( apr_bucket * b , apr_mmap_t * mm , apr_off_t start , apr_size_t length )
```

Make the bucket passed in a bucket refer to an MMAP'ed file

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_mmap_make`](../seq.lm2#L1625):**

```lm2
seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_mmap.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-71)

Source: [apr_buckets.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1488) · [apr_buckets.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1497)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c6d57eff7fad9ada"></a>
## `apr_bucket_pipe_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thispipe` | `@apr_file_t` | The pipe to put in the bucket |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_create ( apr_file_t * thispipe , apr_bucket_alloc_t * list )
```

Create a bucket referring to a pipe.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pipe_create`](../seq.lm2#L1739):**

```lm2
seq\apr_util\bucket_pipe_create(input_thispipe input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_pipe.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-101)

Source: [apr_buckets.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1519) · [apr_buckets.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8f805a9c42a84db8"></a>
## `apr_bucket_pipe_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a PIPE bucket |
| `thispipe` | `@apr_file_t` | The pipe to put in the bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_make ( apr_bucket * b , apr_file_t * thispipe )
```

Make the bucket passed in a bucket refer to a pipe

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pipe_make`](../seq.lm2#L1586):**

```lm2
seq\apr_util\bucket_pipe_make(input_b input_thispipe)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_pipe.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-78)

Source: [apr_buckets.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1528) · [apr_buckets.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1534)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5238a5162854a807"></a>
## `apr_bucket_pool_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | The buffer to insert into the bucket |
| `length` | `apr_size_t` | The number of bytes referred to by this bucket |
| `pool` | `@apr_pool_t` | The pool the memory was allocated from |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_create ( const char * buf , apr_size_t length , apr_pool_t * pool , apr_bucket_alloc_t * list )
```

Create a bucket referring to memory allocated from a pool.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pool_create`](../seq.lm2#L1136):**

```lm2
seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_pool.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-122)

Source: [apr_buckets.h:1447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1447) · [apr_buckets.h:1456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1456)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5d399f3896f3f0c7"></a>
## `apr_bucket_pool_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a pool bucket |
| `buf` | `const_char_ptr` | The buffer to insert into the bucket |
| `length` | `apr_size_t` | The number of bytes referred to by this bucket |
| `pool` | `@apr_pool_t` | The pool the memory was allocated from |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_make ( apr_bucket * b , const char * buf , apr_size_t length , apr_pool_t * pool )
```

Make the bucket passed in a bucket refer to pool data

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pool_make`](../seq.lm2#L1538):**

```lm2
seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_pool.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-93)

Source: [apr_buckets.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1461) · [apr_buckets.h:1469](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1469)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3ee05dd7b792069"></a>
## `apr_bucket_setaside_noop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@apr_bucket` | The bucket to setaside |
| `pool` | `@apr_pool_t` | The pool defining the desired lifetime of the bucket data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_noop ( apr_bucket * data , apr_pool_t * pool )
```

This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function. This is appropriate for buckets that have "immortal" data -- the data will live at least as long as the bucket.

**Result:** APR_SUCCESS

**Call shape [`apr_bucket_setaside_noop`](../seq.lm2#L1641):**

```lm2
seq\apr_util\bucket_setaside_noop(input_data input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-19)

Source: [apr_buckets.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1120) · [apr_buckets.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ce9b04c2a1a50a02"></a>
## `apr_bucket_setaside_notimpl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@apr_bucket` | The bucket to setaside |
| `pool` | `@apr_pool_t` | The pool defining the desired lifetime of the bucket data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_notimpl ( apr_bucket * data , apr_pool_t * pool )
```

A place holder function that signifies that the setaside function was not implemented for this bucket

**Result:** APR_ENOTIMPL

**Call shape [`apr_bucket_setaside_notimpl`](../seq.lm2#L1649):**

```lm2
seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-25)

Source: [apr_buckets.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1132) · [apr_buckets.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5faa19b502e2fb9e"></a>
## `apr_bucket_shared_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_bucket` | The bucket to copy |
| `b` | `@@apr_bucket` | Returns a pointer to the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_copy ( apr_bucket * a , apr_bucket * * b )
```

Copy a refcounted bucket, incrementing the reference count. Most reference-counting bucket types will be able to use this function as their copy function without any additional type-specific handling.

**Result:** APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_shared_copy`](../seq.lm2#L1678):**

```lm2
seq\apr_util\bucket_shared_copy(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_refcount.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-33)

Source: [apr_buckets.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1312) · [apr_buckets.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1321)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a5966b2f9444a8d4"></a>
## `apr_bucket_shared_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The private data pointer from the bucket to be destroyed |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_bucket_shared_destroy ( void * data )
```

Decrement the refcount of the data in the bucket. This function should only be called by type-specific bucket destruction functions.

**Result:** TRUE or FALSE; TRUE if the reference count is now
zero, indicating that the shared resource itself can
be destroyed by the caller.

**Call shape [`apr_bucket_shared_destroy`](../seq.lm2#L1979):**

```lm2
seq\apr_util\bucket_shared_destroy(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_refcount.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-44)

Source: [apr_buckets.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1288) · [apr_buckets.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1296)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c55598af80105969"></a>
## `apr_bucket_shared_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to initialize |
| `data` | `@` | A pointer to the private data structure with the reference count at the start |
| `start` | `apr_off_t` | The start of the data in the bucket relative to the private base pointer |
| `length` | `apr_size_t` | The length of the data in the bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_shared_make ( apr_bucket * b , void * data , apr_off_t start , apr_size_t length )
```

Initialize a bucket containing reference-counted data that may be shared. The caller must allocate the bucket if necessary and initialize its type-dependent fields, and allocate and initialize its own private data structure. This function should only be called by type-specific bucket creation functions.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_shared_make`](../seq.lm2#L1572):**

```lm2
seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_refcount.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-51)

Source: [apr_buckets.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1270) · [apr_buckets.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1284)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e939898eca2903cd"></a>
## `apr_bucket_shared_split`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to be split |
| `point` | `apr_size_t` | The offset of the first byte in the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_split ( apr_bucket * b , apr_size_t point )
```

Split a bucket into two at the given point, and adjust the refcount to the underlying data. Most reference-counting bucket types will be able to use this function as their split function without any additional type-specific handling.

**Result:** APR_EINVAL if the point is not within the bucket;
APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_shared_split`](../seq.lm2#L1167):**

```lm2
seq\apr_util\bucket_shared_split(input_b input_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_refcount.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-19)

Source: [apr_buckets.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1298) · [apr_buckets.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1309)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa64cb98902e85f4"></a>
## `apr_bucket_simple_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_bucket` | The bucket to copy |
| `b` | `@@apr_bucket` | Returns a pointer to the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_copy ( apr_bucket * a , apr_bucket * * b )
```

Copy a simple bucket. Most non-reference-counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their copy function without any additional type-specific handling.

**Result:** APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_simple_copy`](../seq.lm2#L1688):**

```lm2
seq\apr_util\bucket_simple_copy(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_simple.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-19)

Source: [apr_buckets.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1254) · [apr_buckets.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1f341daac9b324bb"></a>
## `apr_bucket_simple_split`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to be split |
| `point` | `apr_size_t` | The offset of the first byte in the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_split ( apr_bucket * b , apr_size_t point )
```

Split a simple bucket into two at the given point. Most non-reference counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their split function without any additional type-specific handling.

**Result:** APR_EINVAL if the point is not within the bucket;
APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_simple_split`](../seq.lm2#L1177):**

```lm2
seq\apr_util\bucket_simple_split(input_b input_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_simple.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-28)

Source: [apr_buckets.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1240) · [apr_buckets.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1251)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d1cf72281c1fbb59"></a>
## `apr_bucket_socket_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thissock` | `@apr_socket_t` | The socket to put in the bucket |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_create ( apr_socket_t * thissock , apr_bucket_alloc_t * list )
```

Create a bucket referring to a socket.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_socket_create`](../seq.lm2#L1896):**

```lm2
seq\apr_util\bucket_socket_create(input_thissock input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_socket.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-96)

Source: [apr_buckets.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1502) · [apr_buckets.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d462d986c1b01e75"></a>
## `apr_bucket_socket_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a SOCKET bucket |
| `thissock` | `@apr_socket_t` | The socket to put in the bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_make ( apr_bucket * b , apr_socket_t * thissock )
```

Make the bucket passed in a bucket refer to a socket

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_socket_make`](../seq.lm2#L1663):**

```lm2
seq\apr_util\bucket_socket_make(input_b input_thissock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_socket.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-78)

Source: [apr_buckets.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1510) · [apr_buckets.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_817c715a5d5d94b8"></a>
## `apr_bucket_split_notimpl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@apr_bucket` | The bucket to split |
| `point` | `apr_size_t` | The location to split the bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_split_notimpl ( apr_bucket * data , apr_size_t point )
```

A place holder function that signifies that the split function was not implemented for this bucket

**Result:** APR_ENOTIMPL

**Call shape [`apr_bucket_split_notimpl`](../seq.lm2#L1204):**

```lm2
seq\apr_util\bucket_split_notimpl(input_data input_point)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-31)

Source: [apr_buckets.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1142) · [apr_buckets.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_335ccf2dc8107726"></a>
## `apr_bucket_transient_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_char_ptr` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

Create a bucket referring to data on the stack.

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_transient_create`](../seq.lm2#L1118):**

```lm2
seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_simple.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-109)

Source: [apr_buckets.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1394) · [apr_buckets.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1401)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_69ec586bff4816db"></a>
## `apr_bucket_transient_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a TRANSIENT bucket |
| `buf` | `const_char_ptr` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

Make the bucket passed in a bucket refer to stack data

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_transient_make`](../seq.lm2#L1501):**

```lm2
seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_buckets_simple.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-98)

Source: [apr_buckets.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1405) · [apr_buckets.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1412)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc907dbef6cca061"></a>
## `apr_crypto_block_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_cleanup ( apr_crypto_block_t * ctx )
```

Clean encryption / decryption context.

**Result:** Returns APR_ENOTIMPL if not supported.

note: After cleanup, a context is free to be reused if necessary.

**Call shape [`apr_crypto_block_cleanup`](../crypto.lm2#L455):**

```lm2
crypto\apr_util\crypto_block_cleanup(input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-635)

Source: [apr_crypto.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L475) · [apr_crypto.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L481)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_569a026a2aa8cecc"></a>
## `apr_crypto_block_decrypt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Address of a buffer to which data will be written, see note. |
| `outlen` | `@apr_size_t` | Length of the output will be written here. |
| `in` | `const_uchar_ptr` | Address of the buffer to read. |
| `inlen` | `apr_size_t` | Length of the buffer to read. |
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

Decrypt data provided by in, write it to out.

**Result:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
not implemented.

note: The number of bytes written will be written to outlen. If
out is NULL, outlen will contain the maximum size of the
buffer needed to hold the data, including any data
generated by apr_crypto_block_decrypt_finish below. If *out points
to NULL, a buffer sufficiently large will be created from
the pool provided. If *out points to a not-NULL value, this
value will be used as a buffer instead.

**Call shape [`apr_crypto_block_decrypt`](../crypto.lm2#L403):**

```lm2
crypto\apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-598)

Source: [apr_crypto.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L432) · [apr_crypto.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L450)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_468ea2c610d6aff7"></a>
## `apr_crypto_block_decrypt_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@uchar` | Address of a buffer to which data will be written. This buffer must already exist, and is usually the same buffer used by apr_evp_crypt(). See note. |
| `outlen` | `@apr_size_t` | Length of the output will be written here. |
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )
```

Decrypt final data block, write it to out.

**Result:** APR_ECRYPT if an error occurred.
APR_EPADDING if padding was enabled and the block was incorrectly
formatted.
APR_ENOTIMPL if not implemented.

note: If necessary the final block will be written out after being
padded. Typically the final block will be written to the
same buffer used by apr_crypto_block_decrypt, offset by the
number of bytes returned as actually written by the
apr_crypto_block_decrypt() call. After this call, the context
is cleaned and can be reused by apr_crypto_block_decrypt_init().

**Call shape [`apr_crypto_block_decrypt_finish`](../crypto.lm2#L432):**

```lm2
crypto\apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-623)

Source: [apr_crypto.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L454) · [apr_crypto.h:472](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L472)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35829cc15b231c92"></a>
## `apr_crypto_block_decrypt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | The block context returned, see note. |
| `blockSize` | `@apr_size_t` | The block size of the cipher. |
| `iv` | `const_uchar_ptr` | Optional initialisation vector. |
| `key` | `@const_apr_crypto_key_t` | The key structure to use. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_init ( apr_crypto_block_t * * ctx , apr_size_t * blockSize , const unsigned char * iv , const apr_crypto_key_t * key , apr_pool_t * p )
```

Initialise a context for decrypting arbitrary data using the given key.

**Result:** Returns APR_ENOIV if an initialisation vector is required but not specified.
Returns APR_EINIT if the backend failed to initialise the context. Returns
APR_ENOTIMPL if not implemented.

note: If *ctx is NULL, a apr_crypto_block_t will be created from a pool. If
*ctx is not NULL, *ctx must point at a previously created structure.

**Call shape [`apr_crypto_block_decrypt_init`](../crypto.lm2#L234):**

```lm2
crypto\apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-573)

Source: [apr_crypto.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L415) · [apr_crypto.h:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_241950f06d7beae7"></a>
## `apr_crypto_block_encrypt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Address of a buffer to which data will be written, see note. |
| `outlen` | `@apr_size_t` | Length of the output will be written here. |
| `in` | `const_uchar_ptr` | Address of the buffer to read. |
| `inlen` | `apr_size_t` | Length of the buffer to read. |
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

Encrypt data provided by in, write it to out.

**Result:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
not implemented.

note: The number of bytes written will be written to outlen. If
out is NULL, outlen will contain the maximum size of the
buffer needed to hold the data, including any data
generated by apr_crypto_block_encrypt_finish below. If *out points
to NULL, a buffer sufficiently large will be created from
the pool provided. If *out points to a not-NULL value, this
value will be used as a buffer instead.

**Call shape [`apr_crypto_block_encrypt`](../crypto.lm2#L414):**

```lm2
crypto\apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-529)

Source: [apr_crypto.h:372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L372) · [apr_crypto.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L390)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_57b358449166ca40"></a>
## `apr_crypto_block_encrypt_finish`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@uchar` | Address of a buffer to which data will be written. This buffer must already exist, and is usually the same buffer used by apr_evp_crypt(). See note. |
| `outlen` | `@apr_size_t` | Length of the output will be written here. |
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_finish ( unsigned char * out , apr_size_t * outlen , apr_crypto_block_t * ctx )
```

Encrypt final data block, write it to out.

**Result:** APR_ECRYPT if an error occurred.
APR_EPADDING if padding was enabled and the block was incorrectly
formatted.
APR_ENOTIMPL if not implemented.

note: If necessary the final block will be written out after being
padded. Typically the final block will be written to the
same buffer used by apr_crypto_block_encrypt, offset by the
number of bytes returned as actually written by the
apr_crypto_block_encrypt() call. After this call, the context
is cleaned and can be reused by apr_crypto_block_encrypt_init().

**Call shape [`apr_crypto_block_encrypt_finish`](../crypto.lm2#L443):**

```lm2
crypto\apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-554)

Source: [apr_crypto.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L394) · [apr_crypto.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L412)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3786d98a675ecaa6"></a>
## `apr_crypto_block_encrypt_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | The block context returned, see note. |
| `iv` | `const_uchar_ptr_ptr` | Optional initialisation vector. If the buffer pointed to is NULL, an IV will be created at random, in space allocated from the pool. If the buffer pointed to is not NULL, the IV in the buffer will be used. |
| `key` | `@const_apr_crypto_key_t` | The key structure to use. |
| `blockSize` | `@apr_size_t` | The block size of the cipher. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_init ( apr_crypto_block_t * * ctx , const unsigned char * * iv , const apr_crypto_key_t * key , apr_size_t * blockSize , apr_pool_t * p )
```

Initialise a context for encrypting arbitrary data using the given key.

**Result:** Returns APR_ENOIV if an initialisation vector is required but not specified.
Returns APR_EINIT if the backend failed to initialise the context. Returns
APR_ENOTIMPL if not implemented.

note: If *ctx is NULL, a apr_crypto_block_t will be created from a pool. If
*ctx is not NULL, *ctx must point at a previously created structure.

**Call shape [`apr_crypto_block_encrypt_init`](../crypto.lm2#L213):**

```lm2
crypto\apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-504)

Source: [apr_crypto.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L352) · [apr_crypto.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d6bb21ee3e862880"></a>
## `apr_crypto_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@apr_crypto_t` | The context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_cleanup ( apr_crypto_t * f )
```

Clean encryption / decryption context.

**Result:** Returns APR_ENOTIMPL if not supported.

note: After cleanup, a context is free to be reused if necessary.

**Call shape [`apr_crypto_cleanup`](../crypto.lm2#L467):**

```lm2
crypto\apr_util\crypto_cleanup(input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-646)

Source: [apr_crypto.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L483) · [apr_crypto.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L489)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_db9a131f5676ec67"></a>
## `apr_crypto_clear`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - pool to register the cleanup |
| `buffer` | `@` | - buffer to zero out |
| `size` | `apr_size_t` | - size of the buffer to zero out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_clear ( apr_pool_t * pool , void * buffer , apr_size_t size )
```

Zero out the buffer provided when the pool is cleaned up.

**Native result:** `apr_status_t`.

**Call shape [`apr_crypto_clear`](../crypto.lm2#L190):**

```lm2
crypto\apr_util\crypto_clear(input_pool input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-131)

Source: [apr_crypto.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L180) · [apr_crypto.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L187)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a58740df68124be2"></a>
## `apr_crypto_driver_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_crypto_driver_t` | - The driver in use. |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_crypto_driver_name ( const apr_crypto_driver_t * driver )
```

Return the name of the driver.

**Result:** The name of the driver.

**Call shape [`apr_crypto_driver_name`](../crypto.lm2#L502):**

```lm2
crypto\apr_util\crypto_driver_name(input_driver)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-353)

Source: [apr_crypto.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L234) · [apr_crypto.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L240)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d550a1a2d4518eb2"></a>
## `apr_crypto_equals`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf1` | `const_void_ptr` | - first buffer to compare |
| `buf2` | `const_void_ptr` | - second buffer to compare |
| `size` | `apr_size_t` | - size of the buffers to compare |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_crypto_equals ( const void * buf1 , const void * buf2 , apr_size_t size )
```

Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.

**Result:** 1 if the buffers are equals, 0 otherwise.

**Call shape [`apr_crypto_equals`](../crypto.lm2#L162):**

```lm2
crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-219)

Source: [apr_crypto.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L199) · [apr_crypto.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L208)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bc1bd54834744ca8"></a>
## `apr_crypto_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@@const_apu_err_t` | - the result structure |
| `f` | `@const_apr_crypto_t` | - context pointer |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_error ( const apu_err_t * * result , const apr_crypto_t * f )
```

Get the result of the last operation on a context. If the result is NULL, the operation was successful.

**Result:** APR_SUCCESS for success

**Call shape [`apr_crypto_error`](../crypto.lm2#L383):**

```lm2
crypto\apr_util\crypto_error(input_result input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-366)

Source: [apr_crypto.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L243) · [apr_crypto.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1287284031c59b07"></a>
## `apr_crypto_get_block_key_modes`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `modes` | `@@apr_hash_t` | - hashtable of key modes keyed to constants. |
| `f` | `@const_apr_crypto_t` | - encryption context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_modes ( apr_hash_t * * modes , const apr_crypto_t * f )
```

Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.

**Result:** APR_SUCCESS for success

**Call shape [`apr_crypto_get_block_key_modes`](../crypto.lm2#L334):**

```lm2
crypto\apr_util\crypto_get_block_key_modes(input_modes input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-421)

Source: [apr_crypto.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L285) · [apr_crypto.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34fe1c2bd4bccf18"></a>
## `apr_crypto_get_block_key_types`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `types` | `@@apr_hash_t` | - hashtable of key types keyed to constants. |
| `f` | `@const_apr_crypto_t` | - encryption context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_types ( apr_hash_t * * types , const apr_crypto_t * f )
```

Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.

**Result:** APR_SUCCESS for success

**Call shape [`apr_crypto_get_block_key_types`](../crypto.lm2#L348):**

```lm2
crypto\apr_util\crypto_get_block_key_types(input_types input_f)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-406)

Source: [apr_crypto.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L273) · [apr_crypto.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L282)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f6df5af38a9d3e8"></a>
## `apr_crypto_get_driver`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@@const_apr_crypto_driver_t` | - pointer to driver struct. |
| `name` | `const_char_ptr` | - driver name |
| `params` | `const_char_ptr` | - array of initialisation parameters |
| `result` | `@@const_apu_err_t` | - result and error message on failure |
| `pool` | `@apr_pool_t` | - (process) pool to register cleanup |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_driver ( const apr_crypto_driver_t * * driver , const char * name , const char * params , const apu_err_t * * result , apr_pool_t * pool )
```

Get the driver struct for a name

NSS: the params can have "dir", "key3", "cert7" and "secmod"
keys, each followed by an equal sign and a value. Such key/value pairs can
be delimited by space or tab. If the value contains a space, surround the
whole key value pair in quotes: "dir=My Directory".
OpenSSL: currently no params are supported.

**Result:** APR_SUCCESS for success
APR_ENOTIMPL for no driver (when DSO not enabled)
APR_EDSOOPEN if DSO driver file can't be opened
APR_ESYMNOTFOUND if the driver file doesn't contain a driver

**Call shape [`apr_crypto_get_driver`](../crypto.lm2#L369):**

```lm2
crypto\apr_util\crypto_get_driver(input_driver input_name input_params input_result input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-241)

Source: [apr_crypto.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L211) · [apr_crypto.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L229)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9fc638f157ca79a3"></a>
## `apr_crypto_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - pool to register any shutdown cleanups, etc |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_init ( apr_pool_t * pool )
```

Perform once-only initialisation. Call once only.

**Result:** APR_NOTIMPL in case of no crypto support.

**Call shape [`apr_crypto_init`](../crypto.lm2#L479):**

```lm2
crypto\apr_util\crypto_init(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-94)

Source: [apr_crypto.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L172) · [apr_crypto.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L178)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6b57c375184449b"></a>
## `apr_crypto_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | The key returned, see note. |
| `rec` | `@const_apr_crypto_key_rec_t` | The key record, from which the key will be derived. |
| `f` | `@const_apr_crypto_t` | The context to use. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_key ( apr_crypto_key_t * * key , const apr_crypto_key_rec_t * rec , const apr_crypto_t * f , apr_pool_t * p )
```

Create a key from the provided secret or passphrase. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

**Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
error occurred while generating the key. APR_ENOCIPHER if the type or mode
is not supported by the particular backend. APR_EKEYTYPE if the key type is
not known. APR_EPADDING if padding was requested but is not supported.
APR_ENOTIMPL if not implemented.

note: If *key is NULL, a apr_crypto_key_t will be created from a pool. If
*key is not NULL, *key must point at a previously created structure.

**Call shape [`apr_crypto_key`](../crypto.lm2#L297):**

```lm2
crypto\apr_util\crypto_key(input_key input_rec input_f input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-443)

Source: [apr_crypto.h:297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L297) · [apr_crypto.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L313)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b7d698f2f353e928"></a>
## `apr_crypto_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@@apr_crypto_t` | - context pointer will be written here |
| `driver` | `@const_apr_crypto_driver_t` | - driver to use |
| `params` | `const_char_ptr` | - array of key parameters |
| `pool` | `@apr_pool_t` | - process pool |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_make ( apr_crypto_t * * f , const apr_crypto_driver_t * driver , const char * params , apr_pool_t * pool )
```

Create a context for supporting encryption. Keys, certificates, algorithms and other parameters will be set per context. More than one context can be created at one time. A cleanup will be automatically registered with the given pool to guarantee a graceful shutdown. NSS: currently no params are supported. OpenSSL: the params can have "engine" as a key, followed by an equal sign and a value.

**Result:** APR_EINVAL if f, driver or pool is NULL. APR_ENOENGINE when the
engine specified does not exist. APR_EINITENGINE if the engine cannot be
initialised.

**Call shape [`apr_crypto_make`](../crypto.lm2#L319):**

```lm2
crypto\apr_util\crypto_make(input_f input_driver input_params input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-387)

Source: [apr_crypto.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L253) · [apr_crypto.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L269)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_23fe10a3d3c364cd"></a>
## `apr_crypto_memzero`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | - buffer to zero out |
| `size` | `apr_size_t` | - size of the buffer to zero out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_memzero ( void * buffer , apr_size_t size )
```

Always zero out the buffer provided, without being optimized out by the compiler.

**Native result:** `apr_status_t`.

**Call shape [`apr_crypto_memzero`](../crypto.lm2#L175):**

```lm2
crypto\apr_util\crypto_memzero(input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-155)

Source: [apr_crypto.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L190) · [apr_crypto.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L197)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_67da53c606587b9c"></a>
## `apr_crypto_passphrase`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | The key returned, see note. |
| `ivSize` | `@apr_size_t` | The size of the initialisation vector will be returned, based on whether an IV is relevant for this type of crypto. |
| `pass` | `const_char_ptr` | The passphrase to use. |
| `passLen` | `apr_size_t` | The passphrase length in bytes |
| `salt` | `const_uchar_ptr` | The salt to use. |
| `saltLen` | `apr_size_t` | The salt length in bytes |
| `type` | `const_apr_crypto_block_key_type_e` | 3DES_192, AES_128, AES_192, AES_256. |
| `mode` | `const_apr_crypto_block_key_mode_e` | Electronic Code Book / Cipher Block Chaining. |
| `doPad` | `const_int` | Pad if necessary. |
| `iterations` | `const_int` | Number of iterations to use in algorithm |
| `f` | `@const_apr_crypto_t` | The context to use. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_passphrase ( apr_crypto_key_t * * key , apr_size_t * ivSize , const char * pass , apr_size_t passLen , const unsigned char * salt , apr_size_t saltLen , const apr_crypto_block_key_type_e type , const apr_crypto_block_key_mode_e mode , const int doPad , const int iterations , const apr_crypto_t * f , apr_pool_t * p )
```

Create a key from the given passphrase. By default, the PBKDF2 algorithm is used to generate the key from the passphrase. It is expected that the same pass phrase will generate the same key, regardless of the backend crypto platform used. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

**Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
error occurred while generating the key. APR_ENOCIPHER if the type or mode
is not supported by the particular backend. APR_EKEYTYPE if the key type is
not known. APR_EPADDING if padding was requested but is not supported.
APR_ENOTIMPL if not implemented.

note: If *key is NULL, a apr_crypto_key_t will be created from a pool. If
*key is not NULL, *key must point at a previously created structure.
deprecated: Replaced by apr_crypto_key().

**Call shape [`apr_crypto_passphrase`](../crypto.lm2#L275):**

```lm2
crypto\apr_util\crypto_passphrase(input_key input_ivSize input_pass input_passLen input_salt input_saltLen input_type input_mode input_doPad input_iterations input_f input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-477)

Source: [apr_crypto.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L316) · [apr_crypto.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L345)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c43a0e80529fa71f"></a>
## `apr_crypto_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_crypto_driver_t` | - driver to use |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_shutdown ( const apr_crypto_driver_t * driver )
```

Shutdown the crypto library.

**Result:** Returns APR_ENOTIMPL if not supported.

note: After shutdown, it is expected that the init function can be called again.

**Call shape [`apr_crypto_shutdown`](../crypto.lm2#L491):**

```lm2
crypto\apr_util\crypto_shutdown(input_driver)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_crypto.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-657)

Source: [apr_crypto.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L491) · [apr_crypto.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_crypto.h#L497)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c811f3898dfb9c57"></a>
## `apr_date_checkmask`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_char_ptr` | The string to compare |
| `mask` | `const_char_ptr` | Mask characters (arbitrary maximum is 256 characters):  '\@' - uppercase letter '\$' - lowercase letter '\&' - hex digit '#' - digit '~' - digit or space '*' - swallow remaining characters |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_date_checkmask ( const char * data , const char * mask )
```

Compare a string to a mask The mask tests for an exact match for any other character

**Result:** 1 if the string matches, 0 otherwise

**Call shape [`apr_date_checkmask`](../os.lm2#L13987):**

```lm2
os\time\apr_util\date_checkmask(input_data input_mask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_date.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-55)

Source: [apr_date.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L45) · [apr_date.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L60)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b368021b454eb48"></a>
## `apr_date_parse_http`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date` | `const_char_ptr` | The date in one of the three formats above |

**LMX result type:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_http ( const char * date )
```

Parses an HTTP date in one of three standard forms:

Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format

**Result:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
0 if this would be out of range or if the date is invalid.

**Call shape [`apr_date_parse_http`](../os.lm2#L13999):**

```lm2
os\time\apr_util\date_parse_http(input_date)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_date.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-145)

Source: [apr_date.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L62) · [apr_date.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L73)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bc8f1e28e0ba5d1"></a>
## `apr_date_parse_rfc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date` | `const_char_ptr` | The date in one of the formats above |

**LMX result type:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_rfc ( const char * date )
```

Parses a string resembling an RFC 822 date. This is meant to be leinent in its parsing of dates. Hence, this will parse a wider range of dates than apr_date_parse_http.

The prominent mailer (or poster, if mailer is unknown) that has
been seen in the wild is included for the unknown formats.

Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format
Sun, 6 Nov 1994 08:49:37 GMT   ; RFC 822, updated by RFC 1123
Sun, 06 Nov 94 08:49:37 GMT    ; RFC 822
Sun, 6 Nov 94 08:49:37 GMT     ; RFC 822
Sun, 06 Nov 94 08:49 GMT       ; Unknown [drtr\@ast.cam.ac.uk]
Sun, 6 Nov 94 08:49 GMT        ; Unknown [drtr\@ast.cam.ac.uk]
Sun, 06 Nov 94 8:49:37 GMT     ; Unknown [Elm 70.85]
Sun, 6 Nov 94 8:49:37 GMT      ; Unknown [Elm 70.85]

**Result:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
0 if this would be out of range or if the date is invalid.

**Call shape [`apr_date_parse_rfc`](../os.lm2#L14008):**

```lm2
os\time\apr_util\date_parse_rfc(input_date)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_date.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-319)

Source: [apr_date.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L75) · [apr_date.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_date.h#L99)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ec09b7891bd18b77"></a>
## `apr_dbd_check_conn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection to check |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_check_conn ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle )
```

check_conn: check status of a database connection

**Result:** APR_SUCCESS or error

**Call shape [`apr_dbd_check_conn`](../db.lm2#L21676):**

```lm2
db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-293)

Source: [apr_dbd.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L186) · [apr_dbd.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L193)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a0419a6ef21d4ade"></a>
## `apr_dbd_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - driver struct. |
| `handle` | `@apr_dbd_t` | - handle to close |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_close ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

apr_dbd_close: close a connection to a backend

**Result:** APR_SUCCESS for success or error status

**Call shape [`apr_dbd_close`](../db.lm2#L21506):**

```lm2
db\sql\apr_util\dbd_close(input_driver input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-276)

Source: [apr_dbd.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L159) · [apr_dbd.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cd8bef857be86de5"></a>
## `apr_dbd_datum_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `row` | `@apr_dbd_row_t` | - row pointer |
| `col` | `int` | - entry number |
| `type` | `apr_dbd_type_e` | - type of data to get |
| `data` | `@` | - pointer to data, allocated by the caller |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_datum_get ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col , apr_dbd_type_e type , void * data )
```

apr_dbd_datum_get: get a binary entry from a row

**Result:** APR_SUCCESS on success, APR_ENOENT if data is NULL or APR_EGENERAL

**Call shape [`apr_dbd_datum_get`](../db.lm2#L21492):**

```lm2
db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-568)

Source: [apr_dbd.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L530) · [apr_dbd.h:539](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L539)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3deef951a4aaabff"></a>
## `apr_dbd_error`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `handle` | `@apr_dbd_t` | - the connection |
| `errnum` | `int` | - error code from operation that returned an error |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_error ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int errnum )
```

apr_dbd_error: get current error message (if any)

**Result:** the database current error message, or message for errnum
(implementation-dependent whether errnum is ignored)

**Call shape [`apr_dbd_error`](../db.lm2#L21536):**

```lm2
db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-354)

Source: [apr_dbd.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L344) · [apr_dbd.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L352)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_accc3489094b6d87"></a>
## `apr_dbd_escape`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to alloc the result from |
| `string` | `const_char_ptr` | - the string to escape |
| `handle` | `@apr_dbd_t` | - the connection |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_escape ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * string , apr_dbd_t * handle )
```

apr_dbd_escape: escape a string so it is safe for use in query/select

**Result:** the escaped, safe string

**Call shape [`apr_dbd_escape`](../db.lm2#L21602):**

```lm2
db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-360)

Source: [apr_dbd.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L355) · [apr_dbd.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L363)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7b3340a9777762f7"></a>
## `apr_dbd_get_driver`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - (process) pool to register cleanup |
| `name` | `const_char_ptr` | - driver name |
| `driver` | `@@const_apr_dbd_driver_t` | - pointer to driver struct. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_get_driver ( apr_pool_t * pool , const char * name , const apr_dbd_driver_t * * driver )
```

apr_dbd_get_driver: get the driver struct for a name

**Result:** APR_SUCCESS for success
APR_ENOTIMPL for no driver (when DSO not enabled)
APR_EDSOOPEN if DSO driver file can't be opened
APR_ESYMNOTFOUND if the driver file doesn't contain a driver

**Call shape [`apr_dbd_get_driver`](../db.lm2#L21418):**

```lm2
db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-155)

Source: [apr_dbd.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L95) · [apr_dbd.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a02ce0175e4c020"></a>
## `apr_dbd_get_entry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `row` | `@apr_dbd_row_t` | - row pointer |
| `col` | `int` | - entry number |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_entry ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col )
```

apr_dbd_get_entry: get an entry from a row

**Result:** value from the row, or NULL if col is out of bounds.

**Call shape [`apr_dbd_get_entry`](../db.lm2#L21472):**

```lm2
db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-342)

Source: [apr_dbd.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L323) · [apr_dbd.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_68a6a19f0d5a349b"></a>
## `apr_dbd_get_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `res` | `@apr_dbd_results_t` | - result set pointer |
| `col` | `int` | - entry number |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_name ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res , int col )
```

apr_dbd_get_name: get an entry name from a result set

**Result:** name of the entry, or NULL if col is out of bounds.

**Call shape [`apr_dbd_get_name`](../db.lm2#L21456):**

```lm2
db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-348)

Source: [apr_dbd.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L333) · [apr_dbd.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L340)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f118a40cefee3cf"></a>
## `apr_dbd_get_row`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to allocate the row |
| `res` | `@apr_dbd_results_t` | - result set pointer |
| `row` | `@@apr_dbd_row_t` | - pointer to row pointer.  May point to NULL on entry |
| `rownum` | `int` | - row number (counting from 1), or -1 for "next row". Ignored if random access is not supported. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_get_row ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_results_t * res , apr_dbd_row_t * * row , int rownum )
```

apr_dbd_get_row: get a row from a result set

**Result:** 0 for success, -1 for rownum out of range or data finished

**Call shape [`apr_dbd_get_row`](../db.lm2#L21660):**

```lm2
db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-334)

Source: [apr_dbd.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L309) · [apr_dbd.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L319)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b5a20d7783e3a70d"></a>
## `apr_dbd_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - pool to register any shutdown cleanups, etc |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_init ( apr_pool_t * pool )
```

apr_dbd_init: perform once-only initialisation. Call once only.

**Native result:** `apr_status_t`.

**Call shape [`apr_dbd_init`](../db.lm2#L21881):**

```lm2
db\sql\apr_util\dbd_init(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-90)

Source: [apr_dbd.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L89) · [apr_dbd.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ecdcc3ba5f672b2d"></a>
## `apr_dbd_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_dbd_name ( const apr_dbd_driver_t * driver )
```

apr_dbd_name: get the name of the driver

**Result:** - name

**Call shape [`apr_dbd_name`](../db.lm2#L21893):**

```lm2
db\sql\apr_util\dbd_name(input_driver)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-282)

Source: [apr_dbd.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L170) · [apr_dbd.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3913aa85c9090c39"></a>
## `apr_dbd_native_handle`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `handle` | `@apr_dbd_t` | - apr_dbd handle |

**LMX result type:** `@`.

```c
APU_DECLARE ( void * ) apr_dbd_native_handle ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

apr_dbd_native_handle: get native database handle of the underlying db

**Result:** - native handle

**Call shape [`apr_dbd_native_handle`](../db.lm2#L21519):**

```lm2
db\sql\apr_util\dbd_native_handle(input_driver input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-287)

Source: [apr_dbd.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L177) · [apr_dbd.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_82aed1ebad0c77a3"></a>
## `apr_dbd_num_cols`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `res` | `@apr_dbd_results_t` | - result set. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_cols ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

apr_dbd_num_cols: get the number of columns in a results set

**Result:** number of columns

**Call shape [`apr_dbd_num_cols`](../db.lm2#L21432):**

```lm2
db\sql\apr_util\dbd_num_cols(input_driver input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-322)

Source: [apr_dbd.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L290) · [apr_dbd.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L296)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d5a16780e10b13f9"></a>
## `apr_dbd_num_tuples`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `res` | `@apr_dbd_results_t` | - result set. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_tuples ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

apr_dbd_num_tuples: get the number of rows in a results set of a synchronous select

**Result:** number of rows, or -1 if the results are asynchronous

**Call shape [`apr_dbd_num_tuples`](../db.lm2#L21440):**

```lm2
db\sql\apr_util\dbd_num_tuples(input_driver input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-328)

Source: [apr_dbd.h:299](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L299) · [apr_dbd.h:306](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L306)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dc9920e6c348060"></a>
## `apr_dbd_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - driver struct. |
| `pool` | `@apr_pool_t` | - working pool |
| `params` | `const_char_ptr` | - arguments to driver (implementation-dependent) |
| `handle` | `@@apr_dbd_t` | - pointer to handle to return |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle )
```

apr_dbd_open: open a connection to a backend

**Result:** APR_SUCCESS for success
APR_EGENERAL if driver exists but connection failed

see: apr_dbd_open_ex

**Call shape [`apr_dbd_open`](../db.lm2#L21640):**

```lm2
db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-235)

Source: [apr_dbd.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L145) · [apr_dbd.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L155)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_75d9368837832de1"></a>
## `apr_dbd_open_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - driver struct. |
| `pool` | `@apr_pool_t` | - working pool |
| `params` | `const_char_ptr` | - arguments to driver (implementation-dependent) |
| `handle` | `@@apr_dbd_t` | - pointer to handle to return |
| `error` | `const_char_ptr_ptr` | - descriptive error. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open_ex ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle , const char * * error )
```

apr_dbd_open_ex: open a connection to a backend

PostgreSQL: the params is passed directly to the PQconnectdb()
function (check PostgreSQL documentation for more details on the syntax).
SQLite2: the params is split on a colon, with the first part used
as the filename and second part converted to an integer and used as file
mode.
SQLite3: the params is passed directly to the sqlite3_open()
function as a filename to be opened (check SQLite3 documentation for more
details).
Oracle: the params can have "user", "pass", "dbname" and "server"
keys, each followed by an equal sign and a value. Such key/value pairs can
be delimited by space, CR, LF, tab, semicolon, vertical bar or comma.
MySQL: the params can have "host", "port", "user", "pass",
"dbname", "sock", "flags" "fldsz", "group" and "reconnect" keys, each
followed by an equal sign and a value. Such key/value pairs can be
delimited by space, CR, LF, tab, semicolon, vertical bar or comma. For
now, "flags" can only recognise CLIENT_FOUND_ROWS (check MySQL manual for
details). The value associated with "fldsz" determines maximum amount of
memory (in bytes) for each of the fields in the result set of prepared
statements. By default, this value is 1 MB. The value associated with
"group" determines which group from configuration file to use (see
MYSQL_READ_DEFAULT_GROUP option of mysql_options() in MySQL manual).
Reconnect is set to 1 by default (i.e. true).

**Result:** APR_SUCCESS for success
APR_EGENERAL if driver exists but connection failed

**Call shape [`apr_dbd_open_ex`](../db.lm2#L21622):**

```lm2
db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-213)

Source: [apr_dbd.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L108) · [apr_dbd.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4da9dde6840d4781"></a>
## `apr_dbd_pbquery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `args` | `const_void_ptr_ptr` | - binary args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , const void * * args )
```

apr_dbd_pbquery: query using a prepared statement + binary args

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pbquery`](../db.lm2#L21763):**

```lm2
db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-523)

Source: [apr_dbd.h:466](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L466) · [apr_dbd.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L476)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6758ed56751e4344"></a>
## `apr_dbd_pbselect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to query results.  May point to NULL on entry |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `random` | `int` | - Whether to support random-access to results |
| `args` | `const_void_ptr_ptr` | - binary args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , const void * * args )
```

apr_dbd_pbselect: select using a prepared statement + binary args

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pbselect`](../db.lm2#L21805):**

```lm2
db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-532)

Source: [apr_dbd.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L481) · [apr_dbd.h:492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L492)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4306b2ba5257e0f7"></a>
## `apr_dbd_pquery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `nargs` | `int` | - ignored (for backward compatibility only) |
| `args` | `const_char_ptr_ptr` | - args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , int nargs , const char * * args )
```

apr_dbd_pquery: query using a prepared statement + args

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pquery`](../db.lm2#L21741):**

```lm2
db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-478)

Source: [apr_dbd.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L401) · [apr_dbd.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L412)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ca87bd9112208903"></a>
## `apr_dbd_prepare`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to alloc the result from |
| `handle` | `@apr_dbd_t` | - the connection |
| `query` | `const_char_ptr` | - the SQL query |
| `label` | `const_char_ptr` | - A label for the prepared statement. use NULL for temporary prepared statements (eg within a Request in httpd) |
| `statement` | `@@apr_dbd_prepared_t` | - statement to prepare.  May point to null on entry. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_prepare ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * query , const char * label , apr_dbd_prepared_t * * statement )
```

apr_dbd_prepare: prepare a statement

To specify parameters of the prepared query, use \%s, \%d etc.
(see below for full list) in place of database specific parameter syntax
(e.g.  for PostgreSQL, this would be $1, $2, for SQLite3 this would be ?
etc.).  For instance: "SELECT name FROM customers WHERE name=%s" would be
a query that this function understands.
Here is the full list of format specifiers that this function
understands and what they map to in SQL: \%hhd (TINY INT), \%hhu (UNSIGNED
TINY INT), \%hd (SHORT), \%hu (UNSIGNED SHORT), \%d (INT), \%u (UNSIGNED
INT), \%ld (LONG), \%lu (UNSIGNED LONG), \%lld (LONG LONG), \%llu
(UNSIGNED LONG LONG), \%f (FLOAT, REAL), \%lf (DOUBLE PRECISION), \%s
(VARCHAR), \%pDt (TEXT), \%pDi (TIME), \%pDd (DATE), \%pDa (DATETIME),
\%pDs (TIMESTAMP), \%pDz (TIMESTAMP WITH TIME ZONE), \%pDb (BLOB), \%pDc
(CLOB) and \%pDn (NULL). Not all databases have support for all these
types, so the underlying driver will attempt the "best match" where
possible. A \% followed by any letter not in the above list will be
interpreted as VARCHAR (i.e. \%s).

**Result:** 0 for success or error code

**Call shape [`apr_dbd_prepare`](../db.lm2#L21717):**

```lm2
db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-367)

Source: [apr_dbd.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L367) · [apr_dbd.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_301b14438ea34b9d"></a>
## `apr_dbd_pselect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to query results.  May point to NULL on entry |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `random` | `int` | - Whether to support random-access to results |
| `nargs` | `int` | - ignored (for backward compatibility only) |
| `args` | `const_char_ptr_ptr` | - args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , int nargs , const char * * args )
```

apr_dbd_pselect: select using a prepared statement + args

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pselect`](../db.lm2#L21854):**

```lm2
db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-487)

Source: [apr_dbd.h:417](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L417) · [apr_dbd.h:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L429)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6de3d6ed4849493a"></a>
## `apr_dbd_pvbquery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )
```

apr_dbd_pvbquery: query using a prepared statement + binary args

... - varargs list of binary args

**Result:** 0 for success or error code

**Call form `apr_dbd_pvbquery`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_dbd.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-541)

Source: [apr_dbd.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L498) · [apr_dbd.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c66a9a5a109a231a"></a>
## `apr_dbd_pvbselect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to query results.  May point to NULL on entry |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `random` | `int` | - Whether to support random-access to results |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )
```

apr_dbd_pvbselect: select using a prepared statement + binary args

... - varargs list of binary args

**Result:** 0 for success or error code

**Call form `apr_dbd_pvbselect`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_dbd.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-554)

Source: [apr_dbd.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L513) · [apr_dbd.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L524)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6be10522cff7f7dd"></a>
## `apr_dbd_pvquery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , ... )
```

apr_dbd_pvquery: query using a prepared statement + args

... - varargs list

**Result:** 0 for success or error code

**Call form `apr_dbd_pvquery`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_dbd.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-496)

Source: [apr_dbd.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L434) · [apr_dbd.h:444](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L444)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dad671ab628af7bd"></a>
## `apr_dbd_pvselect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to query results.  May point to NULL on entry |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `random` | `int` | - Whether to support random-access to results |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `int`.

```c
APU_DECLARE_NONSTD ( int ) apr_dbd_pvselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , ... )
```

apr_dbd_pvselect: select using a prepared statement + args

... - varargs list

**Result:** 0 for success or error code

**Call form `apr_dbd_pvselect`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_dbd.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-509)

Source: [apr_dbd.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L449) · [apr_dbd.h:460](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L460)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2dfcaea9b96b059f"></a>
## `apr_dbd_query`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `const_char_ptr` | - the SQL statement to execute |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_query ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int * nrows , const char * statement )
```

apr_dbd_query: execute an SQL query that doesn't return a result set

**Result:** 0 for success or error code

**Call shape [`apr_dbd_query`](../db.lm2#L21554):**

```lm2
db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-307)

Source: [apr_dbd.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L263) · [apr_dbd.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L271)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_62a68b8865d915f3"></a>
## `apr_dbd_select`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to allocate the result set |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to result set pointer.  May point to NULL on entry |
| `statement` | `const_char_ptr` | - the SQL statement to execute |
| `random` | `int` | - 1 to support random access to results (seek any row); 0 to support only looping through results in order (async access - faster) |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_select ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , const char * statement , int random )
```

apr_dbd_select: execute an SQL query that returns a result set

**Result:** 0 for success or error code

**Call shape [`apr_dbd_select`](../db.lm2#L21828):**

```lm2
db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-314)

Source: [apr_dbd.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L274) · [apr_dbd.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L286)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_614a4ae39d730047"></a>
## `apr_dbd_set_dbname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `name` | `const_char_ptr` | - the database to select |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_set_dbname ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * name )
```

apr_dbd_set_dbname: select database name. May be a no-op if not supported.

**Result:** 0 for success or error code

**Call shape [`apr_dbd_set_dbname`](../db.lm2#L21694):**

```lm2
db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-300)

Source: [apr_dbd.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L196) · [apr_dbd.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L204)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7db1e1860bf07ebe"></a>
## `apr_dbd_transaction_end`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | APR pool associated with the database transaction and its cleanup. † |
| `trans` | `@apr_dbd_transaction_t` | - the transaction. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_end ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_transaction_t * trans )
```

apr_dbd_transaction_end: end a transaction (commit on success, rollback on error). May be a no-op.

**Result:** 0 for success or error code

**Call shape [`apr_dbd_transaction_end`](../db.lm2#L21870):**

```lm2
db\sql\apr_util\dbd_transaction_end(input_driver input_pool input_trans)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-255)

Source: [apr_dbd.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L226) · [apr_dbd.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L235)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0de1514c4ba9fff3"></a>
## `apr_dbd_transaction_mode_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `trans` | `@apr_dbd_transaction_t` | - the transaction |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_get ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans )
```

apr_dbd_transaction_mode_get: get the mode of transaction

**Result:** mode of transaction

**Call shape [`apr_dbd_transaction_mode_get`](../db.lm2#L21568):**

```lm2
db\sql\apr_util\dbd_transaction_mode_get(input_driver input_trans)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-263)

Source: [apr_dbd.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L243) · [apr_dbd.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L249)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f9f461b6f2e2de6"></a>
## `apr_dbd_transaction_mode_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `trans` | `@apr_dbd_transaction_t` | - the transaction |
| `mode` | `int` | - new mode of the transaction |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_set ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans , int mode )
```

apr_dbd_transaction_mode_set: set the mode of transaction

**Result:** the mode of transaction in force after the call

**Call shape [`apr_dbd_transaction_mode_set`](../db.lm2#L21584):**

```lm2
db\sql\apr_util\dbd_transaction_mode_set(input_driver input_trans input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-269)

Source: [apr_dbd.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L252) · [apr_dbd.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_737c2c23dc136946"></a>
## `apr_dbd_transaction_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `@const_apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - a pool to use for error messages (if any). |
| `handle` | `@apr_dbd_t` | - the db connection |
| `trans` | `@@apr_dbd_transaction_t` | - ptr to a transaction.  May be null on entry |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_start ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_transaction_t * * trans )
```

apr_dbd_transaction_start: start a transaction. May be a no-op.

Note that transaction modes, set by calling
apr_dbd_transaction_mode_set(), will affect all query/select calls within
a transaction. By default, any error in query/select during a transaction
will cause the transaction to inherit the error code and any further
query/select calls will fail immediately. Put transaction in "ignore
errors" mode to avoid that. Use "rollback" mode to do explicit rollback.

**Result:** 0 for success or error code

**Call shape [`apr_dbd_transaction_start`](../db.lm2#L21781):**

```lm2
db\sql\apr_util\dbd_transaction_start(input_driver input_pool input_handle input_trans)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbd.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-242)

Source: [apr_dbd.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L207) · [apr_dbd.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbd.h#L221)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7026fee57f8e0ae9"></a>
## `apr_dbm_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database to close |

```c
APU_DECLARE ( void ) apr_dbm_close ( apr_dbm_t * dbm )
```

Close a dbm file previously opened by apr_dbm_open

**Native result:** `void`.

**Call shape [`apr_dbm_close`](../db.lm2#L845):**

```lm2
db\apr_util\dbm_close(input_dbm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-215)

Source: [apr_dbm.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L115) · [apr_dbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L119)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_24b7bb54c796a78b"></a>
## `apr_dbm_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `key` | `apr_datum_t` | The key datum of the record to delete |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_delete ( apr_dbm_t * dbm , apr_datum_t key )
```

Delete a dbm record value by key It is not an error to delete a non-existent record.

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_delete`](../db.lm2#L260):**

```lm2
db\apr_util\dbm_delete(input_dbm input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-232)

Source: [apr_dbm.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L138) · [apr_dbm.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L144)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_edb335f19c671368"></a>
## `apr_dbm_exists`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `key` | `apr_datum_t` | The datum describing a key to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbm_exists ( apr_dbm_t * dbm , apr_datum_t key )
```

Search for a key within the dbm

**Native result:** `int`.

**Call shape [`apr_dbm_exists`](../db.lm2#L272):**

```lm2
db\apr_util\dbm_exists(input_dbm input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-237)

Source: [apr_dbm.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L146) · [apr_dbm.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7f2bb196cb2228e3"></a>
## `apr_dbm_fetch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `key` | `apr_datum_t` | The key datum to find this record |
| `pvalue` | `@apr_datum_t` | The value datum retrieved for this record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_fetch ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t * pvalue )
```

Fetch a dbm record value by key

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_fetch`](../db.lm2#L302):**

```lm2
db\apr_util\dbm_fetch(input_dbm input_key input_pvalue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-220)

Source: [apr_dbm.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L121) · [apr_dbm.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_512008832dec1efe"></a>
## `apr_dbm_firstkey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `pkey` | `@apr_datum_t` | The key datum of the first record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_firstkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

Retrieve the first record key from a dbm

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_firstkey`](../db.lm2#L315):**

```lm2
db\apr_util\dbm_firstkey(input_dbm input_pkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-242)

Source: [apr_dbm.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L153) · [apr_dbm.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L158)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_606fbf4113556aaa"></a>
## `apr_dbm_freedatum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `data` | `apr_datum_t` | The datum to free. |

```c
APU_DECLARE ( void ) apr_dbm_freedatum ( apr_dbm_t * dbm , apr_datum_t data )
```

Proactively toss any memory associated with the apr_datum_t.

**Native result:** `void`.

**Call shape [`apr_dbm_freedatum`](../db.lm2#L248):**

```lm2
db\apr_util\dbm_freedatum(input_dbm input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-252)

Source: [apr_dbm.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L167) · [apr_dbm.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d05e60315cfecc43"></a>
## `apr_dbm_get_usednames`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for allocating used1 and used2. |
| `pathname` | `const_char_ptr` | The path name to generate used-names from. |
| `used1` | `const_char_ptr_ptr` | The first pathname used by the apr_dbm implementation. |
| `used2` | `const_char_ptr_ptr` | The second pathname used by apr_dbm. If only one file is used by the specific implementation, this will be set to NULL. |

```c
APU_DECLARE ( void ) apr_dbm_get_usednames ( apr_pool_t * pool , const char * pathname , const char * * used1 , const char * * used2 )
```

If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

**Native result:** `void`.

**Call shape [`apr_dbm_get_usednames`](../db.lm2#L665):**

```lm2
db\apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-288)

Source: [apr_dbm.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L205) · [apr_dbm.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_97f5c7a50d6273a9"></a>
## `apr_dbm_get_usednames_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for allocating used1 and used2. |
| `type` | `const_char_ptr` | The type of DBM you require info on @see apr_dbm_open_ex |
| `pathname` | `const_char_ptr` | The path name to generate used-names from. |
| `used1` | `const_char_ptr_ptr` | The first pathname used by the apr_dbm implementation. |
| `used2` | `const_char_ptr_ptr` | The second pathname used by apr_dbm. If only one file is used by the specific implementation, this will be set to NULL. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_get_usednames_ex ( apr_pool_t * pool , const char * type , const char * pathname , const char * * used1 , const char * * used2 )
```

If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

**Result:** An error if the specified type is invalid.

**Call shape [`apr_dbm_get_usednames_ex`](../db.lm2#L646):**

```lm2
db\apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-272)

Source: [apr_dbm.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L185) · [apr_dbm.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L199)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0f108be064c1a753"></a>
## `apr_dbm_geterror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `errcode` | `@int` | A DBM-specific value for the error (for logging). If this isn't needed, it may be NULL. |
| `errbuf` | `@char` | Location to store the error text |
| `errbufsize` | `apr_size_t` | The size of the provided buffer |

**LMX result type:** `@char`.

```c
APU_DECLARE ( char * ) apr_dbm_geterror ( apr_dbm_t * dbm , int * errcode , char * errbuf , apr_size_t errbufsize )
```

Report more information when an apr_dbm function fails.

**Result:** The errbuf parameter, for convenience.

**Call shape [`apr_dbm_geterror`](../db.lm2#L340):**

```lm2
db\apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-257)

Source: [apr_dbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L174) · [apr_dbm.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0e2e91b990ac8996"></a>
## `apr_dbm_nextkey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `pkey` | `@apr_datum_t` | The key datum of the next record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_nextkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

Retrieve the next record key from a dbm

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_nextkey`](../db.lm2#L322):**

```lm2
db\apr_util\dbm_nextkey(input_dbm input_pkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-247)

Source: [apr_dbm.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L160) · [apr_dbm.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L165)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fdf570a0e1102c99"></a>
## `apr_dbm_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | The newly opened database |
| `name` | `const_char_ptr` | The dbm file name to open |
| `mode` | `apr_int32_t` | The flag value  APR_DBM_READONLY   open for read-only access APR_DBM_READWRITE  open for read-write access APR_DBM_RWCREATE   open for r/w, create if needed APR_DBM_RWTRUNC    open for r/w, truncate if already there |
| `perm` | `apr_fileperms_t` | Permissions to apply to if created |
| `cntxt` | `@apr_pool_t` | The pool to use when creating the dbm |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open ( apr_dbm_t * * dbm , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

Open a dbm file by file name The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files.

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_open`](../db.lm2#L785):**

```lm2
db\apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-208)

Source: [apr_dbm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L95) · [apr_dbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_44e6098ad66969fb"></a>
## `apr_dbm_open_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | The newly opened database |
| `type` | `const_char_ptr` | The type of the DBM (not all may be available at run time)  db   for Berkeley DB files gdbm for GDBM files ndbm for NDBM files sdbm for SDBM files (always available) default for the default DBM type |
| `name` | `const_char_ptr` | The dbm file name to open |
| `mode` | `apr_int32_t` | The flag value  APR_DBM_READONLY   open for read-only access APR_DBM_READWRITE  open for read-write access APR_DBM_RWCREATE   open for r/w, create if needed APR_DBM_RWTRUNC    open for r/w, truncate if already there |
| `perm` | `apr_fileperms_t` | Permissions to apply to if created |
| `cntxt` | `@apr_pool_t` | The pool to use when creating the dbm |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open_ex ( apr_dbm_t * * dbm , const char * type , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

Open a dbm file by file name and type of DBM The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files. In apr-util 0.9 and 1.x, the type arg was case insensitive. This was highly inefficient, and as of 2.x the dbm name must be provided in the correct case (lower case for all bundled providers)

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_open_ex`](../db.lm2#L812):**

```lm2
db\apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-193)

Source: [apr_dbm.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L61) · [apr_dbm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_759a2985990f25c3"></a>
## `apr_dbm_store`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `key` | `apr_datum_t` | The key datum to store this record by |
| `value` | `apr_datum_t` | The value datum to store in this record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_store ( apr_dbm_t * dbm , apr_datum_t key , apr_datum_t value )
```

Store a dbm record value by key

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_store`](../db.lm2#L287):**

```lm2
db\apr_util\dbm_store(input_dbm input_key input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_dbm.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-226)

Source: [apr_dbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L129) · [apr_dbm.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_dbm.h#L135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f8d951be2bf15aaa"></a>
## `apr_dynamic_fn_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const_char_ptr` | Registry name of the optional function to register or retrieve. † |
| `pfn` | `@apr_opt_fn_t` | Function implementation to expose under the optional-function registry name. † |

```c
APU_DECLARE_NONSTD ( void ) apr_dynamic_fn_register ( const char * szName , apr_opt_fn_t * pfn )
```

**Native result:** `void`.

**Call shape [`apr_dynamic_fn_register`](../os.lm2#L1913):**

```lm2
os\apr_util\dynamic_fn_register(input_szName input_pfn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_hooks.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-384)

Source: [apr_optional.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L60) · [apr_optional.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L61)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_574657af30eabda2"></a>
## `apr_dynamic_fn_retrieve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const_char_ptr` | Registry name of the optional function to register or retrieve. † |

**LMX result type:** `@apr_opt_fn_t`.

```c
APU_DECLARE ( apr_opt_fn_t * ) apr_dynamic_fn_retrieve ( const char * szName )
```

Private function! DO NOT USE!

**Native result:** `apr_opt_fn_t *`.

**Call shape [`apr_dynamic_fn_retrieve`](../os.lm2#L1846):**

```lm2
os\apr_util\dynamic_fn_retrieve(input_szName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_hooks.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-373)

Source: [apr_optional.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L75) · [apr_optional.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional.h#L78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2798b17fcef3bf4"></a>
## `apr_hook_debug_show`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const_char_ptr` | The name of the hook |
| `aszPre` | `const_char_ptr_const_ptr` | All of the functions in the predecessor array |
| `aszSucc` | `const_char_ptr_const_ptr` | All of the functions in the successor array |

```c
APU_DECLARE ( void ) apr_hook_debug_show ( const char * szName , const char * const * aszPre , const char * const * aszSucc )
```

Print all of the information about the current hook. This is used for debugging purposes.

**Native result:** `void`.

**Call shape [`apr_hook_debug_show`](../os.lm2#L1902):**

```lm2
os\apr_util\hook_debug_show(input_szName input_aszPre input_aszSucc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_hooks.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-286)

Source: [apr_hooks.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L337) · [apr_hooks.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L344)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bad3f18a02484903"></a>
## `apr_hook_deregister_all`

### Arguments

No arguments.

```c
APU_DECLARE ( void ) apr_hook_deregister_all ( void )
```

Remove all currently registered functions.

**Native result:** `void`.

**Call shape [`apr_hook_deregister_all`](../os.lm2#L1969):**

```lm2
os\apr_util\hook_deregister_all()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [apr_hooks.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-266)

Source: [apr_hooks.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L348) · [apr_hooks.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L351)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f57e94f41348b69"></a>
## `apr_hook_sort_all`

### Arguments

No arguments.

```c
APU_DECLARE ( void ) apr_hook_sort_all ( void )
```

Sort all of the registered functions for a given hook.

**Native result:** `void`.

**Call shape [`apr_hook_sort_all`](../os.lm2#L1975):**

```lm2
os\apr_util\hook_sort_all()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [apr_hooks.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-244)

Source: [apr_hooks.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L332) · [apr_hooks.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_140d5b89a8157590"></a>
## `apr_hook_sort_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szHookName` | `const_char_ptr` | The name of the Hook the function is registered for |
| `aHooks` | `@@apr_array_header_t` | The array which stores all of the functions for this hook |

```c
APU_DECLARE ( void ) apr_hook_sort_register ( const char * szHookName , apr_array_header_t * * aHooks )
```

Register a hook function to be sorted.

**Native result:** `void`.

**Call shape [`apr_hook_sort_register`](../os.lm2#L1925):**

```lm2
os\apr_util\hook_sort_register(input_szHookName input_aHooks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_hooks.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-229)

Source: [apr_hooks.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L325) · [apr_hooks.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_hooks.h#L330)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4aaa1548f62a4f22"></a>
## `apr_ldap_get_option`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `ldap` | `@LDAP` | The LDAP handle |
| `option` | `int` | The LDAP_OPT_* option to return |
| `outvalue` | `@` | The value returned (if any) |
| `result_err` | `@@apr_ldap_err_t` | The apr_ldap_err_t structure contained detailed results of the operation. |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_get_option ( apr_pool_t * pool , LDAP * ldap , int option , void * outvalue , apr_ldap_err_t * * result_err )
```

APR LDAP get option function

This function gets option values from a given LDAP session if
one was specified. It maps to the native ldap_get_option() function.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Call form `apr_ldap_get_option`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_option.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=en#line-51) · [apr_ldap_stub.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-100)

Source: [apr_ldap_option.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L205) · [apr_ldap_option.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4b413b6d75915493"></a>
## `apr_ldap_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `result_err` | `@@apr_ldap_err_t` | The returned result |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_info ( apr_pool_t * pool , apr_ldap_err_t * * result_err )
```

APR LDAP info function

This function returns a string describing the LDAP toolkit
currently in use. The string is placed inside result_err->reason.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Call form `apr_ldap_info`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_init.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-203) · [apr_ldap_stub.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-66)

Source: [apr_ldap_init.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L146) · [apr_ldap_init.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_48c47bb17372a2ab"></a>
## `apr_ldap_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `ldap` | `@@LDAP` | The LDAP handle |
| `hostname` | `const_char_ptr` | The name of the host to connect to. This can be either a DNS name, or an IP address. |
| `portno` | `int` | The port to connect to |
| `secure` | `int` | The security mode to set |
| `result_err` | `@@apr_ldap_err_t` | The returned result |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_init ( apr_pool_t * pool , LDAP * * ldap , const char * hostname , int portno , int secure , apr_ldap_err_t * * result_err )
```

APR LDAP initialise function

This function is responsible for initialising an LDAP
connection in a toolkit independant way. It does the
job of ldap_init() from the C api.

It handles both the SSL and non-SSL case, and attempts
to hide the complexity setup from the user. This function
assumes that any certificate setup necessary has already
been done.

If SSL or STARTTLS needs to be enabled, and the underlying
toolkit supports it, the following values are accepted for
secure:

APR_LDAP_NONE: No encryption
APR_LDAP_SSL: SSL encryption (ldaps://)
APR_LDAP_STARTTLS: Force STARTTLS on ldap://
The Novell toolkit is only able to set the SSL mode via this
function. To work around this limitation, set the SSL mode here if no
per connection client certificates are present, otherwise set secure
APR_LDAP_NONE here, then set the per connection client certificates,
followed by setting the SSL mode via apr_ldap_set_option(). As Novell
does not support per connection client certificates, this problem is
worked around while still being compatible with other LDAP toolkits.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Call form `apr_ldap_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_init.c:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-147) · [apr_ldap_stub.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-73)

Source: [apr_ldap_init.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L105) · [apr_ldap_init.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L139)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_efbec99ade192405"></a>
## `apr_ldap_is_ldap_url`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const_char_ptr` | The url to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldap_url ( const char * url )
```

Is this URL an ldap url? ldap://

**Native result:** `int`.

**Call shape [`apr_ldap_is_ldap_url`](../os.lm2#L1856):**

```lm2
os\apr_util\ldap_is_ldap_url(input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_ldap_url.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-117)

Source: [apr_ldap_url.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L70) · [apr_ldap_url.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3ed1f46050fa5750"></a>
## `apr_ldap_is_ldapi_url`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const_char_ptr` | The url to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldapi_url ( const char * url )
```

Is this URL an ldap socket url? ldapi://

**Native result:** `int`.

**Call shape [`apr_ldap_is_ldapi_url`](../os.lm2#L1862):**

```lm2
os\apr_util\ldap_is_ldapi_url(input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_ldap_url.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-157)

Source: [apr_ldap_url.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L82) · [apr_ldap_url.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02b19af014b32af1"></a>
## `apr_ldap_is_ldaps_url`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const_char_ptr` | The url to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldaps_url ( const char * url )
```

Is this URL an SSL ldap url? ldaps://

**Native result:** `int`.

**Call shape [`apr_ldap_is_ldaps_url`](../os.lm2#L1868):**

```lm2
os\apr_util\ldap_is_ldaps_url(input_url)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_ldap_url.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-137)

Source: [apr_ldap_url.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L76) · [apr_ldap_url.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2024a8a47aa497c8"></a>
## `apr_ldap_rebind_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `ld` | `@LDAP` | The LDAP connectionhandle |
| `bindDN` | `const_char_ptr` | The bind DN to be used for any binds while chasing referrals on this ldap connection. |
| `bindPW` | `const_char_ptr` | The bind Password to be used for any binds while chasing referrals on this ldap connection. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_add ( apr_pool_t * pool , LDAP * ld , const char * bindDN , const char * bindPW )
```

APR LDAP rebind_add function

This function creates a cross reference entry for the specified ldap
connection. The rebind callback function will look up this ldap
connection so it can retrieve the bindDN and bindPW for use in any
binds while referrals are being chased.

This function will add the callback to the LDAP handle passed in.

A cleanup is registered within the pool provided to remove this
entry when the pool is removed. Alternatively apr_ldap_rebind_remove()
can be called to explicitly remove the entry at will.

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Call form `apr_ldap_rebind_add`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_rebind.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-98) · [apr_ldap_stub.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-126)

Source: [apr_ldap_rebind.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L54) · [apr_ldap_rebind.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L75)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d00e96a31030c5e"></a>
## `apr_ldap_rebind_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | Pool to use when creating the xref_lock. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_init ( apr_pool_t * pool )
```

APR LDAP initialize rebind lock

This function creates the lock for controlling access to the xref list..

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Call form `apr_ldap_rebind_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_rebind.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-76) · [apr_ldap_stub.c:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-120)

Source: [apr_ldap_rebind.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L45) · [apr_ldap_rebind.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e1f4fa297c19e7b4"></a>
## `apr_ldap_rebind_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ld` | `@LDAP` | The LDAP connectionhandle |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_remove ( LDAP * ld )
```

APR LDAP rebind_remove function

This function removes the rebind cross reference entry for the
specified ldap connection.

If not explicitly removed, this function will be called automatically
when the pool is cleaned up.

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Call form `apr_ldap_rebind_remove`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_rebind.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-156) · [apr_ldap_stub.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-135)

Source: [apr_ldap_rebind.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L80) · [apr_ldap_rebind.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_rebind.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d6016c025484b8a"></a>
## `apr_ldap_set_option`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `ldap` | `@LDAP` | The LDAP handle |
| `option` | `int` | The LDAP_OPT_* option to set |
| `invalue` | `const_void_ptr` | The value to set |
| `result_err` | `@@apr_ldap_err_t` | The apr_ldap_err_t structure contained detailed results of the operation. |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_set_option ( apr_pool_t * pool , LDAP * ldap , int option , const void * invalue , apr_ldap_err_t * * result_err )
```

APR LDAP set option function

This function sets option values to a given LDAP session if
one was specified. It maps to the native ldap_set_option() function.

Where an option is not supported by an LDAP toolkit, this function
will try and apply legacy functions to achieve the same effect,
depending on the platform.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Call form `apr_ldap_set_option`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_option.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=en#line-89) · [apr_ldap_stub.c:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-110)

Source: [apr_ldap_option.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L223) · [apr_ldap_option.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_option.h#L239)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_91fcfa5753909a00"></a>
## `apr_ldap_ssl_deinit`

### Arguments

No arguments.

```c
APU_DECLARE_LDAP ( int ) apr_ldap_ssl_deinit ( void )
```

APR LDAP SSL De-Initialise function

This function tears down any SSL certificate setup previously
set using apr_ldap_ssl_init(). It should be called to clean
up if a graceful restart of a service is attempted.
currently we do not check whether apr_ldap_ssl_init()
has been called first - we probably should.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Call form `apr_ldap_ssl_deinit`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_init.c:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-116) · [apr_ldap_stub.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-93)

Source: [apr_ldap_init.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L94) · [apr_ldap_init.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7a3cacdf1c29c9b0"></a>
## `apr_ldap_ssl_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `cert_auth_file` | `const_char_ptr` | The name of the certificate to use, can be NULL |
| `cert_file_type` | `int` | The type of certificate specified. See the apr_ldap_set_option() APR_LDAP_OPT_TLS_CERT option for details. |
| `result_err` | `@@apr_ldap_err_t` | The returned result |

```c
APU_DECLARE_LDAP ( int ) apr_ldap_ssl_init ( apr_pool_t * pool , const char * cert_auth_file , int cert_file_type , apr_ldap_err_t * * result_err )
```

APR LDAP SSL Initialise function

This function initialises SSL on the underlying LDAP toolkit
if this is necessary.

If a CA certificate is provided, this is set, however the setting
of certificates via this method has been deprecated and will be removed in
APR v2.0.

The apr_ldap_set_option() function with the APR_LDAP_OPT_TLS_CERT option
should be used instead to set certificates.

If SSL support is not available on this platform, or a problem
was encountered while trying to set the certificate, the function
will return APR_EGENERAL. Further LDAP specific error information
can be found in result_err.

**Native result:** `APU_DECLARE_LDAP ( int )`.

**Call form `apr_ldap_ssl_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation — source variants:** [apr_ldap_init.c:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-59) · [apr_ldap_stub.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-84)

Source: [apr_ldap_init.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L66) · [apr_ldap_init.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_init.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9a39d891d8398ac"></a>
## `apr_ldap_url_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `url_in` | `const_char_ptr` | The URL to parse |
| `ludpp` | `@@apr_ldap_url_desc_t` | The structure to return the exploded URL |
| `result_err` | `@@apr_ldap_err_t` | The result structure of the operation |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

Parse an LDAP URL.

**Native result:** `int`.

**Call shape [`apr_ldap_url_parse`](../os.lm2#L1942):**

```lm2
os\apr_util\ldap_url_parse(input_pool input_url_in input_ludpp input_result_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_ldap_url.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-582)

Source: [apr_ldap_url.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L100) · [apr_ldap_url.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L107)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bec7663d376d29b6"></a>
## `apr_ldap_url_parse_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `url_in` | `const_char_ptr` | The URL to parse |
| `ludpp` | `@@apr_ldap_url_desc_t` | The structure to return the exploded URL |
| `result_err` | `@@apr_ldap_err_t` | The result structure of the operation |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse_ext ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

Parse an LDAP URL.

**Native result:** `int`.

**Call shape [`apr_ldap_url_parse_ext`](../os.lm2#L1951):**

```lm2
os\apr_util\ldap_url_parse_ext(input_pool input_url_in input_ludpp input_result_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_ldap_url.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-259)

Source: [apr_ldap_url.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L88) · [apr_ldap_url.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_ldap_url.h#L95)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e62a922beaef536"></a>
## `apr_md4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD4_DIGESTSIZE` | The MD4 digest |
| `input` | `const_uchar_ptr` | message block to use |
| `inputLen` | `apr_size_t` | The length of the message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4 ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , const unsigned char * input , apr_size_t inputLen )
```

MD4 digest computation

**Native result:** `apr_status_t`.

**Call shape [`apr_md4`](../hash.lm2#L305):**

```lm2
hash\apr_util\md4(input_digest input_input input_inputLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md4.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-280)

Source: [apr_md4.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L120) · [apr_md4.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14fdb0e8c57c6028"></a>
## `apr_md4_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD4_DIGESTSIZE` | The final MD4 digest |
| `context` | `@apr_md4_ctx_t` | The MD4 content we are finalizing. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_final ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , apr_md4_ctx_t * context )
```

MD4 finalization. Ends an MD4 message-digest operation, writing the message digest and zeroing the context

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_final`](../hash.lm2#L318):**

```lm2
hash\apr_util\md4_final(input_digest input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md4.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-246)

Source: [apr_md4.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L110) · [apr_md4.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c98dc22cfc652bad"></a>
## `apr_md4_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | The MD4 context to initialize. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_init ( apr_md4_ctx_t * context )
```

MD4 Initialize. Begins an MD4 operation, writing a new context.

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_init`](../hash.lm2#L423):**

```lm2
hash\apr_util\md4_init(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md4.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-114)

Source: [apr_md4.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L80) · [apr_md4.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L84)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3b3cf4cec83b1962"></a>
## `apr_md4_set_xlate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | The MD4 content to set the translation for. |
| `xlate` | `@apr_xlate_t` | The translation handle to use for this MD4 context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_set_xlate ( apr_md4_ctx_t * context , apr_xlate_t * xlate )
```

MDr4 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_set_xlate`](../hash.lm2#L232):**

```lm2
hash\apr_util\md4_set_xlate(input_context input_xlate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md4.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-136)

Source: [apr_md4.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L87) · [apr_md4.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_55407dfe1f9da87b"></a>
## `apr_md4_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | The MD4 content to update. |
| `input` | `const_uchar_ptr` | next message block to update |
| `inputLen` | `apr_size_t` | The length of the next message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_update ( apr_md4_ctx_t * context , const unsigned char * input , apr_size_t inputLen )
```

MD4 block update operation. Continue an MD4 message-digest operation, processing another message block, and updating the context.

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_update`](../hash.lm2#L218):**

```lm2
hash\apr_util\md4_update(input_context input_input input_inputLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md4.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-160)

Source: [apr_md4.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L99) · [apr_md4.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md4.h#L106)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1ab1e4ac11333a53"></a>
## `apr_md5`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD5_DIGESTSIZE` | The final MD5 digest |
| `input` | `const_void_ptr` | The message block to use |
| `inputLen` | `apr_size_t` | The length of the message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5 ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , const void * input , apr_size_t inputLen )
```

MD5 in one step

**Native result:** `apr_status_t`.

**Call shape [`apr_md5`](../hash.lm2#L333):**

```lm2
hash\apr_util\md5(input_digest input_input input_inputLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md5.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-321)

Source: [apr_md5.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L122) · [apr_md5.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L128)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1675876de42f295f"></a>
## `apr_md5_encode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `password` | `const_char_ptr` | The password to encode |
| `salt` | `const_char_ptr` | The salt string to use for the encoding |
| `result` | `@char` | The string to store the encoded password in |
| `nbytes` | `apr_size_t` | The size of the result buffer |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_encode ( const char * password , const char * salt , char * result , apr_size_t nbytes )
```

Encode a password using an MD5 algorithm

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_encode`](../hash.lm2#L118):**

```lm2
hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md5.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-504)

Source: [apr_md5.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L132) · [apr_md5.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L139)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a44d7ef737ab2cb6"></a>
## `apr_md5_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `unsigned_char_array_APR_MD5_DIGESTSIZE` | The final MD5 digest |
| `context` | `@apr_md5_ctx_t` | The MD5 content we are finalizing. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_final ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , apr_md5_ctx_t * context )
```

MD5 finalization. Ends an MD5 message-digest operation, writing the message digest and zeroing the context

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_final`](../hash.lm2#L346):**

```lm2
hash\apr_util\md5_final(input_digest input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md5.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-288)

Source: [apr_md5.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L113) · [apr_md5.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L119)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cb9b413e34888401"></a>
## `apr_md5_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | The MD5 context to initialize. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_init ( apr_md5_ctx_t * context )
```

MD5 Initialize. Begins an MD5 operation, writing a new context.

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_init`](../hash.lm2#L434):**

```lm2
hash\apr_util\md5_init(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md5.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-145)

Source: [apr_md5.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L87) · [apr_md5.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_234d00a809100534"></a>
## `apr_md5_set_xlate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | The MD5 content to set the translation for. |
| `xlate` | `@apr_xlate_t` | The translation handle to use for this MD5 context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_set_xlate ( apr_md5_ctx_t * context , apr_xlate_t * xlate )
```

MD5 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_set_xlate`](../hash.lm2#L262):**

```lm2
hash\apr_util\md5_set_xlate(input_context input_xlate)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md5.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-163)

Source: [apr_md5.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L93) · [apr_md5.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L99)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f3ad172afc5d1165"></a>
## `apr_md5_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | The MD5 content to update. |
| `input` | `const_void_ptr` | next message block to update |
| `inputLen` | `apr_size_t` | The length of the next message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_update ( apr_md5_ctx_t * context , const void * input , apr_size_t inputLen )
```

MD5 block update operation. Continue an MD5 message-digest operation, processing another message block, and updating the context.

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_update`](../hash.lm2#L248):**

```lm2
hash\apr_util\md5_update(input_context input_input input_inputLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_md5.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-278)

Source: [apr_md5.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L102) · [apr_md5.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L109)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95b2ceac299340d7"></a>
## `apr_memcache_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const_apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Adds value by key on the server

**Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
already exists on the server.

**Call shape [`apr_memcache_add`](../db.lm2#L487):**

```lm2
db\apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-706)

Source: [apr_memcache.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L298) · [apr_memcache.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L309)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc65b67bace5e8c0"></a>
## `apr_memcache_add_multget_key`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data_pool` | `@apr_pool_t` | pool from where the hash and their items are created from |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `values` | `@@apr_hash_t` | hash of keys and values that this key will be added to |

```c
APU_DECLARE ( void ) apr_memcache_add_multget_key ( apr_pool_t * data_pool , const char * key , apr_hash_t * * values )
```

Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created

**Native result:** `void`.

**Call shape [`apr_memcache_add_multget_key`](../db.lm2#L679):**

```lm2
db\apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1147)

Source: [apr_memcache.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L255) · [apr_memcache.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L263)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_92aa75cf9e6612c8"></a>
## `apr_memcache_add_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `server` | `@apr_memcache_server_t` | Server to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add_server ( apr_memcache_t * mc , apr_memcache_server_t * server )
```

Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

**Native result:** `apr_status_t`.

warning: Changing servers after startup may cause keys to go to
different servers.

**Call shape [`apr_memcache_add_server`](../db.lm2#L542):**

```lm2
db\apr_util\memcache_add_server(input_mc input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-132)

Source: [apr_memcache.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L164) · [apr_memcache.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_64982c7826ce7213"></a>
## `apr_memcache_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to use |
| `max_servers` | `apr_uint16_t` | maximum number of servers |
| `flags` | `apr_uint32_t` | Not currently used |
| `mc` | `@@apr_memcache_t` | location of the new memcache client object |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_memcache_t * * mc )
```

Creates a new memcached client object

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_create`](../db.lm2#L598):**

```lm2
db\apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-448)

Source: [apr_memcache.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L225) · [apr_memcache.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L232)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_603189dd797aa704"></a>
## `apr_memcache_decr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `n` | `apr_int32_t` | number to decrement by |
| `new_value` | `@apr_uint32_t` | new value after decrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_decr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * new_value )
```

Decrements a value

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_decr`](../db.lm2#L401):**

```lm2
db\apr_util\memcache_decr(input_mc input_key input_n input_new_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1043)

Source: [apr_memcache.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L355) · [apr_memcache.h:362](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7da03f3e2e1c21e3"></a>
## `apr_memcache_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `timeout` | `apr_uint32_t` | time for the delete to stop other clients from adding |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_delete ( apr_memcache_t * mc , const char * key , apr_uint32_t timeout )
```

Deletes a key from a server

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_delete`](../db.lm2#L448):**

```lm2
db\apr_util\memcache_delete(input_mc input_key input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-889)

Source: [apr_memcache.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L333) · [apr_memcache.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L339)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_77abd9a50fb77688"></a>
## `apr_memcache_disable_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `ms` | `@apr_memcache_server_t` | Server to Disable |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_disable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

Disable a Server

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_disable_server`](../db.lm2#L523):**

```lm2
db\apr_util\memcache_disable_server(input_mc input_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-283)

Source: [apr_memcache.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L196) · [apr_memcache.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L201)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29c17075638c577f"></a>
## `apr_memcache_enable_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `ms` | `@apr_memcache_server_t` | Server to Activate |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_enable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

Enables a Server for use again

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_enable_server`](../db.lm2#L530):**

```lm2
db\apr_util\memcache_enable_server(input_mc input_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-271)

Source: [apr_memcache.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L187) · [apr_memcache.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L192)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_456f4df0fd1e0324"></a>
## `apr_memcache_find_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `host` | `const_char_ptr` | Hostname of the server |
| `port` | `apr_port_t` | Port of the server |

**LMX result type:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server ( apr_memcache_t * mc , const char * host , apr_port_t port )
```

Finds a Server object based on a hostname/port pair

**Result:** Server with matching Hostname and Port, or NULL if none was found.

**Call shape [`apr_memcache_find_server`](../db.lm2#L433):**

```lm2
db\apr_util\memcache_find_server(input_mc input_host input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-210)

Source: [apr_memcache.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L176) · [apr_memcache.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L183)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2b6d3fc64f9f5bce"></a>
## `apr_memcache_find_server_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `hash` | `const_apr_uint32_t` | Hashed value of a Key |

**LMX result type:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash ( apr_memcache_t * mc , const apr_uint32_t hash )
```

Picks a server based on a hash

**Result:** server that controls specified hash

see: apr_memcache_hash

**Call shape [`apr_memcache_find_server_hash`](../db.lm2#L384):**

```lm2
db\apr_util\memcache_find_server_hash(input_mc input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-149)

Source: [apr_memcache.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L147) · [apr_memcache.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L154)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d170f44d549ae52"></a>
## `apr_memcache_find_server_hash_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `mc` | `@apr_memcache_t` | Cache-client server pool from which the key hash selects a server. † |
| `hash` | `const_apr_uint32_t` | Hash of the cache key used to select a server. † |

**LMX result type:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash_default ( void * baton , apr_memcache_t * mc , const apr_uint32_t hash )
```

server selection compatible with the standard Perl Client.

**Native result:** `apr_memcache_server_t *`.

**Call shape [`apr_memcache_find_server_hash_default`](../db.lm2#L236):**

```lm2
db\apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-160)

Source: [apr_memcache.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L157) · [apr_memcache.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7faa0608d08e93a9"></a>
## `apr_memcache_getp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `p` | `@apr_pool_t` | Pool to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@@char` | location of the allocated value |
| `len` | `@apr_size_t` | length of data at baton |
| `flags` | `@apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_getp ( apr_memcache_t * mc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

Gets a value from the server, allocating the value out of p

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_getp`](../db.lm2#L563):**

```lm2
db\apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-757)

Source: [apr_memcache.h:237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L237) · [apr_memcache.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8c3eacb21d55add6"></a>
## `apr_memcache_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `data` | `const_char_ptr` | Data to be hashed |
| `data_len` | `const_apr_size_t` | Length of the data to use |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash ( apr_memcache_t * mc , const char * data , const apr_size_t data_len )
```

Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old memcached clients.

**Result:** crc32 hash of data

**Call shape [`apr_memcache_hash`](../db.lm2#L465):**

```lm2
db\apr_util\memcache_hash(input_mc input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-566)

Source: [apr_memcache.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L121) · [apr_memcache.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L129)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_794037e333283ba7"></a>
## `apr_memcache_hash_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const_char_ptr` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const_apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

Pure CRC32 Hash. Used by some clients.

**Native result:** `apr_uint32_t`.

**Call shape [`apr_memcache_hash_crc32`](../db.lm2#L213):**

```lm2
db\apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-542)

Source: [apr_memcache.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L133) · [apr_memcache.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L136)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9653edc442fba7e"></a>
## `apr_memcache_hash_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const_char_ptr` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const_apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

hash compatible with the standard Perl Client.

**Native result:** `apr_uint32_t`.

**Call shape [`apr_memcache_hash_default`](../db.lm2#L221):**

```lm2
db\apr_util\memcache_hash_default(input_baton input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-556)

Source: [apr_memcache.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L140) · [apr_memcache.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L143)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85cb906e34078fa8"></a>
## `apr_memcache_incr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `n` | `apr_int32_t` | number to increment by |
| `nv` | `@apr_uint32_t` | new value after incrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_incr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * nv )
```

Increments a value

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_incr`](../db.lm2#L417):**

```lm2
db\apr_util\memcache_incr(input_mc input_key input_n input_nv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1028)

Source: [apr_memcache.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L343) · [apr_memcache.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L350)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b2fee75698c739e2"></a>
## `apr_memcache_multgetp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `temp_pool` | `@apr_pool_t` | Pool used for temporary allocations. May be cleared inside this call. |
| `data_pool` | `@apr_pool_t` | Pool used to allocate data for the returned values. |
| `values` | `@apr_hash_t` | hash of apr_memcache_value_t keyed by strings, contains the result of the multiget call. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_multgetp ( apr_memcache_t * mc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )
```

Gets multiple values from the server, allocating the values out of p

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_multgetp`](../db.lm2#L581):**

```lm2
db\apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1206)

Source: [apr_memcache.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L267) · [apr_memcache.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L277)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_72ee629275c2064b"></a>
## `apr_memcache_replace`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const_apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_replace ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Replaces value by key on the server

**Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
did not exist on the server.

**Call shape [`apr_memcache_replace`](../db.lm2#L499):**

```lm2
db\apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-721)

Source: [apr_memcache.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L316) · [apr_memcache.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L327)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b395613eb883ed7"></a>
## `apr_memcache_server_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to use |
| `host` | `const_char_ptr` | hostname of the server |
| `port` | `apr_port_t` | port of the server |
| `min` | `apr_uint32_t` | minimum number of client sockets to open |
| `smax` | `apr_uint32_t` | soft maximum number of client connections to open |
| `max` | `apr_uint32_t` | hard maximum number of client connections |
| `ttl` | `apr_uint32_t` | time to live in microseconds of a client connection |
| `ns` | `@@apr_memcache_server_t` | location of the new server object |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_memcache_server_t * * ns )
```

Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

**Native result:** `apr_status_t`.

see: apr_reslist_create

**Call shape [`apr_memcache_server_create`](../db.lm2#L623):**

```lm2
db\apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-399)

Source: [apr_memcache.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L204) · [apr_memcache.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L217)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7c4ba6470f4f3f72"></a>
## `apr_memcache_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const_apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time in seconds for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_set ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Sets a value by key on the server

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_set`](../db.lm2#L510):**

```lm2
db\apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-691)

Source: [apr_memcache.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L282) · [apr_memcache.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8980fbd56ecd6fa2"></a>
## `apr_memcache_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ms` | `@apr_memcache_server_t` | server to query |
| `p` | `@apr_pool_t` | Pool to allocate answer from |
| `stats` | `@@apr_memcache_stats_t` | location of the new statistics structure |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_stats ( apr_memcache_server_t * ms , apr_pool_t * p , apr_memcache_stats_t * * stats )
```

Query a server for statistics

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_stats`](../db.lm2#L355):**

```lm2
db\apr_util\memcache_stats(input_ms input_p input_stats)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1687)

Source: [apr_memcache.h:427](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L427) · [apr_memcache.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L433)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_04c4c2555bbefdf2"></a>
## `apr_memcache_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ms` | `@apr_memcache_server_t` | server to query |
| `p` | `@apr_pool_t` | Pool to allocate answer from |
| `baton` | `@@char` | location to store server version string |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_version ( apr_memcache_server_t * ms , apr_pool_t * p , char * * baton )
```

Query a server's version

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_version`](../db.lm2#L370):**

```lm2
db\apr_util\memcache_version(input_ms input_p input_baton)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_memcache.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1059)

Source: [apr_memcache.h:367](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L367) · [apr_memcache.h:374](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_memcache.h#L374)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9e37ab8e8043b221"></a>
## `apr_optional_hook_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const_char_ptr` | The name of the hook |
| `pfn` | `apr_optional_hook_add_pfn_callback` | A pointer to a function that will be called |
| `aszPre` | `const_char_ptr_const_ptr` | a NULL-terminated array of strings that name modules whose hooks should precede this one |
| `aszSucc` | `const_char_ptr_const_ptr` | a NULL-terminated array of strings that name modules whose hooks should succeed this one |
| `nOrder` | `int` | an integer determining order before honouring aszPre and aszSucc (for example HOOK_MIDDLE) |

```c
APU_DECLARE ( void ) apr_optional_hook_add ( const char * szName , void ( * pfn ) ( void ) , const char * const * aszPre , const char * const * aszSucc , int nOrder )
```

Function to implement the APR_OPTIONAL_HOOK Macro

**Native result:** `void`.

see: APR_OPTIONAL_HOOK

**Call shape [`apr_optional_hook_add`](../os.lm2#L1888):**

```lm2
os\apr_util\optional_hook_add(input_szName input_pfn input_aszPre input_aszSucc input_nOrder)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_hooks.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-339)

Source: [apr_optional_hooks.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L35) · [apr_optional_hooks.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L48)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_46f0e26ed0b5aefd"></a>
## `apr_optional_hook_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const_char_ptr` | - the name of the function |

**LMX result type:** `@apr_array_header_t`.

```c
APU_DECLARE ( apr_array_header_t * ) apr_optional_hook_get ( const char * szName )
```

**Result:** the hook structure for a given hook

**Call shape [`apr_optional_hook_get`](../os.lm2#L1836):**

```lm2
os\apr_util\optional_hook_get(input_szName)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_hooks.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-324)

Source: [apr_optional_hooks.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L69) · [apr_optional_hooks.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_optional_hooks.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a8a5d9888e0f0ac"></a>
## `apr_password_validate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `passwd` | `const_char_ptr` | The password to validate |
| `hash` | `const_char_ptr` | The password to validate against |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_password_validate ( const char * passwd , const char * hash )
```

Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it. On platforms that don't support crypt(3), this falls back to a clear text string comparison.

**Native result:** `apr_status_t`.

**Call shape [`apr_password_validate`](../hash.lm2#L91):**

```lm2
hash\apr_util\password_validate(input_passwd input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_passwd.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=en#line-192)

Source: [apr_md5.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L157) · [apr_md5.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_md5.h#L167)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_878aec08cbfda9c7"></a>
## `apr_queue_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@@apr_queue_t` | The new queue |
| `queue_capacity` | `uint` | maximum size of the queue |
| `a` | `@apr_pool_t` | pool to allocate queue from |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_create ( apr_queue_t * * queue , unsigned int queue_capacity , apr_pool_t * a )
```

create a FIFO queue

**Native result:** `apr_status_t`.

**Call shape [`apr_queue_create`](../seq.lm2#L1911):**

```lm2
seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-101)

Source: [apr_queue.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L49) · [apr_queue.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L55)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ccd478834ba21042"></a>
## `apr_queue_interrupt_all`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_interrupt_all ( apr_queue_t * queue )
```

interrupt all the threads blocking on this queue.

**Native result:** `apr_status_t`.

**Call shape [`apr_queue_interrupt_all`](../seq.lm2#L2093):**

```lm2
seq\apr_util\queue_interrupt_all(input_queue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-362)

Source: [apr_queue.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L115) · [apr_queue.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L120)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cdbe1f6b87177fbf"></a>
## `apr_queue_pop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_pop ( apr_queue_t * queue , void * * data )
```

pop/get an object from the queue, blocking if the queue is already empty

**Result:** APR_EINTR the blocking was interrupted (try again)
APR_EOF if the queue has been terminated
APR_SUCCESS on a successful pop

**Call shape [`apr_queue_pop`](../seq.lm2#L1811):**

```lm2
seq\apr_util\queue_pop(input_queue input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-261)

Source: [apr_queue.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L70) · [apr_queue.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L79)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1b945eb1c646749e"></a>
## `apr_queue_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_push ( apr_queue_t * queue , void * data )
```

push/add an object to the queue, blocking if the queue is already full

**Result:** APR_EINTR the blocking was interrupted (try again)
APR_EOF the queue has been terminated
APR_SUCCESS on a successful push

**Call shape [`apr_queue_push`](../seq.lm2#L1787):**

```lm2
seq\apr_util\queue_push(input_queue input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-148)

Source: [apr_queue.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L59) · [apr_queue.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L68)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abec617f584ee888"></a>
## `apr_queue_size`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |

**LMX result type:** `uint`.

```c
APU_DECLARE ( unsigned int ) apr_queue_size ( apr_queue_t * queue )
```

returns the size of the queue.

**Result:** the size of the queue

warning: this is not threadsafe, and is intended for reporting/monitoring
of the queue.

**Call shape [`apr_queue_size`](../seq.lm2#L2110):**

```lm2
seq\apr_util\queue_size(input_queue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-251)

Source: [apr_queue.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L105) · [apr_queue.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ac23af31f64b6cf7"></a>
## `apr_queue_term`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_term ( apr_queue_t * queue )
```

terminate the queue, sending an interrupt to all the blocking threads

**Native result:** `apr_status_t`.

**Call shape [`apr_queue_term`](../seq.lm2#L2099):**

```lm2
seq\apr_util\queue_term(input_queue)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-379)

Source: [apr_queue.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L122) · [apr_queue.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L128)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a50a9805998f358"></a>
## `apr_queue_trypop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypop ( apr_queue_t * queue , void * * data )
```

pop/get an object to the queue, returning immediately if the queue is empty

**Result:** APR_EINTR the blocking operation was interrupted (try again)
APR_EAGAIN the queue is empty
APR_EOF the queue has been terminated
APR_SUCCESS on a successful pop

**Call shape [`apr_queue_trypop`](../seq.lm2#L1820):**

```lm2
seq\apr_util\queue_trypop(input_queue input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-325)

Source: [apr_queue.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L93) · [apr_queue.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L103)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1db793b2cc6401a6"></a>
## `apr_queue_trypush`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypush ( apr_queue_t * queue , void * data )
```

push/add an object to the queue, returning immediately if the queue is full

**Result:** APR_EINTR the blocking operation was interrupted (try again)
APR_EAGAIN the queue is full
APR_EOF the queue has been terminated
APR_SUCCESS on a successful push

**Call shape [`apr_queue_trypush`](../seq.lm2#L1796):**

```lm2
seq\apr_util\queue_trypush(input_queue input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_queue.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-211)

Source: [apr_queue.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L81) · [apr_queue.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_queue.h#L91)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02111ffbc879e844"></a>
## `apr_redis_add_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `server` | `@apr_redis_server_t` | Server to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_add_server ( apr_redis_t * rc , apr_redis_server_t * server )
```

Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

**Native result:** `apr_status_t`.

warning: Changing servers after startup may cause keys to go to
different servers.

**Call shape [`apr_redis_add_server`](../db.lm2#L17055):**

```lm2
db\redis\apr_util\redis_add_server(input_rc input_server)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-143)

Source: [apr_redis.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L176) · [apr_redis.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L184)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0e1566f5fa06fc1"></a>
## `apr_redis_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to use |
| `max_servers` | `apr_uint16_t` | maximum number of servers |
| `flags` | `apr_uint32_t` | Not currently used |
| `rc` | `@@apr_redis_t` | location of the new redis client object |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_create ( apr_pool_t * p , apr_uint16_t max_servers , apr_uint32_t flags , apr_redis_t * * rc )
```

Creates a new redisd client object

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_create`](../db.lm2#L16792):**

```lm2
db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-483)

Source: [apr_redis.h:239](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L239) · [apr_redis.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L246)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa565f194e81e59"></a>
## `apr_redis_decr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `inc` | `apr_int32_t` | number to decrement by |
| `new_value` | `@apr_uint32_t` | new value after decrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_decr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

Decrements a value

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_decr`](../db.lm2#L16888):**

```lm2
db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1403)

Source: [apr_redis.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L339) · [apr_redis.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L346)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58d75b1a88e7f02f"></a>
## `apr_redis_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `timeout` | `apr_uint32_t` | time for the delete to stop other clients from adding |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_delete ( apr_redis_t * rc , const char * key , apr_uint32_t timeout )
```

Deletes a key from a server

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_delete`](../db.lm2#L16928):**

```lm2
db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1030)

Source: [apr_redis.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L298) · [apr_redis.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L304)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a3d190135de4c7e"></a>
## `apr_redis_disable_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `rs` | `@apr_redis_server_t` | Server to Disable |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_disable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

Disable a Server

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_disable_server`](../db.lm2#L17036):**

```lm2
db\redis\apr_util\redis_disable_server(input_rc input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-297)

Source: [apr_redis.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L208) · [apr_redis.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L213)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_adb2913a005881ce"></a>
## `apr_redis_enable_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `rs` | `@apr_redis_server_t` | Server to Activate |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_enable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

Enables a Server for use again

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_enable_server`](../db.lm2#L17043):**

```lm2
db\redis\apr_util\redis_enable_server(input_rc input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-285)

Source: [apr_redis.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L199) · [apr_redis.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L204)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6c9ccb4c518c0e89"></a>
## `apr_redis_find_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `host` | `const_char_ptr` | Hostname of the server |
| `port` | `apr_port_t` | Port of the server |

**LMX result type:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server ( apr_redis_t * rc , const char * host , apr_port_t port )
```

Finds a Server object based on a hostname/port pair

**Result:** Server with matching Hostname and Port, or NULL if none was found.

**Call shape [`apr_redis_find_server`](../db.lm2#L16913):**

```lm2
db\redis\apr_util\redis_find_server(input_rc input_host input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-219)

Source: [apr_redis.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L188) · [apr_redis.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L195)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ea96f1bf90f2e84"></a>
## `apr_redis_find_server_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `hash` | `const_apr_uint32_t` | Hashed value of a Key |

**LMX result type:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash ( apr_redis_t * rc , const apr_uint32_t hash )
```

Picks a server based on a hash

**Result:** server that controls specified hash

see: apr_redis_hash

**Call shape [`apr_redis_find_server_hash`](../db.lm2#L16871):**

```lm2
db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-158)

Source: [apr_redis.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L159) · [apr_redis.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L166)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a13472fb8435ba91"></a>
## `apr_redis_find_server_hash_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `rc` | `@apr_redis_t` | Cache-client server pool from which the key hash selects a server. † |
| `hash` | `const_apr_uint32_t` | Hash of the cache key used to select a server. † |

**LMX result type:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash_default ( void * baton , apr_redis_t * rc , const apr_uint32_t hash )
```

server selection compatible with the standard Perl Client.

**Native result:** `apr_redis_server_t *`.

**Call shape [`apr_redis_find_server_hash_default`](../db.lm2#L16775):**

```lm2
db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-169)

Source: [apr_redis.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L169) · [apr_redis.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f21095fc223f0872"></a>
## `apr_redis_getp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `p` | `@apr_pool_t` | Pool to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@@char` | location of the allocated value |
| `len` | `@apr_size_t` | length of data at baton |
| `flags` | `@apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_getp ( apr_redis_t * rc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

Gets a value from the server, allocating the value out of p

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_getp`](../db.lm2#L17006):**

```lm2
db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-938)

Source: [apr_redis.h:251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L251) · [apr_redis.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L261)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b24fb25c54aac5c7"></a>
## `apr_redis_hash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `data` | `const_char_ptr` | Data to be hashed |
| `data_len` | `const_apr_size_t` | Length of the data to use |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash ( apr_redis_t * rc , const char * data , const apr_size_t data_len )
```

Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old redisd clients.

**Result:** crc32 hash of data

**Call shape [`apr_redis_hash`](../db.lm2#L16945):**

```lm2
db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-603)

Source: [apr_redis.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L133) · [apr_redis.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L141)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4505ddcc0ec4daa8"></a>
## `apr_redis_hash_crc32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const_char_ptr` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const_apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

Pure CRC32 Hash. Used by some clients.

**Native result:** `apr_uint32_t`.

**Call shape [`apr_redis_hash_crc32`](../db.lm2#L16752):**

```lm2
db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-579)

Source: [apr_redis.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L145) · [apr_redis.h:148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L148)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_960531d96badc468"></a>
## `apr_redis_hash_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const_char_ptr` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const_apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

hash compatible with the standard Perl Client.

**Native result:** `apr_uint32_t`.

**Call shape [`apr_redis_hash_default`](../db.lm2#L16760):**

```lm2
db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-593)

Source: [apr_redis.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L152) · [apr_redis.h:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L155)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ef8ec22de442f1ba"></a>
## `apr_redis_incr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `inc` | `apr_int32_t` | number to increment by |
| `new_value` | `@apr_uint32_t` | new value after incrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_incr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

Increments a value

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_incr`](../db.lm2#L16897):**

```lm2
db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1397)

Source: [apr_redis.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L328) · [apr_redis.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_38172d803dec10d1"></a>
## `apr_redis_info`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@apr_redis_server_t` | server to query |
| `p` | `@apr_pool_t` | Pool to allocate answer from |
| `baton` | `@@char` | location to store server INFO response string |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_info ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )
```

Query a server's INFO

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_info`](../db.lm2#L16849):**

```lm2
db\redis\apr_util\redis_info(input_rs input_p input_baton)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1159)

Source: [apr_redis.h:318](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L318) · [apr_redis.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L324)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6263fa623c9a745"></a>
## `apr_redis_multgetp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `temp_pool` | `@apr_pool_t` | Pool used for temporary allocations. May be cleared inside this call. |
| `data_pool` | `@apr_pool_t` | Pool used to allocate data for the returned values. |
| `values` | `@apr_hash_t` | hash of apr_redis_value_t keyed by strings, contains the result of the multiget call. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_multgetp ( apr_redis_t * rc , apr_pool_t * temp_pool , apr_pool_t * data_pool , apr_hash_t * values )
```

Gets multiple values from the server, allocating the values out of p

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_multgetp`](../db.lm2#L17023):**

```lm2
db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1409)

Source: [apr_redis.h:358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L358) · [apr_redis.h:368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_11ab2d4c063bdbd4"></a>
## `apr_redis_ping`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@apr_redis_server_t` | Server to ping |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_ping ( apr_redis_server_t * rs )
```

Pings the server

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_ping`](../db.lm2#L17066):**

```lm2
db\redis\apr_util\redis_ping(input_rs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1112)

Source: [apr_redis.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L352) · [apr_redis.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L356)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_412f78c8ad3acb3e"></a>
## `apr_redis_server_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to use |
| `host` | `const_char_ptr` | hostname of the server |
| `port` | `apr_port_t` | port of the server |
| `min` | `apr_uint32_t` | minimum number of client sockets to open |
| `smax` | `apr_uint32_t` | soft maximum number of client connections to open |
| `max` | `apr_uint32_t` | hard maximum number of client connections |
| `ttl` | `apr_uint32_t` | time to live in microseconds of a client connection |
| `rwto` | `apr_uint32_t` | r/w timeout value in seconds of a client connection |
| `ns` | `@@apr_redis_server_t` | location of the new server object |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_server_create ( apr_pool_t * p , const char * host , apr_port_t port , apr_uint32_t min , apr_uint32_t smax , apr_uint32_t max , apr_uint32_t ttl , apr_uint32_t rwto , apr_redis_server_t * * ns )
```

Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

**Native result:** `apr_status_t`.

see: apr_reslist_create

**Call shape [`apr_redis_server_create`](../db.lm2#L16819):**

```lm2
db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-425)

Source: [apr_redis.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L216) · [apr_redis.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L230)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_80c8ecce28d0e018"></a>
## `apr_redis_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const_apr_size_t` | length of data at baton |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_set ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint16_t flags )
```

Sets a value by key on the server

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_set`](../db.lm2#L16964):**

```lm2
db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-639)

Source: [apr_redis.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L268) · [apr_redis.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L276)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a2ec092cfb05510"></a>
## `apr_redis_setex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const_char_ptr` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const_apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time in seconds for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_setex ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

Sets a value by key on the server

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_setex`](../db.lm2#L16985):**

```lm2
db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-740)

Source: [apr_redis.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L282) · [apr_redis.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L291)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_583fa44a8e49f382"></a>
## `apr_redis_stats`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@apr_redis_server_t` | server to query |
| `p` | `@apr_pool_t` | Pool to allocate answer from |
| `stats` | `@@apr_redis_stats_t` | location of the new statistics structure |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_stats ( apr_redis_server_t * rs , apr_pool_t * p , apr_redis_stats_t * * stats )
```

Query a server for statistics

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_stats`](../db.lm2#L16834):**

```lm2
db\redis\apr_util\redis_stats(input_rs input_p input_stats)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1520)

Source: [apr_redis.h:443](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L443) · [apr_redis.h:449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L449)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dba297c8f4325cd"></a>
## `apr_redis_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@apr_redis_server_t` | server to query |
| `p` | `@apr_pool_t` | Pool to allocate answer from |
| `baton` | `@@char` | location to store server version string |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_version ( apr_redis_server_t * rs , apr_pool_t * p , char * * baton )
```

Query a server's version

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_version`](../db.lm2#L16857):**

```lm2
db\redis\apr_util\redis_version(input_rs input_p input_baton)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_redis.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1221)

Source: [apr_redis.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L308) · [apr_redis.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_redis.h#L314)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7721f189dbafa6bc"></a>
## `apr_reslist_acquire`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `resource` | `@@` | An address where the pointer to the resource will be stored. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_acquire ( apr_reslist_t * reslist , void * * resource )
```

Retrieve a resource from the list, creating a new one if necessary. If we have met our maximum number of resources, we will block until one becomes available.

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_acquire`](../seq.lm2#L1882):**

```lm2
seq\apr_util\reslist_acquire(input_reslist input_resource)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-330)

Source: [apr_reslist.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L110) · [apr_reslist.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L118)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d40a2e59ee3ad70"></a>
## `apr_reslist_acquired_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_reslist_acquired_count ( apr_reslist_t * reslist )
```

Return the number of outstanding resources.

**Native result:** `apr_uint32_t`.

**Call shape [`apr_reslist_acquired_count`](../seq.lm2#L2141):**

```lm2
seq\apr_util\reslist_acquired_count(input_reslist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-439)

Source: [apr_reslist.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L138) · [apr_reslist.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L142)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c984ed69b916d02"></a>
## `apr_reslist_cleanup_order_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `mode` | `apr_uint32_t` | Cleanup order mode  APR_RESLIST_CLEANUP_DEFAULT  default pool cleanup order APR_RESLIST_CLEANUP_FIRST    use pool pre cleanup |

```c
APU_DECLARE ( void ) apr_reslist_cleanup_order_set ( apr_reslist_t * reslist , apr_uint32_t mode )
```

Set reslist cleanup order. If APR_RESLIST_CLEANUP_FIRST is used the destructors will be called before child pools of the pool used to create the reslist are destroyed. This allows to explicitly destroy the child pools inside reslist destructors.

**Native result:** `void`.

**Call shape [`apr_reslist_cleanup_order_set`](../seq.lm2#L1847):**

```lm2
seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-470)

Source: [apr_reslist.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L161) · [apr_reslist.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ae5ebb2e4509d7b5"></a>
## `apr_reslist_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@@apr_reslist_t` | An address where the pointer to the new resource list will be stored. |
| `min` | `int` | Allowed minimum number of available resources. Zero creates new resources only when needed. |
| `smax` | `int` | Resources will be destroyed during reslist maintenance to meet this maximum restriction as they expire (reach their ttl). |
| `hmax` | `int` | Absolute maximum limit on the number of total resources. |
| `ttl` | `apr_interval_time_t` | If non-zero, sets the maximum amount of time in microseconds an unused resource is valid.  Any resource which has exceeded this time will be destroyed, either when encountered by apr_reslist_acquire() or during reslist maintenance. |
| `con` | `apr_reslist_constructor` | Constructor routine that is called to create a new resource. |
| `de` | `apr_reslist_destructor` | Destructor routine that is called to destroy an expired resource. |
| `params` | `@` | Passed to constructor and deconstructor |
| `pool` | `@apr_pool_t` | The pool from which to create this resource list. Also the same pool that is passed to the constructor and destructor routines. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_create ( apr_reslist_t * * reslist , int min , int smax , int hmax , apr_interval_time_t ttl , apr_reslist_constructor con , apr_reslist_destructor de , void * params , apr_pool_t * pool )
```

Create a new resource list with the following parameters: If APR has been compiled without thread support, hmax will be automatically set to 1 and values of min and smax will be forced to 1 for any non-zero value.

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_create`](../seq.lm2#L1943):**

```lm2
seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-255)

Source: [apr_reslist.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L66) · [apr_reslist.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d49dd64f5abbecab"></a>
## `apr_reslist_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The reslist to destroy |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_destroy ( apr_reslist_t * reslist )
```

Destroy the given resource list and all resources controlled by this list. FIXME: Should this block until all resources become available, or maybe just destroy all the free ones, or maybe destroy them even though they might be in use by something else? Currently it will abort if there are resources that haven't been released, so there is an assumption that all resources have been released to the list before calling this function.

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_destroy`](../seq.lm2#L2124):**

```lm2
seq\apr_util\reslist_destroy(input_reslist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-325)

Source: [apr_reslist.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L97) · [apr_reslist.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L108)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a292ae0fc583572"></a>
## `apr_reslist_invalidate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `resource` | `@` | The resource to invalidate. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_invalidate ( apr_reslist_t * reslist , void * resource )
```

Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored. Use this instead of apr_reslist_release if the resource is bad.

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_invalidate`](../seq.lm2#L1861):**

```lm2
seq\apr_util\reslist_invalidate(input_reslist input_resource)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-454)

Source: [apr_reslist.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L144) · [apr_reslist.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L151)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_07e13cec6174dec1"></a>
## `apr_reslist_maintain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_maintain ( apr_reslist_t * reslist )
```

Perform routine maintenance on the resource list. This call may instantiate new resources or expire old resources.

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_maintain`](../seq.lm2#L2131):**

```lm2
seq\apr_util\reslist_maintain(input_reslist)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-178)

Source: [apr_reslist.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L154) · [apr_reslist.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L159)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c913bd736cb83e6"></a>
## `apr_reslist_release`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `resource` | `@` | The resource to return to the list. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_release ( apr_reslist_t * reslist , void * resource )
```

Return a resource back to the list of available resources.

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_release`](../seq.lm2#L1868):**

```lm2
seq\apr_util\reslist_release(input_reslist input_resource)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-414)

Source: [apr_reslist.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L121) · [apr_reslist.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5fe60ccf3a413a16"></a>
## `apr_reslist_timeout_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `timeout` | `apr_interval_time_t` | Timeout to wait. The zero waits forever. |

```c
APU_DECLARE ( void ) apr_reslist_timeout_set ( apr_reslist_t * reslist , apr_interval_time_t timeout )
```

Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.

**Native result:** `void`.

**Call shape [`apr_reslist_timeout_set`](../seq.lm2#L1832):**

```lm2
seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_reslist.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-433)

Source: [apr_reslist.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L129) · [apr_reslist.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_reslist.h#L135)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1c80865e12352976"></a>
## `apr_rmm_addr_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `apr_rmm_off_t` | The memory allocation to free |

**LMX result type:** `@`.

```c
APU_DECLARE ( void * ) apr_rmm_addr_get ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

Retrieve the physical address of a relocatable allocation of memory

**Result:** address The address, aligned with APR_ALIGN_DEFAULT.

**Call shape [`apr_rmm_addr_get`](../os.lm2#L4443):**

```lm2
os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-434)

Source: [apr_rmm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L111) · [apr_rmm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e3e9a267d77b5f92"></a>
## `apr_rmm_attach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@@apr_rmm_t` | The relocatable memory block |
| `lock` | `@apr_anylock_t` | An apr_anylock_t of the appropriate type of lock |
| `membuf` | `@` | The block of relocatable memory already under management |
| `cont` | `@apr_pool_t` | The pool to use for local storage and management |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_attach ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_pool_t * cont )
```

Attach to a relocatable memory block already managed by the apr_rmm API.

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_attach`](../os.lm2#L4528):**

```lm2
os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-281)

Source: [apr_rmm.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L66) · [apr_rmm.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L73)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_550e422b805d0719"></a>
## `apr_rmm_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `reqsize` | `apr_size_t` | How much memory to allocate |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_calloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

Allocate memory from the block of relocatable memory and initialize it to zero.

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_calloc`](../os.lm2#L4456):**

```lm2
os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-330)

Source: [apr_rmm.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L97) · [apr_rmm.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L102)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eee75ff7cdc2c0b"></a>
## `apr_rmm_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block to destroy |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_destroy ( apr_rmm_t * rmm )
```

Destroy a managed memory block.

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_destroy`](../os.lm2#L4539):**

```lm2
os\memory\apr_util\rmm_destroy(input_rmm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-248)

Source: [apr_rmm.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L60) · [apr_rmm.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L64)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_648e56c36331dad3"></a>
## `apr_rmm_detach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block to detach from |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_detach ( apr_rmm_t * rmm )
```

Detach from the managed block of memory.

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_detach`](../os.lm2#L4545):**

```lm2
os\memory\apr_util\rmm_detach(input_rmm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-301)

Source: [apr_rmm.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L76) · [apr_rmm.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36ebf50e001f6120"></a>
## `apr_rmm_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `apr_rmm_off_t` | The memory allocation to free |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_free ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_free`](../os.lm2#L4430):**

```lm2
os\memory\apr_util\rmm_free(input_rmm input_entity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-386)

Source: [apr_rmm.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L104) · [apr_rmm.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L109)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b15de209146a276e"></a>
## `apr_rmm_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@@apr_rmm_t` | The relocatable memory block |
| `lock` | `@apr_anylock_t` | An apr_anylock_t of the appropriate type of lock, or NULL if no locking is required. |
| `membuf` | `@` | The block of relocatable memory to be managed |
| `memsize` | `apr_size_t` | The size of relocatable memory block to be managed |
| `cont` | `@apr_pool_t` | The pool to use for local storage and management |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_init ( apr_rmm_t * * rmm , apr_anylock_t * lock , void * membuf , apr_size_t memsize , apr_pool_t * cont )
```

Initialize a relocatable memory block to be managed by the apr_rmm API. Both @param membuf and @param memsize must be aligned (for instance using APR_ALIGN_DEFAULT).

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_init`](../os.lm2#L4511):**

```lm2
os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-213)

Source: [apr_rmm.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L45) · [apr_rmm.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L56)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_79be1dcd7b38e37c"></a>
## `apr_rmm_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `reqsize` | `apr_size_t` | How much memory to allocate |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_malloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

Allocate memory from the block of relocatable memory.

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_malloc`](../os.lm2#L4463):**

```lm2
os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-307)

Source: [apr_rmm.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L82) · [apr_rmm.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L87)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c25aa7678e28dd85"></a>
## `apr_rmm_offset_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `@` | The physical address to convert to an offset |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_offset_get ( apr_rmm_t * rmm , void * entity )
```

Compute the offset of a relocatable allocation of memory

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_offset_get`](../os.lm2#L4476):**

```lm2
os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-441)

Source: [apr_rmm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L119) · [apr_rmm.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L124)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eba4e2407d9643f6"></a>
## `apr_rmm_overhead_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | The number of alloc/calloc regions desired |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_rmm_overhead_get ( int n )
```

Compute the required overallocation of memory needed to fit n allocs

**Native result:** `apr_size_t`.

**Call shape [`apr_rmm_overhead_get`](../os.lm2#L4417):**

```lm2
os\memory\apr_util\rmm_overhead_get(input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-451)

Source: [apr_rmm.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L126) · [apr_rmm.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0a88c3024ebeec0"></a>
## `apr_rmm_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `@` | The memory allocation to realloc |
| `reqsize` | `apr_size_t` | The new size |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_realloc ( apr_rmm_t * rmm , void * entity , apr_size_t reqsize )
```

Realloc memory from the block of relocatable memory.

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_realloc`](../os.lm2#L4491):**

```lm2
os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_rmm.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-354)

Source: [apr_rmm.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L89) · [apr_rmm.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_rmm.h#L95)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3631c9a235488a1"></a>
## `apr_sdbm_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to close |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_close ( apr_sdbm_t * db )
```

Close an sdbm file previously opened by apr_sdbm_open

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_close`](../db.lm2#L856):**

```lm2
db\apr_util\sdbm_close(input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-181)

Source: [apr_sdbm.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L90) · [apr_sdbm.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L94)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_51e17f8493138e3d"></a>
## `apr_sdbm_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `const_apr_sdbm_datum_t` | The key datum of the record to delete |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_delete ( apr_sdbm_t * db , const apr_sdbm_datum_t key )
```

Delete an sdbm record value by key It is not an error to delete a non-existent record.

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_delete`](../db.lm2#L710):**

```lm2
db\apr_util\sdbm_delete(input_db input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-218)

Source: [apr_sdbm.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L143) · [apr_sdbm.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L149)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_03c75b7017e169b0"></a>
## `apr_sdbm_fetch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `value` | `@apr_sdbm_datum_t` | The value datum retrieved for this record |
| `key` | `apr_sdbm_datum_t` | The key datum to find this record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_fetch ( apr_sdbm_t * db , apr_sdbm_datum_t * value , apr_sdbm_datum_t key )
```

Fetch an sdbm record value by key

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_fetch`](../db.lm2#L763):**

```lm2
db\apr_util\sdbm_fetch(input_db input_value input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-186)

Source: [apr_sdbm.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L119) · [apr_sdbm.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L125)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95d188689366ea65"></a>
## `apr_sdbm_firstkey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `@apr_sdbm_datum_t` | The key datum of the first record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_firstkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

Retrieve the first record key from a dbm The keys returned are not ordered. To traverse the list of keys for an sdbm opened with APR_SHARELOCK, the caller must use apr_sdbm_lock prior to retrieving the first record, and hold the lock until after the last call to apr_sdbm_nextkey.

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_firstkey`](../db.lm2#L741):**

```lm2
db\apr_util\sdbm_firstkey(input_db input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-405)

Source: [apr_sdbm.h:152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L152) · [apr_sdbm.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1a689573b3ef2860"></a>
## `apr_sdbm_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to lock |
| `type` | `int` | The lock type  APR_FLOCK_SHARED APR_FLOCK_EXCLUSIVE |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_lock ( apr_sdbm_t * db , int type )
```

Lock an sdbm database for concurency of multiple operations Calls to apr_sdbm_lock may be nested. All apr_sdbm functions perform implicit locking. Since an APR_FLOCK_SHARED lock cannot be portably promoted to an APR_FLOCK_EXCLUSIVE lock, apr_sdbm_store and apr_sdbm_delete calls will fail if an APR_FLOCK_SHARED lock is held. The apr_sdbm_lock call requires the database to be opened with the APR_SHARELOCK mode value.

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_lock`](../db.lm2#L726):**

```lm2
db\apr_util\sdbm_lock(input_db input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm_lock.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-25)

Source: [apr_sdbm.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L96) · [apr_sdbm.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L111)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d0f48b2143b074c"></a>
## `apr_sdbm_nextkey`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `@apr_sdbm_datum_t` | The key datum of the next record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_nextkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

Retrieve the next record key from an sdbm

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_nextkey`](../db.lm2#L748):**

```lm2
db\apr_util\sdbm_nextkey(input_db input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-427)

Source: [apr_sdbm.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L163) · [apr_sdbm.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L168)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bb49cc1a685f934"></a>
## `apr_sdbm_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@@apr_sdbm_t` | The newly opened database |
| `name` | `const_char_ptr` | The sdbm file to open |
| `mode` | `apr_int32_t` | The flag values (APR_READ and APR_BINARY flags are implicit)  APR_WRITE          open for read-write access APR_CREATE         create the sdbm if it does not exist APR_TRUNCATE       empty the contents of the sdbm APR_EXCL           fail for APR_CREATE if the file exists APR_DELONCLOSE     delete the sdbm when closed APR_SHARELOCK      support locking across process/machines |
| `perms` | `apr_fileperms_t` | Permissions to apply to if created |
| `p` | `@apr_pool_t` | The pool to use when creating the sdbm |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_open ( apr_sdbm_t * * db , const char * name , apr_int32_t mode , apr_fileperms_t perms , apr_pool_t * p )
```

Open an sdbm database by file name The sdbm name is not a true file name, as sdbm appends suffixes for seperate data and index files.

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_open`](../db.lm2#L835):**

```lm2
db\apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-171)

Source: [apr_sdbm.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L68) · [apr_sdbm.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L86)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abf2b51056f12322"></a>
## `apr_sdbm_rdonly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_sdbm_rdonly ( apr_sdbm_t * db )
```

Returns true if the sdbm database opened for read-only access

**Native result:** `int`.

**Call shape [`apr_sdbm_rdonly`](../db.lm2#L872):**

```lm2
db\apr_util\sdbm_rdonly(input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-577)

Source: [apr_sdbm.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L170) · [apr_sdbm.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L174)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef53e8a725c1929"></a>
## `apr_sdbm_store`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `apr_sdbm_datum_t` | The key datum to store this record by |
| `value` | `apr_sdbm_datum_t` | The value datum to store in this record |
| `opt` | `int` | The method used to store the record  APR_SDBM_INSERT     return an error if the record exists APR_SDBM_REPLACE    overwrite any existing record for key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_store ( apr_sdbm_t * db , apr_sdbm_datum_t key , apr_sdbm_datum_t value , int opt )
```

Store an sdbm record value by key

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_store`](../db.lm2#L697):**

```lm2
db\apr_util\sdbm_store(input_db input_key input_value input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-244)

Source: [apr_sdbm.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L129) · [apr_sdbm.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a72d9ada74410c64"></a>
## `apr_sdbm_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to unlock |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_unlock ( apr_sdbm_t * db )
```

Release an sdbm lock previously aquired by apr_sdbm_lock

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_unlock`](../db.lm2#L862):**

```lm2
db\apr_util\sdbm_unlock(input_db)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [sdbm_lock.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-71)

Source: [apr_sdbm.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L113) · [apr_sdbm.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sdbm.h#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2aaf8354e842b63b"></a>
## `apr_sha1_base64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clear` | `const_char_ptr` | The plaintext password |
| `len` | `int` | The length of the plaintext password |
| `out` | `@char` | The encrypted/encoded password |

```c
APU_DECLARE ( void ) apr_sha1_base64 ( const char * clear , int len , char * out )
```

Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.

**Native result:** `void`.

note: SHA1 support is useful for migration purposes, but is less
secure than Apache's password format, since Apache's (MD5)
password format uses a random eight character salt to generate
one of many possible hashes for the same password.  Netscape
uses plain SHA1 without a salt, so the same password
will always generate the same hash, making it easier
to break since the search space is smaller.

**Call shape [`apr_sha1_base64`](../hash.lm2#L133):**

```lm2
hash\apr_util\sha1_base64(input_clear input_len input_out)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_sha1.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-348)

Source: [apr_sha1.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L67) · [apr_sha1.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L82)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b728ed9a844c0ca4"></a>
## `apr_sha1_final`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `unsigned_char_array_APR_SHA1_DIGESTSIZE` | the output buffer in which to store the digest |
| `context` | `@apr_sha1_ctx_t` | The context to finalize |

```c
APU_DECLARE ( void ) apr_sha1_final ( unsigned char digest [ APR_SHA1_DIGESTSIZE ] , apr_sha1_ctx_t * context )
```

Finish computing the SHA digest

**Native result:** `void`.

**Call shape [`apr_sha1_final`](../hash.lm2#L358):**

```lm2
hash\apr_util\sha1_final(input_digest input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_sha1.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-313)

Source: [apr_sha1.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L109) · [apr_sha1.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L114)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9c1da02650e06b80"></a>
## `apr_sha1_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | The SHA context to initialize |

```c
APU_DECLARE ( void ) apr_sha1_init ( apr_sha1_ctx_t * context )
```

Initialize the SHA digest

**Native result:** `void`.

**Call shape [`apr_sha1_init`](../hash.lm2#L444):**

```lm2
hash\apr_util\sha1_init(input_context)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_sha1.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-206)

Source: [apr_sha1.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L84) · [apr_sha1.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L88)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2de77e29514fb87"></a>
## `apr_sha1_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | The SHA1 context to update |
| `input` | `const_char_ptr` | The buffer to add to the SHA digest |
| `inputLen` | `uint` | The length of the input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update ( apr_sha1_ctx_t * context , const char * input , unsigned int inputLen )
```

Update the SHA digest

**Native result:** `void`.

**Call shape [`apr_sha1_update`](../hash.lm2#L276):**

```lm2
hash\apr_util\sha1_update(input_context input_input input_inputLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_sha1.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-259)

Source: [apr_sha1.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L90) · [apr_sha1.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L96)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f73327a5e4540cbf"></a>
## `apr_sha1_update_binary`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | The SHA1 context to update |
| `input` | `const_uchar_ptr` | The buffer to add to the SHA digest |
| `inputLen` | `uint` | The length of the input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update_binary ( apr_sha1_ctx_t * context , const unsigned char * input , unsigned int inputLen )
```

Update the SHA digest with binary data

**Native result:** `void`.

**Call shape [`apr_sha1_update_binary`](../hash.lm2#L290):**

```lm2
hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_sha1.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-220)

Source: [apr_sha1.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L99) · [apr_sha1.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_sha1.h#L105)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f68c5b92d62ea62e"></a>
## `apr_siphash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | The secret key |
| `c` | `uint` | The number of compression rounds |
| `d` | `uint` | The number of finalization rounds |

**LMX result type:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash`](../hash.lm2#L202):**

```lm2
hash\apr_util\siphash(input_src input_len input_key input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_siphash.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-98)

Source: [apr_siphash.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L60) · [apr_siphash.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L70)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8188a964af2c756b"></a>
## `apr_siphash24`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | The message to hash |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | The secret key |

**LMX result type:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash24 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash24`](../hash.lm2#L171):**

```lm2
hash\apr_util\siphash24(input_src input_len input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_siphash.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-131)

Source: [apr_siphash.h:92](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L92) · [apr_siphash.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L100)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f7bcfdebf05b8cca"></a>
## `apr_siphash24_auth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `unsigned_char_array_APR_SIPHASH_DSIZE` | The output buffer (or MAC) |
| `src` | `const_void_ptr` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | The secret key |

```c
APU_DECLARE ( void ) apr_siphash24_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash24_auth`](../hash.lm2#L377):**

```lm2
hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_siphash.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-152)

Source: [apr_siphash.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L103) · [apr_siphash.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L114)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a5eeb223edae854"></a>
## `apr_siphash48`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const_void_ptr` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | The secret key |

**LMX result type:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash48 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash48`](../hash.lm2#L181):**

```lm2
hash\apr_util\siphash48(input_src input_len input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_siphash.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-161)

Source: [apr_siphash.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L118) · [apr_siphash.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L126)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_806be4195b2a6f08"></a>
## `apr_siphash48_auth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `unsigned_char_array_APR_SIPHASH_DSIZE` | The output buffer (or MAC) |
| `src` | `const_void_ptr` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | The secret key |

```c
APU_DECLARE ( void ) apr_siphash48_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash48_auth`](../hash.lm2#L389):**

```lm2
hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_siphash.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-188)

Source: [apr_siphash.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L129) · [apr_siphash.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L140)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e9ac09439bcd11b0"></a>
## `apr_siphash_auth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `unsigned_char_array_APR_SIPHASH_DSIZE` | The output buffer (or MAC) |
| `src` | `const_void_ptr` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const_unsigned_char_array_APR_SIPHASH_KSIZE` | The secret key |
| `c` | `uint` | The number of compression rounds |
| `d` | `uint` | The number of finalization rounds |

```c
APU_DECLARE ( void ) apr_siphash_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash_auth`](../hash.lm2#L412):**

```lm2
hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_siphash.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-121)

Source: [apr_siphash.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L74) · [apr_siphash.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_siphash.h#L87)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_43bcca599d1a80e1"></a>
## `apr_strmatch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `@const_apr_strmatch_pattern` | The pattern |
| `s` | `const_char_ptr` | The string in which to search for the pattern |
| `slen` | `apr_size_t` | The length of s (excluding null terminator) |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_strmatch ( const apr_strmatch_pattern * pattern , const char * s , apr_size_t slen )
```

Search for a precompiled pattern within a string

**Result:** A pointer to the first instance of the pattern in s, or
NULL if not found

**Call shape [`apr_strmatch`](../text.lm2#L9066):**

```lm2
text\search\apr_util\strmatch(input_pattern input_s input_slen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_strmatch.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L53) · [apr_strmatch.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L61)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e7359a2f60634b1"></a>
## `apr_strmatch_precompile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool from which to allocate the pattern |
| `s` | `const_char_ptr` | The pattern string |
| `case_sensitive` | `int` | Whether the matching should be case-sensitive |

**LMX result type:** `@const_apr_strmatch_pattern`.

```c
APU_DECLARE ( const apr_strmatch_pattern * ) apr_strmatch_precompile ( apr_pool_t * p , const char * s , int case_sensitive )
```

Precompile a pattern for matching using the Boyer-Moore-Horspool algorithm

**Result:** a pointer to the compiled pattern, or NULL if compilation fails

**Call shape [`apr_strmatch_precompile`](../text.lm2#L9050):**

```lm2
text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_strmatch.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=en#line-82)

Source: [apr_strmatch.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L67) · [apr_strmatch.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_strmatch.h#L74)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_19c7d87691b5cabe"></a>
## `apr_text_append`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `hdr` | `@apr_text_header` | The text header to append to |
| `text` | `const_char_ptr` | The new text to append |

```c
APU_DECLARE ( void ) apr_text_append ( apr_pool_t * p , apr_text_header * hdr , const char * text )
```

Append a piece of text to the end of a list

**Native result:** `void`.

**Call shape [`apr_text_append`](../document.lm2#L107220):**

```lm2
document\xml\apr_util\text_append(input_p input_hdr input_text)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-572)

Source: [apr_xml.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L71) · [apr_xml.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L77)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_204596c318ad5316"></a>
## `apr_thread_pool_busy_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_busy_count ( apr_thread_pool_t * me )
```

Get the current number of busy threads

**Result:** Number of busy threads

**Call shape [`apr_thread_pool_busy_count`](../os.lm2#L10542):**

```lm2
os\thread\apr_util\thread_pool_busy_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-821)

Source: [apr_thread_pool.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L165) · [apr_thread_pool.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L170)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bfd9d89b0197d32c"></a>
## `apr_thread_pool_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@@apr_thread_pool_t` | The pointer in which to return the newly created apr_thread_pool object, or NULL if thread pool creation fails. |
| `init_threads` | `apr_size_t` | The number of threads to be created initially, this number will also be used as the initial value for the maximum number of idle threads. |
| `max_threads` | `apr_size_t` | The maximum number of threads that can be created |
| `pool` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_create ( apr_thread_pool_t * * me , apr_size_t init_threads , apr_size_t max_threads , apr_pool_t * pool )
```

Create a thread pool

**Result:** APR_SUCCESS if the thread pool was created successfully. Otherwise,
the error code.

**Call shape [`apr_thread_pool_create`](../os.lm2#L10521):**

```lm2
os\thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-413)

Source: [apr_thread_pool.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L66) · [apr_thread_pool.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L77)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_88df12da0f7d12c4"></a>
## `apr_thread_pool_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | Thread pool containing its worker threads and queued tasks to shut down. † |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_destroy ( apr_thread_pool_t * me )
```

Destroy the thread pool and stop all the threads

**Result:** APR_SUCCESS if all threads are stopped.

**Call shape [`apr_thread_pool_destroy`](../os.lm2#L10622):**

```lm2
os\thread\apr_util\thread_pool_destroy(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-453)

Source: [apr_thread_pool.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L82) · [apr_thread_pool.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L86)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fdc8f58edf28c2f"></a>
## `apr_thread_pool_idle_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_count ( apr_thread_pool_t * me )
```

Get the current number of idle threads

**Result:** Number of idle threads

**Call shape [`apr_thread_pool_idle_count`](../os.lm2#L10549):**

```lm2
os\thread\apr_util\thread_pool_idle_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-826)

Source: [apr_thread_pool.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L172) · [apr_thread_pool.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L177)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c0124367dbcfa6ba"></a>
## `apr_thread_pool_idle_max_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_get ( apr_thread_pool_t * me )
```

Access function for the maximum number of idle threads

**Result:** The current maximum number

**Call shape [`apr_thread_pool_idle_max_get`](../os.lm2#L10556):**

```lm2
os\thread\apr_util\thread_pool_idle_max_get(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-856)

Source: [apr_thread_pool.h:221](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L221) · [apr_thread_pool.h:226](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L226)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7dbe38e14bd04a33"></a>
## `apr_thread_pool_idle_max_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `cnt` | `apr_size_t` | The number |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

Access function for the maximum number of idle threads. Number of current idle threads will be reduced to the new limit.

**Result:** The number of threads that were stopped.

**Call shape [`apr_thread_pool_idle_max_set`](../os.lm2#L10400):**

```lm2
os\thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-930)

Source: [apr_thread_pool.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L179) · [apr_thread_pool.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L186)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_711e0dafd1334b8d"></a>
## `apr_thread_pool_idle_wait_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_interval_time_t`.

```c
APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_get ( apr_thread_pool_t * me )
```

**Native result:** `apr_interval_time_t`.

**Call shape [`apr_thread_pool_idle_wait_get`](../os.lm2#L10531):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_get(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-862)

Source: [apr_thread_pool.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L258) · [apr_thread_pool.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L254)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_63de5dbbfd2ba162"></a>
## `apr_thread_pool_idle_wait_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `timeout` | `apr_interval_time_t` | The number of microseconds an idle thread should wait till it reaps itself |

**LMX result type:** `apr_interval_time_t`.

```c
APU_DECLARE ( apr_interval_time_t ) apr_thread_pool_idle_wait_set ( apr_thread_pool_t * me , apr_interval_time_t timeout )
```

**Native result:** `apr_interval_time_t`.

**Call shape [`apr_thread_pool_idle_wait_set`](../os.lm2#L10385):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-938)

Source: [apr_thread_pool.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L248) · [apr_thread_pool.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L242) · [apr_thread_pool.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L243)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d53e43e5987cda07"></a>
## `apr_thread_pool_push`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `func` | `apr_thread_start_t` | The task function |
| `param` | `@` | The parameter for the task function |
| `priority` | `apr_byte_t` | The priority of the task. |
| `owner` | `@` | Owner of this task. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_push ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )
```

Schedule a task to the bottom of the tasks of same priority.

**Result:** APR_SUCCESS if the task had been scheduled successfully

**Call shape [`apr_thread_pool_push`](../os.lm2#L10441):**

```lm2
os\thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-671)

Source: [apr_thread_pool.h:88](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L88) · [apr_thread_pool.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L97)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b8f8bbae54ccd615"></a>
## `apr_thread_pool_schedule`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `func` | `apr_thread_start_t` | The task function |
| `param` | `@` | The parameter for the task function |
| `time` | `apr_interval_time_t` | Time in microseconds |
| `owner` | `@` | Owner of this task. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_schedule ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_interval_time_t time , void * owner )
```

Schedule a task to be run after a delay

**Result:** APR_SUCCESS if the task had been scheduled successfully

**Call shape [`apr_thread_pool_schedule`](../os.lm2#L10472):**

```lm2
os\thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-680)

Source: [apr_thread_pool.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L102) · [apr_thread_pool.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L111)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_509f92dc1b8e975e"></a>
## `apr_thread_pool_scheduled_tasks_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_scheduled_tasks_count ( apr_thread_pool_t * me )
```

Get the current number of scheduled tasks waiting in the queue

**Result:** Number of scheduled tasks in the queue

**Call shape [`apr_thread_pool_scheduled_tasks_count`](../os.lm2#L10563):**

```lm2
os\thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-811)

Source: [apr_thread_pool.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L151) · [apr_thread_pool.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L156)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5cefbb7a8cf8eed5"></a>
## `apr_thread_pool_task_owner_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thd` | `@apr_thread_t` | The thread is executing a task |
| `owner` | `@@` | Pointer to receive owner of the task. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_task_owner_get ( apr_thread_t * thd , void * * owner )
```

Get owner of the task currently been executed by the thread.

**Result:** APR_SUCCESS if the owner is retrieved successfully

**Call shape [`apr_thread_pool_task_owner_get`](../os.lm2#L10501):**

```lm2
os\thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-995)

Source: [apr_thread_pool.h:283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L283) · [apr_thread_pool.h:289](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L289)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35a5859698f17857"></a>
## `apr_thread_pool_tasks_cancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `owner` | `@` | Owner of the task |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_tasks_cancel ( apr_thread_pool_t * me , void * owner )
```

Cancel tasks submitted by the owner. If there is any task from the owner that is currently running, the function will spin until the task finished.

**Result:** APR_SUCCESS if the task has been cancelled successfully

note: The task function should not be calling cancel, otherwise the function
may get stuck forever. The function assert if it detect such a case.

**Call shape [`apr_thread_pool_tasks_cancel`](../os.lm2#L10487):**

```lm2
os\thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-784)

Source: [apr_thread_pool.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L132) · [apr_thread_pool.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L141)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2c3ffecdf6cda05"></a>
## `apr_thread_pool_tasks_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_count ( apr_thread_pool_t * me )
```

Get the current number of tasks waiting in the queue

**Result:** Number of tasks in the queue

**Call shape [`apr_thread_pool_tasks_count`](../os.lm2#L10570):**

```lm2
os\thread\apr_util\thread_pool_tasks_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-805)

Source: [apr_thread_pool.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L144) · [apr_thread_pool.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L149)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b97b7bdca6125821"></a>
## `apr_thread_pool_tasks_high_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_high_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Call shape [`apr_thread_pool_tasks_high_count`](../os.lm2#L10575):**

```lm2
os\thread\apr_util\thread_pool_tasks_high_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-838)

Source: [apr_thread_pool.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L203) · [apr_thread_pool.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L199)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3c84192d1f572ae8"></a>
## `apr_thread_pool_tasks_run_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_run_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Call shape [`apr_thread_pool_tasks_run_count`](../os.lm2#L10580):**

```lm2
os\thread\apr_util\thread_pool_tasks_run_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-832)

Source: [apr_thread_pool.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L195) · [apr_thread_pool.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L191)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e23172f7a633e45b"></a>
## `apr_thread_pool_thread_max_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_get ( apr_thread_pool_t * me )
```

Access function for the maximum number of threads

**Result:** The current maximum number

**Call shape [`apr_thread_pool_thread_max_get`](../os.lm2#L10587):**

```lm2
os\thread\apr_util\thread_pool_thread_max_get(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-949)

Source: [apr_thread_pool.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L260) · [apr_thread_pool.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L265)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d3832a4be273cb2"></a>
## `apr_thread_pool_thread_max_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `cnt` | `apr_size_t` | Number of threads |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

Access function for the maximum number of threads.

**Result:** The original maximum number of threads

**Call shape [`apr_thread_pool_thread_max_set`](../os.lm2#L10408):**

```lm2
os\thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-958)

Source: [apr_thread_pool.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L228) · [apr_thread_pool.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L234)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d8f0aadb4c652ec3"></a>
## `apr_thread_pool_threads_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_count ( apr_thread_pool_t * me )
```

Get the current number of threads

**Result:** Total number of threads

**Call shape [`apr_thread_pool_threads_count`](../os.lm2#L10594):**

```lm2
os\thread\apr_util\thread_pool_threads_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-816)

Source: [apr_thread_pool.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L158) · [apr_thread_pool.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L163)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_419298c4e0b7c3a6"></a>
## `apr_thread_pool_threads_high_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_high_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Call shape [`apr_thread_pool_threads_high_count`](../os.lm2#L10599):**

```lm2
os\thread\apr_util\thread_pool_threads_high_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-844)

Source: [apr_thread_pool.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L211) · [apr_thread_pool.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L207)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5265a2d5e74dc28a"></a>
## `apr_thread_pool_threads_idle_timeout_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_idle_timeout_count ( apr_thread_pool_t * me )
```

**Native result:** `apr_size_t`.

**Call shape [`apr_thread_pool_threads_idle_timeout_count`](../os.lm2#L10604):**

```lm2
os\thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-850)

Source: [apr_thread_pool.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L219) · [apr_thread_pool.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L215)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_63c46f447c13c4e3"></a>
## `apr_thread_pool_threshold_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_get ( apr_thread_pool_t * me )
```

Access function for the threshold of tasks in queue to trigger a new thread.

**Result:** The current threshold

**Call shape [`apr_thread_pool_threshold_get`](../os.lm2#L10611):**

```lm2
os\thread\apr_util\thread_pool_threshold_get(input_me)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-980)

Source: [apr_thread_pool.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L276) · [apr_thread_pool.h:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L281)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0b4b73150f470152"></a>
## `apr_thread_pool_threshold_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `val` | `apr_size_t` | Queued-task threshold above which the pool may create an additional worker thread. † |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_set ( apr_thread_pool_t * me , apr_size_t val )
```

Access function for the threshold of tasks in queue to trigger a new thread.

**Result:** The original threshold

**Call shape [`apr_thread_pool_threshold_set`](../os.lm2#L10421):**

```lm2
os\thread\apr_util\thread_pool_threshold_set(input_me input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-985)

Source: [apr_thread_pool.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L267) · [apr_thread_pool.h:273](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L273)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9af599ef291c5f7b"></a>
## `apr_thread_pool_top`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `func` | `apr_thread_start_t` | The task function |
| `param` | `@` | The parameter for the task function |
| `priority` | `apr_byte_t` | The priority of the task. |
| `owner` | `@` | Owner of this task. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_top ( apr_thread_pool_t * me , apr_thread_start_t func , void * param , apr_byte_t priority , void * owner )
```

Schedule a task to the top of the tasks of same priority.

**Result:** APR_SUCCESS if the task had been scheduled successfully

**Call shape [`apr_thread_pool_top`](../os.lm2#L10452):**

```lm2
os\thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_thread_pool.c:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-689)

Source: [apr_thread_pool.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L117) · [apr_thread_pool.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_thread_pool.h#L126)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e5d83a8f4dbb99d"></a>
## `apr_uri_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `uri` | `const_char_ptr` | The uri to parse |
| `uptr` | `@apr_uri_t` | The apr_uri_t to fill out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )
```

Parse a given URI, fill in all supplied fields of a apr_uri_t structure. This eliminates the necessity of extracting host, port, path, query info repeatedly in the modules.

**Result:** APR_SUCCESS for success or error code

**Call shape [`apr_uri_parse`](../net.lm2#L1085):**

```lm2
net\apr_util\uri_parse(input_p input_uri input_uptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_uri.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-722)

Source: [apr_uri.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L150) · [apr_uri.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L159)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_91c7f4fd77a10eaf"></a>
## `apr_uri_parse_hostinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `hostinfo` | `const_char_ptr` | The hostinfo string to parse |
| `uptr` | `@apr_uri_t` | The apr_uri_t to fill out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )
```

Special case for CONNECT parsing: it comes with the hostinfo part only

**Result:** APR_SUCCESS for success or error code

**Call shape [`apr_uri_parse_hostinfo`](../net.lm2#L1069):**

```lm2
net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_uri.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-916)

Source: [apr_uri.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L162) · [apr_uri.h:169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L169)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_83d297b6a90ebddd"></a>
## `apr_uri_port_of_scheme`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scheme_str` | `const_char_ptr` | The string that contains the current scheme |

**LMX result type:** `apr_port_t`.

```c
APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )
```

Return the default port for a given scheme. The schemes recognized are http, ftp, https, gopher, wais, nntp, snews, and prospero

**Result:** The default port for this scheme

**Call shape [`apr_uri_port_of_scheme`](../net.lm2#L1053):**

```lm2
net\apr_util\uri_port_of_scheme(input_scheme_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_uri.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-73)

Source: [apr_uri.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L121) · [apr_uri.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_264d6a2fe0d67480"></a>
## `apr_uri_unparse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `uptr` | `@const_apr_uri_t` | All of the parts of the uri |
| `flags` | `uint` | How to unparse the uri.  One of:  APR_URI_UNP_OMITSITEPART        Suppress "scheme://user\@site:port" APR_URI_UNP_OMITUSER            Just omit user APR_URI_UNP_OMITPASSWORD        Just omit password APR_URI_UNP_OMITUSERINFO        Omit "user:password\@" part APR_URI_UNP_REVEALPASSWORD      Show plain text password (default: show XXXXXXXX) APR_URI_UNP_OMITPATHINFO        Show "scheme://user\@site:port" only APR_URI_UNP_OMITQUERY           Omit "?queryarg" or "#fragment" |

**LMX result type:** `@char`.

```c
APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )
```

Unparse a apr_uri_t structure to an URI string. Optionally suppress the password for security reasons.

**Result:** The uri as a string

**Call shape [`apr_uri_unparse`](../net.lm2#L1105):**

```lm2
net\apr_util\uri_unparse(input_p input_uptr input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_uri.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-90)

Source: [apr_uri.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L129) · [apr_uri.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uri.h#L146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbe994e41d96a8ff"></a>
## `apr_uuid_format`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | The buffer to place the formatted UUID string into. It must be at least APR_UUID_FORMATTED_LENGTH + 1 bytes long to hold the formatted UUID and a null terminator |
| `uuid` | `@const_apr_uuid_t` | The UUID to format |

```c
APU_DECLARE ( void ) apr_uuid_format ( char * buffer , const apr_uuid_t * uuid )
```

Format a UUID into a string, following the standard format

**Native result:** `void`.

**Call shape [`apr_uuid_format`](../random.lm2#L261):**

```lm2
random\apr_util\uuid_format(input_buffer input_uuid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uuid.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-25)

Source: [apr_uuid.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L55) · [apr_uuid.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L62)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c7ce6e046291dd"></a>
## `apr_uuid_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uuid` | `@apr_uuid_t` | The resulting UUID |

```c
APU_DECLARE ( void ) apr_uuid_get ( apr_uuid_t * uuid )
```

Generate and return a (new) UUID

**Native result:** `void`.

**Call shape [`apr_uuid_get`](../random.lm2#L271):**

```lm2
random\apr_util\uuid_get(input_uuid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [getuuid.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=en#line-175)

Source: [apr_uuid.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L49) · [apr_uuid.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L53)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b97f96923644e7"></a>
## `apr_uuid_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uuid` | `@apr_uuid_t` | The resulting UUID |
| `uuid_str` | `const_char_ptr` | The formatted UUID |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uuid_parse ( apr_uuid_t * uuid , const char * uuid_str )
```

Parse a standard-format string into a UUID

**Native result:** `apr_status_t`.

**Call shape [`apr_uuid_parse`](../random.lm2#L248):**

```lm2
random\apr_util\uuid_parse(input_uuid input_uuid_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [uuid.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-94)

Source: [apr_uuid.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L64) · [apr_uuid.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_uuid.h#L69)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9754210f03d3130e"></a>
## `apr_xlate_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The codepage translation handle to close |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_close ( apr_xlate_t * convset )
```

Close a codepage translation handle.

Return APR_ENOTIMPL if charset transcoding is not available
in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_close`](../text.lm2#L9763):**

```lm2
text\unicode\apr_util\xlate_close(input_convset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [xlate.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-420) · [xlate.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-455)

Source: [apr_xlate.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L149) · [apr_xlate.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_da7b3914d672e787"></a>
## `apr_xlate_conv_buffer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `inbuf` | `const_char_ptr` | The address of the source buffer |
| `inbytes_left` | `@apr_size_t` | Input: the amount of input data to be translated Output: the amount of input data not yet translated |
| `outbuf` | `@char` | The address of the destination buffer |
| `outbytes_left` | `@apr_size_t` | Input: the size of the output buffer Output: the amount of the output buffer not yet used |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_buffer ( apr_xlate_t * convset , const char * inbuf , apr_size_t * inbytes_left , char * outbuf , apr_size_t * outbytes_left )
```

Convert a buffer of text from one codepage to another.

Returns APR_ENOTIMPL if charset transcoding is not available
in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).
Returns APR_INCOMPLETE if the input buffer ends in an incomplete
multi-byte character.

To correctly terminate the output buffer for some multi-byte
character set encodings, a final call must be made to this function
after the complete input string has been converted, passing
the inbuf and inbytes_left parameters as NULL.  (Note that this
mode only works from version 1.1.0 onwards)

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_conv_buffer`](../text.lm2#L9709):**

```lm2
text\unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [xlate.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-283) · [xlate.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-446)

Source: [apr_xlate.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L95) · [apr_xlate.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b72ba506e5089df"></a>
## `apr_xlate_conv_byte`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `inchar` | `uchar` | The single-byte character to convert. |

**LMX result type:** `apr_int32_t`.

```c
APU_DECLARE ( apr_int32_t ) apr_xlate_conv_byte ( apr_xlate_t * convset , unsigned char inchar )
```

Convert a single-byte character from one charset to another.

**Native result:** `apr_int32_t`.

warning: This only works when converting between single-byte character sets.
-1 will be returned if the conversion can't be performed.

**Call shape [`apr_xlate_conv_byte`](../text.lm2#L9735):**

```lm2
text\unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [xlate.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-409) · [xlate.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-440)

Source: [apr_xlate.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L138) · [apr_xlate.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L146)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9932eefd88a9c5ec"></a>
## `apr_xlate_conv_char`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `inchar` | `char` | The character to convert |
| `outchar` | `char` | The converted character |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_char ( apr_xlate_t * convset , char inchar , char outchar )
```

The purpose of apr_xlate_conv_char is to translate one character at a time. This needs to be written carefully so that it works with double-byte character sets.

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_conv_char`](../text.lm2#L9688):**

```lm2
text\unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [apr_xlate.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L125) · [apr_xlate.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L134)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3adafe90012d66e6"></a>
## `apr_xlate_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@@apr_xlate_t` | The handle to be filled in by this function |
| `topage` | `const_char_ptr` | The name of the target charset |
| `frompage` | `const_char_ptr` | The name of the source charset |
| `pool` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_open ( apr_xlate_t * * convset , const char * topage , const char * frompage , apr_pool_t * pool )
```

Set up for converting text from one charset to another.

Specify APR_DEFAULT_CHARSET for one of the charset
names to indicate the charset of the source code at
compile time.  This is useful if there are literal
strings in the source code which must be translated
according to the charset of the source code.
APR_DEFAULT_CHARSET is not useful if the source code
of the caller was not encoded in the same charset as
APR at compile time.

Specify APR_LOCALE_CHARSET for one of the charset
names to indicate the charset of the current locale.

Return APR_EINVAL if unable to procure a convset, or APR_ENOTIMPL
if charset transcoding is not available in this instance of
apr-util at all (i.e., APR_HAS_XLATE is undefined).

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_open`](../text.lm2#L9752):**

```lm2
text\unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [xlate.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-198) · [xlate.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-427)

Source: [apr_xlate.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L41) · [apr_xlate.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L66)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_26558b64b2b7c8b6"></a>
## `apr_xlate_sb_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `onoff` | `@int` | Output: whether or not the conversion is single-byte-only |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_sb_get ( apr_xlate_t * convset , int * onoff )
```

Find out whether or not the specified conversion is single-byte-only.

Return APR_ENOTIMPL if charset transcoding is not available
in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_sb_get`](../text.lm2#L9722):**

```lm2
text\unicode\apr_util\xlate_sb_get(input_convset input_onoff)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [xlate.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-277) · [xlate.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-435)

Source: [apr_xlate.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L84) · [apr_xlate.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xlate.h#L93)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e46d889bb6962659"></a>
## `apr_xml_empty_elem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `elem` | `@const_apr_xml_elem` | The XML element to empty |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_xml_empty_elem ( apr_pool_t * p , const apr_xml_elem * elem )
```

empty XML element

**Result:** the string that was stored in the XML element

**Call shape [`apr_xml_empty_elem`](../document.lm2#L107262):**

```lm2
document\xml\apr_util\xml_empty_elem(input_p input_elem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-976)

Source: [apr_xml.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L298) · [apr_xml.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L304)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6d7106be78076d98"></a>
## `apr_xml_insert_uri`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri_array` | `@apr_array_header_t` | array to insert into |
| `uri` | `const_char_ptr` | The uri to insert |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_xml_insert_uri ( apr_array_header_t * uri_array , const char * uri )
```

return the URI's (existing) index, or insert it and return a new index

**Result:** int The uri's index

**Call shape [`apr_xml_insert_uri`](../document.lm2#L107190):**

```lm2
document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-991)

Source: [apr_xml.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L329) · [apr_xml.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L335)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36e7bcad6e0d9fe8"></a>
## `apr_xml_parse_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool for allocating the parse results. |
| `parser` | `@@apr_xml_parser` | A pointer to *parser (needed so calling function can get errors), will be set to NULL on successful completion. |
| `ppdoc` | `@@apr_xml_doc` | A pointer to *apr_xml_doc (which has the parsed results in it) |
| `xmlfd` | `@apr_file_t` | A file to read from. |
| `buffer_length` | `apr_size_t` | Buffer length which would be suitable |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parse_file ( apr_pool_t * p , apr_xml_parser * * parser , apr_xml_doc * * ppdoc , apr_file_t * xmlfd , apr_size_t buffer_length )
```

Parse a File, producing a xml_doc

**Result:** Any errors found during parsing.

**Call shape [`apr_xml_parse_file`](../document.lm2#L107307):**

```lm2
document\xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-534)

Source: [apr_xml.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L217) · [apr_xml.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L227)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6e55c2f95b75803"></a>
## `apr_xml_parser_convert_doc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `pdoc` | `@apr_xml_doc` | The apr_xml_doc to convert. |
| `convset` | `@apr_xlate_t` | Character-set conversion descriptor applied to text in the parsed XML document. † |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_convert_doc ( apr_pool_t * p , apr_xml_doc * pdoc , apr_xlate_t * convset )
```

Convert parsed tree in EBCDIC

**Result:** Any errors found during conversion.

**Call shape [`apr_xml_parser_convert_doc`](../document.lm2#L107236):**

```lm2
document\xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-1067)

Source: [apr_xml.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L342) · [apr_xml.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L349)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3692513054f2805c"></a>
## `apr_xml_parser_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for allocating the parser and the parse results. |

**LMX result type:** `@apr_xml_parser`.

```c
APU_DECLARE ( apr_xml_parser * ) apr_xml_parser_create ( apr_pool_t * pool )
```

Create an XML parser

**Result:** The new parser.

**Call shape [`apr_xml_parser_create`](../document.lm2#L107366):**

```lm2
document\xml\apr_util\xml_parser_create(input_pool)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-403)

Source: [apr_xml.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L210) · [apr_xml.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L215)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3281e187ff1818ce"></a>
## `apr_xml_parser_done`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@apr_xml_parser` | The XML parser for parsing this data. |
| `pdoc` | `@@apr_xml_doc` | The resulting parse information. May be NULL to simply terminate the parsing without fetching the info. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_done ( apr_xml_parser * parser , apr_xml_doc * * pdoc )
```

Terminate the parsing and return the result Use apr_xml_parser_geterror() to get more error information.

**Result:** Any errors found during the final stage of parsing.

**Call shape [`apr_xml_parser_done`](../document.lm2#L107354):**

```lm2
document\xml\apr_util\xml_parser_done(input_parser input_pdoc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-471)

Source: [apr_xml.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L246) · [apr_xml.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L254)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_df4075d3db8503a9"></a>
## `apr_xml_parser_feed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@apr_xml_parser` | The XML parser for parsing this data. |
| `data` | `const_char_ptr` | The data to parse. |
| `len` | `apr_size_t` | The length of the data. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_feed ( apr_xml_parser * parser , const char * data , apr_size_t len )
```

Feed input into the parser Use apr_xml_parser_geterror() to get more error information.

**Result:** Any errors found during parsing.

**Call shape [`apr_xml_parser_feed`](../document.lm2#L107323):**

```lm2
document\xml\apr_util\xml_parser_feed(input_parser input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-464)

Source: [apr_xml.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L234) · [apr_xml.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L242)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d2bcfb720127f5a8"></a>
## `apr_xml_parser_geterror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@apr_xml_parser` | The XML parser to query for errors. |
| `errbuf` | `@char` | A buffer for storing error text. |
| `errbufsize` | `apr_size_t` | The length of the error text buffer. |

**LMX result type:** `@char`.

```c
APU_DECLARE ( char * ) apr_xml_parser_geterror ( apr_xml_parser * parser , char * errbuf , apr_size_t errbufsize )
```

Fetch additional error information from the parser.

**Result:** The error buffer

**Call shape [`apr_xml_parser_geterror`](../document.lm2#L107339):**

```lm2
document\xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-487)

Source: [apr_xml.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L257) · [apr_xml.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c30dc69229a2cc40"></a>
## `apr_xml_quote_elem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `elem` | `@apr_xml_elem` | The element to quote |

```c
APU_DECLARE ( void ) apr_xml_quote_elem ( apr_pool_t * p , apr_xml_elem * elem )
```

Quote an XML element

**Native result:** `void`.

**Call shape [`apr_xml_quote_elem`](../document.lm2#L107248):**

```lm2
document\xml\apr_util\xml_quote_elem(input_p input_elem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-925)

Source: [apr_xml.h:320](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L320) · [apr_xml.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L325)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_029c5d43f01e7863"></a>
## `apr_xml_quote_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `s` | `const_char_ptr` | The string to quote |
| `quotes` | `int` | If quotes is true, then replace '"' with '\"'. |

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apr_xml_quote_string ( apr_pool_t * p , const char * s , int quotes )
```

quote an XML string Replace '\<', '\>', and '\&' with '\<', '\>', and '\&'.

**Result:** The quoted string

note: If the string does not contain special characters, it is not
duplicated into the pool and the original string is returned.

**Call shape [`apr_xml_quote_string`](../document.lm2#L107206):**

```lm2
document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-606)

Source: [apr_xml.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L307) · [apr_xml.h:317](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L317)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c835d7d0cd1f2cf"></a>
## `apr_xml_to_text`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `elem` | `@const_apr_xml_elem` | The XML element to convert |
| `style` | `int` | How to covert the XML.  One of:  APR_XML_X2T_FULL                start tag, contents, end tag APR_XML_X2T_INNER               contents only APR_XML_X2T_LANG_INNER          xml:lang + inner contents APR_XML_X2T_FULL_NS_LANG        FULL + ns defns + xml:lang APR_XML_X2T_PARSED              original prefixes |
| `namespaces` | `@apr_array_header_t` | The namespace of the current XML element |
| `ns_map` | `@int` | Namespace mapping |
| `pbuf` | `const_char_ptr_ptr` | Buffer to put the converted text into |
| `psize` | `@apr_size_t` | Size of the converted text |

```c
APU_DECLARE ( void ) apr_xml_to_text ( apr_pool_t * p , const apr_xml_elem * elem , int style , apr_array_header_t * namespaces , int * ns_map , const char * * pbuf , apr_size_t * psize )
```

Converts an XML element tree to flat text

**Native result:** `void`.

**Call shape [`apr_xml_to_text`](../document.lm2#L107286):**

```lm2
document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apr_xml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-959)

Source: [apr_xml.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L269) · [apr_xml.h:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_xml.h#L286)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e32c57226c3109ba"></a>
## `apu_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pvsn` | `@apr_version_t` | Pointer to a version structure for returning the version information. |

```c
APU_DECLARE ( void ) apu_version ( apr_version_t * pvsn )
```

Return APR-util's version information information in a numeric form.

**Native result:** `void`.

**Call shape [`apu_version`](../os.lm2#L1985):**

```lm2
os\apr_util\apu_version(input_pvsn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [apu_version.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=en#line-22)

Source: [apu_version.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L121) · [apu_version.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L127)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ba740464e3b6fd1d"></a>
## `apu_version_string`

### Arguments

No arguments.

**LMX result type:** `const_char_ptr`.

```c
APU_DECLARE ( const char * ) apu_version_string ( void )
```

Return APU's version information as a string.

**Native result:** `const char *`.

**Call shape [`apu_version_string`](../os.lm2#L1961):**

```lm2
os\apr_util\apu_version_string()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [apu_version.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=en#line-34)

Source: [apu_version.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L129) · [apu_version.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apu_version.h#L130)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
