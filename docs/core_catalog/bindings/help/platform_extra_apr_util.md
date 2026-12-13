# platform_extra:apr_util — method reference

Pinned source version: `1.6.6`. License: Apache-2.0; bundled permissive notices retained.

<a id="example"></a>
## LMX example · `apr_base64_encode_len`

Size a Base64 destination for three input bytes, including the terminating zero.

```lm2
Base64Capacity:
    return: int
    run:
        int: sourceBytes := 3
        return: document\binary\apr_util\base64_encode_len(sourceBytes)
```

Three bytes encode to four characters. With the terminator the result needs 5 bytes.

[`apr_base64_encode_len`](#method-capi_4995926417c4fdcd)

## Practical examples

- [Build a public URL from parsed components](#scenario-more_systems_apu_uri_components)

## Function examples

[`apr_brigade_length`](#worked-capi_94d289b68256a79d) · [`apr_bucket_eos_make`](#worked-capi_e6f00a40ef700cb3) · [`apr_crypto_cleanup`](#worked-capi_d6bb21ee3e862880) · [`apr_crypto_init`](#worked-capi_9fc638f157ca79a3)

[`apr_dbd_transaction_mode_get`](#worked-capi_0de1514c4ba9fff3) · [`apr_dbm_delete`](#worked-capi_24b7bb54c796a78b) · [`apr_ldap_is_ldap_url`](#worked-capi_efbec99ade192405) · [`apr_md4_init`](#worked-capi_c98dc22cfc652bad)

[`apr_memcache_find_server_hash`](#worked-capi_2b6d3fc64f9f5bce) · [`apr_memcache_hash`](#worked-capi_8c3eacb21d55add6) · [`apr_queue_size`](#worked-capi_abec617f584ee888) · [`apr_redis_find_server_hash`](#worked-capi_0ea96f1bf90f2e84)

[`apr_rmm_addr_get`](#worked-capi_1c80865e12352976) · [`apr_rmm_destroy`](#worked-capi_4eee75ff7cdc2c0b) · [`apr_strmatch`](#worked-capi_43bcca599d1a80e1) · [`apr_strmatch_precompile`](#worked-capi_3e7359a2f60634b1)

[`apr_thread_pool_busy_count`](#worked-capi_204596c318ad5316) · [`apr_uri_port_of_scheme`](#worked-capi_83d297b6a90ebddd) · [`ldap_get_option`](#worked-capi_4aaa1548f62a4f22) · [`ldap_info`](#worked-capi_4b413b6d75915493)

[`ldap_init`](#worked-capi_48c47bb17372a2ab) · [`ldap_rebind_init`](#worked-capi_4d00e96a31030c5e) · [`ldap_set_option`](#worked-capi_2d6016c025484b8a) · [`ldap_ssl_deinit`](#worked-capi_91fcfa5753909a00)

[`ldap_ssl_init`](#worked-capi_7a3cacdf1c29c9b0)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a9549b41b334e9a4"></a>
## `apr_base64_decode`

Decode a string to plain text

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plain_dst` | `@char` | The destination string for the plain text |
| `coded_src` | `const: @char` | The encoded string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode ( char * plain_dst , const char * coded_src )
```

**Result:** the length of the plain text string

**Call shape [`apr_base64_decode`](../document.lm2#L583):**

```lm2
document\binary\apr_util\base64_decode(input_plain_dst input_coded_src)
```

**C implementation:** [apr_base64.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-145)

Source: [apr_base64.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-91) · [LMX adapter: document.lm2:574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-574) · [apr_base64.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-97) · [LMX adapter: document.lm2:574](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-574)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_998d539a33ca6761"></a>
## `apr_base64_decode_binary`

Decode an EBCDIC string to plain text

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `plain_dst` | `@uchar` | The destination string for the plain text |
| `coded_src` | `const: @char` | The encoded string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_binary ( unsigned char * plain_dst , const char * coded_src )
```

**Result:** the length of the plain text string

**Call shape [`apr_base64_decode_binary`](../document.lm2#L629):**

```lm2
document\binary\apr_util\base64_decode_binary(input_plain_dst input_coded_src)
```

**C implementation:** [apr_base64.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-165)

Source: [apr_base64.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-99) · [LMX adapter: document.lm2:620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-620) · [apr_base64.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-105) · [LMX adapter: document.lm2:620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-620)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_00006c3595fd9839"></a>
## `apr_base64_decode_len`

Determine the maximum buffer length required to decode the plain text string given the encoded string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coded_src` | `const: @char` | The encoded string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_decode_len ( const char * coded_src )
```

**Result:** the maximum required buffer length for the plain text string

**Call shape [`apr_base64_decode_len`](../document.lm2#L557):**

```lm2
document\binary\apr_util\base64_decode_len(input_coded_src)
```

**C implementation:** [apr_base64.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-132)

Source: [apr_base64.h:83](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-83) · [LMX adapter: document.lm2:550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-550) · [apr_base64.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-89) · [LMX adapter: document.lm2:550](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-550)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_becddb92e2c387dc"></a>
## `apr_base64_encode`

Encode a text string using base64encoding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coded_dst` | `@char` | The destination string for the encoded string. |
| `plain_src` | `const: @char` | The original string in plain text |
| `len_plain_src` | `int` | The length of the plain text string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode ( char * coded_dst , const char * plain_src , int len_plain_src )
```

**Result:** the length of the encoded string

**Call shape [`apr_base64_encode`](../document.lm2#L599):**

```lm2
document\binary\apr_util\base64_encode(input_coded_dst input_plain_src input_len_plain_src)
```

**C implementation:** [apr_base64.c:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-216)

Source: [apr_base64.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-62) · [LMX adapter: document.lm2:588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-588) · [apr_base64.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-69) · [LMX adapter: document.lm2:588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-588)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbd6edc84e2fb2f8"></a>
## `apr_base64_encode_binary`

Encode an EBCDIC string using base64encoding.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `coded_dst` | `@char` | The destination string for the encoded string. |
| `plain_src` | `const: @uchar` | The original string in plain text |
| `len_plain_src` | `int` | The length of the plain text string |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_binary ( char * coded_dst , const unsigned char * plain_src , int len_plain_src )
```

**Result:** the length of the encoded string

**Call shape [`apr_base64_encode_binary`](../document.lm2#L615):**

```lm2
document\binary\apr_util\base64_encode_binary(input_coded_dst input_plain_src input_len_plain_src)
```

**C implementation:** [apr_base64.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-257)

Source: [apr_base64.h:72](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-72) · [LMX adapter: document.lm2:604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-604) · [apr_base64.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-79) · [LMX adapter: document.lm2:604](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-604)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4995926417c4fdcd"></a>
## `apr_base64_encode_len`

Given the length of an un-encoded string, get the length of the encoded string.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `len` | `int` | the length of an unencoded string. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_base64_encode_len ( int len )
```

**Result:** the length of the string after it is encoded, including the
trailing \0

**Call shape [`apr_base64_encode_len`](../document.lm2#L569):**

```lm2
document\binary\apr_util\base64_encode_len(input_len)
```

**C implementation:** [apr_base64.c:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fencoding%2Fapr_base64.c&lang=en#line-209)

Source: [apr_base64.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-53) · [LMX adapter: document.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-562) · [apr_base64.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_base64.h&lang=en#line-60) · [LMX adapter: document.lm2:562](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-562)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5046a88d088390b0"></a>
## `apr_bcrypt_encode`

Encode a password using the bcrypt algorithm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pw` | `const: @char` | Password text from which the bcrypt password hash is generated. † |
| `count` | `uint` | The cost of the encoding, possible values are 4 to 31 |
| `salt` | `const: @uchar` | Pointer to binary data to be used as salt for the encoding |
| `salt_len` | `apr_size_t` | The size of the salt data (must be >= 16) |
| `out` | `@char` | The string to store the encoded password in |
| `out_len` | `apr_size_t` | The size of the result buffer (must be >= 61) |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bcrypt_encode ( const char * pw , unsigned int count , const unsigned char * salt , apr_size_t salt_len , char * out , apr_size_t out_len )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_bcrypt_encode`](../hash.lm2#L144):**

```lm2
hash\apr_util\bcrypt_encode(input_pw input_count input_salt input_salt_len input_out input_out_len)
```

**C implementation:** [apr_passwd.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=en#line-302)

Source: [apr_md5.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-142) · [LMX adapter: hash.lm2:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-128) · [apr_md5.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-151) · [LMX adapter: hash.lm2:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-128)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_189a4962e07b8dbe"></a>
## `apr_brigade_cleanup`

empty out an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list. This is similar to apr_brigade_destroy(), except that it does not deregister the brigade's pool cleanup function. Generally, you should use apr_brigade_destroy(). This function can be useful in situations where you have a single brigade that you wish to reuse many times by destroying all of the buckets in the brigade and putting new buckets into it later.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The bucket brigade to clean up |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_cleanup ( void * data )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_cleanup`](../seq.lm2#L1927):**

```lm2
seq\apr_util\brigade_cleanup(input_data)
```

**C implementation:** [apr_brigade.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-37)

Source: [apr_buckets.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-670) · [LMX adapter: seq.lm2:1918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1918) · [apr_buckets.h:681](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-681) · [LMX adapter: seq.lm2:1918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1918)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0617cc82c392d856"></a>
## `apr_brigade_create`

Create a new bucket brigade. The bucket brigade is originally empty.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to associate with the brigade.  Data is not allocated out of the pool, but a cleanup is registered. |
| `list` | `@apr_bucket_alloc_t` | The bucket allocator to use |

**LMX result type:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_create ( apr_pool_t * p , apr_bucket_alloc_t * list )
```

**Result:** The empty bucket brigade

**Call shape [`apr_brigade_create`](../seq.lm2#L1733):**

```lm2
seq\apr_util\brigade_create(input_p input_list)
```

**C implementation:** [apr_brigade.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-56)

Source: [apr_buckets.h:653](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-653) · [LMX adapter: seq.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1723) · [apr_buckets.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-660) · [LMX adapter: seq.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1723)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_447e3fcca0986361"></a>
## `apr_brigade_destroy`

destroy an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to destroy |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_destroy ( apr_bucket_brigade * b )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_destroy`](../seq.lm2#L2028):**

```lm2
seq\apr_util\brigade_destroy(input_b)
```

**C implementation:** [apr_brigade.c:50](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-50)

Source: [apr_buckets.h:663](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-663) · [LMX adapter: seq.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2021) · [apr_buckets.h:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-668) · [LMX adapter: seq.lm2:2021](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2021)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e491dc485252c07"></a>
## `apr_brigade_flatten`

Take a bucket brigade and store the data in a flat char*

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

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_flatten`](../seq.lm2#L1403):**

```lm2
seq\apr_util\brigade_flatten(input_bb input_c input_len)
```

**C implementation:** [apr_brigade.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-223)

Source: [apr_buckets.h:744](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-744) · [LMX adapter: seq.lm2:1392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1392) · [apr_buckets.h:751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-751) · [LMX adapter: seq.lm2:1392](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1392)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1bc42ae65b22cf34"></a>
## `apr_brigade_insert_file`

Utility function to insert a file (or a segment of a file) onto the end of the brigade. The file is split into multiple buckets if it is larger than the maximum size which can be represented by a single bucket.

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

**Result:** the last bucket inserted

**Call shape [`apr_brigade_insert_file`](../seq.lm2#L1387):**

```lm2
seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
```

**C implementation:** [apr_brigade.c:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-717)

Source: [apr_buckets.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-914) · [LMX adapter: seq.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1371) · [apr_buckets.h:926](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-926) · [LMX adapter: seq.lm2:1371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1371)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_94d289b68256a79d"></a>
## `apr_brigade_length`

Return the total length of the brigade.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_length`](../seq.lm2#L1314):**

```lm2
seq\apr_util\brigade_length(input_bb input_read_all input_length)
```

<a id="worked-capi_94d289b68256a79d"></a>
**LMX example · `apr_brigade_length`**

Call `brigade_length` once and compare the status with the one expected for this case.

```lm2
seq\apr_util\apr_status_t: observed := seq\apr_util\brigade_length(bb read_all length)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [apr_brigade.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-190)

Source: [apr_buckets.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-732) · [LMX adapter: seq.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1303) · [apr_buckets.h:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-740) · [LMX adapter: seq.lm2:1303](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1303)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef131b778bbf9bd"></a>
## `apr_brigade_partition`

Partition a bucket brigade at a given offset (in bytes from the start of the brigade). This is useful whenever a filter wants to use known ranges of bytes from the brigade; the ranges can even overlap. if APR_INCOMPLETE is returned, `after_point` will be set to the brigade sentinel.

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

**Result:** APR_SUCCESS on success, APR_INCOMPLETE if the contents of the
brigade were shorter than `point`, or an error code.

**Call shape [`apr_brigade_partition`](../seq.lm2#L1298):**

```lm2
seq\apr_util\brigade_partition(input_b input_point input_after_point)
```

**C implementation:** [apr_brigade.c:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-104)

Source: [apr_buckets.h:716](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-716) · [LMX adapter: seq.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1284) · [apr_buckets.h:728](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-728) · [LMX adapter: seq.lm2:1284](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1284)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4017f4a198db6b8e"></a>
## `apr_brigade_pflatten`

Creates a pool-allocated string representing a flat bucket brigade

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

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_pflatten`](../seq.lm2#L1420):**

```lm2
seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
```

**C implementation:** [apr_brigade.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-270)

Source: [apr_buckets.h:755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-755) · [LMX adapter: seq.lm2:1408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1408) · [apr_buckets.h:762](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-762) · [LMX adapter: seq.lm2:1408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14bed5b213762021"></a>
## `apr_brigade_printf`

Evaluate a printf and put the resulting string at the end of the bucket brigade. ... The arguments to fill out the format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to write to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `fmt` | `const: @char` | The format of the string to write |
| `varargs` | `[]lmx` | Array containing the additional typed arguments for this native call. † |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_brigade_printf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , ... ) __attribute__ ( ( format ( printf , 4 , 5 ) ) )
```

**Result:** APR_SUCCESS or error code

**Call form `apr_brigade_printf`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_brigade.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-639)

Source: [apr_buckets.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-883) · [LMX description: platform_extra_apr_util.lmx:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-161) · [apr_buckets.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-893) · [LMX description: platform_extra_apr_util.lmx:161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-161)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16d79b2ed9bfbb43"></a>
## `apr_brigade_putc`

This function writes a character into a bucket brigade.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `c` | `const: char` | The character to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_putc ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char c )
```

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_putc`](../seq.lm2#L1183):**

```lm2
seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
```

**C implementation:** [apr_brigade.c:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-432)

Source: [apr_buckets.h:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-859) · [LMX adapter: seq.lm2:1170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1170) · [apr_buckets.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-867) · [LMX adapter: seq.lm2:1170](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1170)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29fbe6564f9a7346"></a>
## `apr_brigade_puts`

This function writes a string into a bucket brigade.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `bb` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `str` | `const: @char` | The string to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_puts ( apr_bucket_brigade * bb , apr_brigade_flush flush , void * ctx , const char * str )
```

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_puts`](../seq.lm2#L1201):**

```lm2
seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
```

**C implementation:** [apr_brigade.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-619)

Source: [apr_buckets.h:847](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-847) · [LMX adapter: seq.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1188) · [apr_buckets.h:855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-855) · [LMX adapter: seq.lm2:1188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1188)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_930c0b1f076e2e2e"></a>
## `apr_brigade_putstrs`

This function writes an unspecified number of strings into a bucket brigade. ... The strings to add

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

**Result:** APR_SUCCESS or error code

**Call form `apr_brigade_putstrs`:** variadic arguments require a finite typed specialization

**C implementation:** [apr_brigade.c:626](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-626)

Source: [apr_buckets.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-871) · [LMX description: platform_extra_apr_util.lmx:164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-164) · [apr_buckets.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-879) · [LMX description: platform_extra_apr_util.lmx:164](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-164)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b96fa0f5966f6f"></a>
## `apr_brigade_split`

Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade. Buckets from e to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to split |
| `e` | `@apr_bucket` | The first bucket to move |

**LMX result type:** `@apr_bucket_brigade`.

```c
APU_DECLARE ( apr_bucket_brigade * ) apr_brigade_split ( apr_bucket_brigade * b , apr_bucket * e )
```

**Result:** The new brigade

**Call shape [`apr_brigade_split`](../seq.lm2#L1329):**

```lm2
seq\apr_util\brigade_split(input_b input_e)
```

<details>
<summary>Details from the library documentation</summary>

warning: Note that this function always allocates a new brigade
so memory consumption should be carefully considered.

</details>

**C implementation:** [apr_brigade.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-98)

Source: [apr_buckets.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-702) · [LMX adapter: seq.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1319) · [apr_buckets.h:713](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-713) · [LMX adapter: seq.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1319)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_295c5b2a8dee77da"></a>
## `apr_brigade_split_ex`

Move the buckets from the tail end of the existing brigade `b` into the brigade `a.` If `a` is NULL a new brigade is created. Buckets from `e` to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade `a.`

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

**Result:** The brigade supplied in `a` or a new one if `a` was NULL.

**Call shape [`apr_brigade_split_ex`](../seq.lm2#L1366):**

```lm2
seq\apr_util\brigade_split_ex(input_b input_e input_a)
```

<details>
<summary>Details from the library documentation</summary>

warning: Note that this function allocates a new brigade if `a` is
NULL so memory consumption should be carefully considered.

</details>

**C implementation:** [apr_brigade.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-71)

Source: [apr_buckets.h:683](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-683) · [LMX adapter: seq.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1352) · [apr_buckets.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-698) · [LMX adapter: seq.lm2:1352](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1352)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_af1b891db5d65d5e"></a>
## `apr_brigade_split_line`

Split a brigade to represent one LF line.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_split_line`](../seq.lm2#L1347):**

```lm2
seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
```

**C implementation:** [apr_brigade.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-306)

Source: [apr_buckets.h:767](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-767) · [LMX adapter: seq.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1334) · [apr_buckets.h:775](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-775) · [LMX adapter: seq.lm2:1334](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1334)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3a9458a92a269002"></a>
## `apr_brigade_to_iovec`

Create an iovec of the elements in a bucket_brigade... return number of elements used. This is useful for writing to a file or to the network efficiently.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_brigade_to_iovec`](../seq.lm2#L1437):**

```lm2
seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
```

**C implementation:** [apr_brigade.c:364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-364)

Source: [apr_buckets.h:780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-780) · [LMX adapter: seq.lm2:1425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1425) · [apr_buckets.h:789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-789) · [LMX adapter: seq.lm2:1425](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1425)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e6e791eab13941b"></a>
## `apr_brigade_vprintf`

Evaluate a printf and put the resulting string at the end of the bucket brigade.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The brigade to write to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `fmt` | `const: @char` | The format of the string to write |
| `va` | `va_list` | The arguments to fill out the format |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_vprintf ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * fmt , va_list va )
```

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_vprintf`](../seq.lm2#L1241):**

```lm2
seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
```

**C implementation:** [apr_brigade.c:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-687)

Source: [apr_buckets.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-899) · [LMX adapter: seq.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1226) · [apr_buckets.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-909) · [LMX adapter: seq.lm2:1226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1226)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c258f019b916cec6"></a>
## `apr_brigade_vputstrs`

This function writes a list of strings into a bucket brigade.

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

**Result:** APR_SUCCESS or error code.

**Call shape [`apr_brigade_vputstrs`](../seq.lm2#L1279):**

```lm2
seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
```

**C implementation:** [apr_brigade.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-399)

Source: [apr_buckets.h:792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-792) · [LMX adapter: seq.lm2:1266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1266) · [apr_buckets.h:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-800) · [LMX adapter: seq.lm2:1266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1266)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5e51269f3b37d21a"></a>
## `apr_brigade_write`

This function writes a string into a bucket brigade.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `str` | `const: @char` | The string to add |
| `nbyte` | `apr_size_t` | The number of bytes to write |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_write ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const char * str , apr_size_t nbyte )
```

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_write`](../seq.lm2#L1221):**

```lm2
seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [apr_brigade.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-439)

Source: [apr_buckets.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-805) · [LMX adapter: seq.lm2:1206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1206) · [apr_buckets.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-828) · [LMX adapter: seq.lm2:1206](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1206)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eb1f1773734938e"></a>
## `apr_brigade_writev`

This function writes multiple strings into a bucket brigade.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket_brigade` | The bucket brigade to add to |
| `flush` | `apr_brigade_flush` | The flush function to use if the brigade is full |
| `ctx` | `@` | The structure to pass to the flush function |
| `vec` | `const: @struct_iovec` | The strings to add (address plus length for each) |
| `nvec` | `apr_size_t` | The number of entries in iovec |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_brigade_writev ( apr_bucket_brigade * b , apr_brigade_flush flush , void * ctx , const struct iovec * vec , apr_size_t nvec )
```

**Result:** APR_SUCCESS or error code

**Call shape [`apr_brigade_writev`](../seq.lm2#L1261):**

```lm2
seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
```

**C implementation:** [apr_brigade.c:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-498)

Source: [apr_buckets.h:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-832) · [LMX adapter: seq.lm2:1246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1246) · [apr_buckets.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-841) · [LMX adapter: seq.lm2:1246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1246)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa38629d5d1b489"></a>
## `apr_bucket_alloc`

Allocate memory for use by the buckets.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `apr_size_t` | The amount to allocate. |
| `list` | `@apr_bucket_alloc_t` | The allocator from which to allocate the memory. |

**LMX result type:** `@`.

```c
APU_DECLARE_NONSTD ( void * ) apr_bucket_alloc ( apr_size_t size , apr_bucket_alloc_t * list )
```

**Native result:** `void *`.

**Call shape [`apr_bucket_alloc`](../seq.lm2#L1033):**

```lm2
seq\apr_util\bucket_alloc(input_size input_list)
```

**C implementation:** [apr_buckets_alloc.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-156)

Source: [apr_buckets.h:978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-978) · [LMX adapter: seq.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1025) · [apr_buckets.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-983) · [LMX adapter: seq.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1025)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c12bf88b69b8a5"></a>
## `apr_bucket_alloc_aligned_floor`

Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The allocator from which to the memory would be allocated. |
| `size` | `apr_size_t` | The requested size. |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE_NONSTD ( apr_size_t ) apr_bucket_alloc_aligned_floor ( apr_bucket_alloc_t * list , apr_size_t size ) __attribute__ ( ( nonnull ( 1 ) ) )
```

**Result:** The corresponding aligned/floored size.

**Call shape [`apr_bucket_alloc_aligned_floor`](../seq.lm2#L1112):**

```lm2
seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
```

**C implementation:** [apr_buckets_alloc.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-125)

Source: [apr_buckets.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-966) · [LMX adapter: seq.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1102) · [apr_buckets.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-974) · [LMX adapter: seq.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1102)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_495c547084212257"></a>
## `apr_bucket_alloc_create`

Create a bucket allocator. The reason the allocator gets its memory from the pool's apr_allocator_t rather than from the pool itself is because the bucket allocator will free large memory blocks back to the allocator when it's done with them, thereby preventing memory footprint growth that would occur if we allocated from the pool.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | This pool's underlying apr_allocator_t is used to allocate memory for the bucket allocator.  When the pool is destroyed, the bucket allocator's cleanup routine will free all memory that has been allocated from it. |

**LMX result type:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create ( apr_pool_t * p )
```

**Native result:** `apr_bucket_alloc_t *`.

**Call shape [`apr_bucket_alloc_create`](../seq.lm2#L2043):**

```lm2
seq\apr_util\bucket_alloc_create(input_p)
```

<details>
<summary>Details from the library documentation</summary>

warning: The allocator must never be used by more than one thread at a time.

</details>

**C implementation:** [apr_buckets_alloc.c:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-63)

Source: [apr_buckets.h:935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-935) · [LMX adapter: seq.lm2:2033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2033) · [apr_buckets.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-948) · [LMX adapter: seq.lm2:2033](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2033)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fcd663738e803ff"></a>
## `apr_bucket_alloc_create_ex`

Create a bucket allocator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@apr_allocator_t` | This apr_allocator_t is used to allocate both the bucket allocator and all memory handed out by the bucket allocator.  The caller is responsible for destroying the bucket allocator and the apr_allocator_t -- no automatic cleanups will happen. |

**LMX result type:** `@apr_bucket_alloc_t`.

```c
APU_DECLARE_NONSTD ( apr_bucket_alloc_t * ) apr_bucket_alloc_create_ex ( apr_allocator_t * allocator )
```

**Native result:** `apr_bucket_alloc_t *`.

**Call shape [`apr_bucket_alloc_create_ex`](../seq.lm2#L1965):**

```lm2
seq\apr_util\bucket_alloc_create_ex(input_allocator)
```

<details>
<summary>Details from the library documentation</summary>

warning: The allocator must never be used by more than one thread at a time.

</details>

**C implementation:** [apr_buckets_alloc.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-92)

Source: [apr_buckets.h:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-950) · [LMX adapter: seq.lm2:1957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1957) · [apr_buckets.h:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-958) · [LMX adapter: seq.lm2:1957](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1957)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cbe29002b4e8233a"></a>
## `apr_bucket_alloc_destroy`

Destroy a bucket allocator.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The allocator to be destroyed |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_alloc_destroy ( apr_bucket_alloc_t * list )
```

**Native result:** `void`.

**Call shape [`apr_bucket_alloc_destroy`](../seq.lm2#L2016):**

```lm2
seq\apr_util\bucket_alloc_destroy(input_list)
```

**C implementation:** [apr_buckets_alloc.c:112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-112)

Source: [apr_buckets.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-960) · [LMX adapter: seq.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2011) · [apr_buckets.h:964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-964) · [LMX adapter: seq.lm2:2011](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2011)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_465f71e3af48ea5c"></a>
## `apr_bucket_copy_notimpl`

A place holder function that signifies that the copy function was not implemented for this bucket

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `e` | `@apr_bucket` | The bucket to copy |
| `c` | `@@apr_bucket` | Returns a pointer to the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_copy_notimpl ( apr_bucket * e , apr_bucket * * c )
```

**Result:** APR_ENOTIMPL

**Call shape [`apr_bucket_copy_notimpl`](../seq.lm2#L1662):**

```lm2
seq\apr_util\bucket_copy_notimpl(input_e input_c)
```

**C implementation:** [apr_buckets.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-37)

Source: [apr_buckets.h:1152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1152) · [LMX adapter: seq.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1653) · [apr_buckets.h:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1159) · [LMX adapter: seq.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1653)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c8accfc0286e9c2e"></a>
## `apr_bucket_destroy_noop`

A place holder function that signifies that this bucket does not need to do anything special to be destroyed. That's only the case for buckets that either have no data (metadata buckets) or buckets whose data pointer points to something that's not a bucket-type-specific structure, as with simple buckets where data points to a string and pipe buckets where data points directly to the apr_file_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The bucket data to destroy |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_destroy_noop ( void * data )
```

**Native result:** `void`.

**Call shape [`apr_bucket_destroy_noop`](../seq.lm2#L1952):**

```lm2
seq\apr_util\bucket_destroy_noop(input_data)
```

**C implementation:** [apr_buckets.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-43)

Source: [apr_buckets.h:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1162) · [LMX adapter: seq.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1944) · [apr_buckets.h:1171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1171) · [LMX adapter: seq.lm2:1944](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1944)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b809c9baf30197b2"></a>
## `apr_bucket_eos_create`

Create an End of Stream bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_create ( apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_eos_create`](../seq.lm2#L1999):**

```lm2
seq\apr_util\bucket_eos_create(input_list)
```

**C implementation:** [apr_buckets_eos.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-37)

Source: [apr_buckets.h:1337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1337) · [LMX adapter: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1991) · [apr_buckets.h:1343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1343) · [LMX adapter: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1991)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6f00a40ef700cb3"></a>
## `apr_bucket_eos_make`

Make the bucket passed in an EOS bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into an EOS bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_eos_make ( apr_bucket * b )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_eos_make`](../seq.lm2#L1978):**

```lm2
seq\apr_util\bucket_eos_make(input_b)
```

<a id="worked-capi_e6f00a40ef700cb3"></a>
**LMX example · `apr_bucket_eos_make`**

Save the address returned by `bucket_eos_make` and check it before accessing the data.

```lm2
@seq\apr_util\apr_bucket: address := seq\apr_util\bucket_eos_make(b)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [apr_buckets_eos.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-27)

Source: [apr_buckets.h:1345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1345) · [LMX adapter: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1970) · [apr_buckets.h:1352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1352) · [LMX adapter: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1970)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ef445fe02ca12a5"></a>
## `apr_bucket_file_create`

Create a bucket referring to a file. If the file is truncated such that the segment of the file referenced by the bucket no longer exists, an attempt to read from the bucket will fail with APR_EOF. apr_brigade_insert_file() should generally be used to insert files into brigades, since that function can correctly handle large file issues.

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

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_file_create`](../seq.lm2#L1686):**

```lm2
seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
```

**C implementation:** [apr_buckets_file.c:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-174)

Source: [apr_buckets.h:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1537) · [LMX adapter: seq.lm2:1667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1667) · [apr_buckets.h:1553](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1553) · [LMX adapter: seq.lm2:1667](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1667)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_958f6e27605bd115"></a>
## `apr_bucket_file_enable_mmap`

Enable or disable memory-mapping for a FILE bucket (default is enabled)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket |
| `enabled` | `int` | Whether memory-mapping should be enabled |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_enable_mmap ( apr_bucket * b , int enabled )
```

**Result:** APR_SUCCESS normally, or an error code if the operation fails

**Call shape [`apr_bucket_file_enable_mmap`](../seq.lm2#L1513):**

```lm2
seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
```

**C implementation:** [apr_buckets_file.c:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-187)

Source: [apr_buckets.h:1573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1573) · [LMX adapter: seq.lm2:1504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1504) · [apr_buckets.h:1579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1579) · [LMX adapter: seq.lm2:1504](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1504)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8857cc632d12dd5e"></a>
## `apr_bucket_file_make`

Make the bucket passed in a bucket refer to a file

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

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_file_make`](../seq.lm2#L1568):**

```lm2
seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
```

**C implementation:** [apr_buckets_file.c:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-154)

Source: [apr_buckets.h:1559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1559) · [LMX adapter: seq.lm2:1552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1552) · [apr_buckets.h:1569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1569) · [LMX adapter: seq.lm2:1552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1552)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58719e0168f97e21"></a>
## `apr_bucket_file_set_buf_size`

Set the size of the read buffer allocated by a FILE bucket (default is `APR_BUCKET_BUFF_SIZE`) memory-mapping is disabled only) Relevant/used only when memory-mapping is disabled (@see apr_bucket_file_enable_mmap)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket |
| `size` | `apr_size_t` | Size of the allocated buffers |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_bucket_file_set_buf_size ( apr_bucket * b , apr_size_t size )
```

**Result:** APR_SUCCESS normally, or an error code if the operation fails

**Call shape [`apr_bucket_file_set_buf_size`](../seq.lm2#L1152):**

```lm2
seq\apr_util\bucket_file_set_buf_size(input_b input_size)
```

**C implementation:** [apr_buckets_file.c:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-199)

Source: [apr_buckets.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1582) · [LMX adapter: seq.lm2:1142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1142) · [apr_buckets.h:1592](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1592) · [LMX adapter: seq.lm2:1142](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1142)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_16b38b973d744f16"></a>
## `apr_bucket_flush_create`

Create a flush bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_create ( apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_flush_create`](../seq.lm2#L2007):**

```lm2
seq\apr_util\bucket_flush_create(input_list)
```

**C implementation:** [apr_buckets_flush.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-37)

Source: [apr_buckets.h:1354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1354) · [LMX adapter: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1991) · [apr_buckets.h:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1361) · [LMX adapter: seq.lm2:1991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1991)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c852c4c74faf88dd"></a>
## `apr_bucket_flush_make`

Make the bucket passed in a FLUSH bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a FLUSH bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_flush_make ( apr_bucket * b )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_flush_make`](../seq.lm2#L1986):**

```lm2
seq\apr_util\bucket_flush_make(input_b)
```

**C implementation:** [apr_buckets_flush.c:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-27)

Source: [apr_buckets.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1363) · [LMX adapter: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1970) · [apr_buckets.h:1370](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1370) · [LMX adapter: seq.lm2:1970](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1970)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bd5c5da21d4da640"></a>
## `apr_bucket_free`

Free memory previously allocated with apr_bucket_alloc().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `block` | `@` | The block of memory to be freed. |

```c
APU_DECLARE_NONSTD ( void ) apr_bucket_free ( void * block )
```

**Native result:** `void`.

**Call shape [`apr_bucket_free`](../seq.lm2#L1914):**

```lm2
seq\apr_util\bucket_free(input_block)
```

**C implementation:** [apr_buckets_alloc.c:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-221)

Source: [apr_buckets.h:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-985) · [LMX adapter: seq.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1909) · [apr_buckets.h:989](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-989) · [LMX adapter: seq.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1909)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bb4b1b2cbd3241ef"></a>
## `apr_bucket_heap_create`

Create a bucket referring to memory on the heap. If the caller asks for the data to be copied, this function always allocates 4K of memory so that more data can be added to the bucket without requiring another allocation. Therefore not all the data may be put into the bucket. If copying is not requested then the bucket takes over responsibility for free()ing the memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @char` | The buffer to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the buffer to insert. |
| `free_func` | `apr_bucket_heap_create_free_func_callback` | Function to use to free the data; NULL indicates that the bucket should make a copy of the data |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_create ( const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) , apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_heap_create`](../seq.lm2#L1054):**

```lm2
seq\apr_util\bucket_heap_create(input_buf input_nbyte input_free_func input_list)
```

**C implementation:** [apr_buckets_heap.c:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-76)

Source: [apr_buckets.h:1416](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1416) · [LMX adapter: seq.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1038) · [apr_buckets.h:1430](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1430) · [LMX adapter: seq.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1038)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_28aed4ba2b764747"></a>
## `apr_bucket_heap_make`

Make the bucket passed in a bucket refer to heap data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a HEAP bucket |
| `buf` | `const: @char` | The buffer to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the buffer to insert. |
| `free_func` | `apr_bucket_heap_make_free_func_callback` | Function to use to free the data; NULL indicates that the bucket should make a copy of the data |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_heap_make ( apr_bucket * b , const char * buf , apr_size_t nbyte , void ( * free_func ) ( void * data ) )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_heap_make`](../seq.lm2#L1481):**

```lm2
seq\apr_util\bucket_heap_make(input_b input_buf input_nbyte input_free_func)
```

**C implementation:** [apr_buckets_heap.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_heap.c&lang=en#line-43)

Source: [apr_buckets.h:1434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1434) · [LMX adapter: seq.lm2:1467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1467) · [apr_buckets.h:1443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1443) · [LMX adapter: seq.lm2:1467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1467)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d4bf645cd002b30f"></a>
## `apr_bucket_immortal_create`

Create a bucket referring to long-lived data.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @char` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_immortal_create`](../seq.lm2#L1070):**

```lm2
seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
```

**C implementation:** [apr_buckets_simple.c:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-68)

Source: [apr_buckets.h:1372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1372) · [LMX adapter: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1059) · [apr_buckets.h:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1379) · [LMX adapter: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1059)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4559eed0add1a882"></a>
## `apr_bucket_immortal_make`

Make the bucket passed in a bucket refer to long-lived data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a IMMORTAL bucket |
| `buf` | `const: @char` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_immortal_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_immortal_make`](../seq.lm2#L1453):**

```lm2
seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
```

**C implementation:** [apr_buckets_simple.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-56)

Source: [apr_buckets.h:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1383) · [LMX adapter: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1442) · [apr_buckets.h:1390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1390) · [LMX adapter: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa53ccef35c61dcb"></a>
## `apr_bucket_mmap_create`

Create a bucket referring to mmap()ed memory.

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

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_mmap_create`](../seq.lm2#L1718):**

```lm2
seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
```

**C implementation:** [apr_buckets_mmap.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-90)

Source: [apr_buckets.h:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1474) · [LMX adapter: seq.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1705) · [apr_buckets.h:1483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1483) · [LMX adapter: seq.lm2:1705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1705)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85dce27e290cab57"></a>
## `apr_bucket_mmap_make`

Make the bucket passed in a bucket refer to an MMAP'ed file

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

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_mmap_make`](../seq.lm2#L1586):**

```lm2
seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
```

**C implementation:** [apr_buckets_mmap.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-71)

Source: [apr_buckets.h:1488](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1488) · [LMX adapter: seq.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1573) · [apr_buckets.h:1497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1497) · [LMX adapter: seq.lm2:1573](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1573)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c6d57eff7fad9ada"></a>
## `apr_bucket_pipe_create`

Create a bucket referring to a pipe.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thispipe` | `@apr_file_t` | The pipe to put in the bucket |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_create ( apr_file_t * thispipe , apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pipe_create`](../seq.lm2#L1700):**

```lm2
seq\apr_util\bucket_pipe_create(input_thispipe input_list)
```

**C implementation:** [apr_buckets_pipe.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-101)

Source: [apr_buckets.h:1519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1519) · [LMX adapter: seq.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1691) · [apr_buckets.h:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1525) · [LMX adapter: seq.lm2:1691](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1691)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8f805a9c42a84db8"></a>
## `apr_bucket_pipe_make`

Make the bucket passed in a bucket refer to a pipe

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a PIPE bucket |
| `thispipe` | `@apr_file_t` | The pipe to put in the bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pipe_make ( apr_bucket * b , apr_file_t * thispipe )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pipe_make`](../seq.lm2#L1547):**

```lm2
seq\apr_util\bucket_pipe_make(input_b input_thispipe)
```

**C implementation:** [apr_buckets_pipe.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-78)

Source: [apr_buckets.h:1528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1528) · [LMX adapter: seq.lm2:1538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1538) · [apr_buckets.h:1534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1534) · [LMX adapter: seq.lm2:1538](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1538)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5238a5162854a807"></a>
## `apr_bucket_pool_create`

Create a bucket referring to memory allocated from a pool.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @char` | The buffer to insert into the bucket |
| `length` | `apr_size_t` | The number of bytes referred to by this bucket |
| `pool` | `@apr_pool_t` | The pool the memory was allocated from |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_create ( const char * buf , apr_size_t length , apr_pool_t * pool , apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pool_create`](../seq.lm2#L1097):**

```lm2
seq\apr_util\bucket_pool_create(input_buf input_length input_pool input_list)
```

**C implementation:** [apr_buckets_pool.c:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-122)

Source: [apr_buckets.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1447) · [LMX adapter: seq.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1084) · [apr_buckets.h:1456](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1456) · [LMX adapter: seq.lm2:1084](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1084)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5d399f3896f3f0c7"></a>
## `apr_bucket_pool_make`

Make the bucket passed in a bucket refer to pool data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a pool bucket |
| `buf` | `const: @char` | The buffer to insert into the bucket |
| `length` | `apr_size_t` | The number of bytes referred to by this bucket |
| `pool` | `@apr_pool_t` | The pool the memory was allocated from |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_pool_make ( apr_bucket * b , const char * buf , apr_size_t length , apr_pool_t * pool )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_pool_make`](../seq.lm2#L1499):**

```lm2
seq\apr_util\bucket_pool_make(input_b input_buf input_length input_pool)
```

**C implementation:** [apr_buckets_pool.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pool.c&lang=en#line-93)

Source: [apr_buckets.h:1461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1461) · [LMX adapter: seq.lm2:1486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1486) · [apr_buckets.h:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1469) · [LMX adapter: seq.lm2:1486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1486)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3ee05dd7b792069"></a>
## `apr_bucket_setaside_noop`

This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function. This is appropriate for buckets that have "immortal" data -- the data will live at least as long as the bucket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@apr_bucket` | The bucket to setaside |
| `pool` | `@apr_pool_t` | The pool defining the desired lifetime of the bucket data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_noop ( apr_bucket * data , apr_pool_t * pool )
```

**Result:** APR_SUCCESS

**Call shape [`apr_bucket_setaside_noop`](../seq.lm2#L1602):**

```lm2
seq\apr_util\bucket_setaside_noop(input_data input_pool)
```

**C implementation:** [apr_buckets.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-19)

Source: [apr_buckets.h:1120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1120) · [LMX adapter: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1591) · [apr_buckets.h:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1129) · [LMX adapter: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ce9b04c2a1a50a02"></a>
## `apr_bucket_setaside_notimpl`

A place holder function that signifies that the setaside function was not implemented for this bucket

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@apr_bucket` | The bucket to setaside |
| `pool` | `@apr_pool_t` | The pool defining the desired lifetime of the bucket data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_setaside_notimpl ( apr_bucket * data , apr_pool_t * pool )
```

**Result:** APR_ENOTIMPL

**Call shape [`apr_bucket_setaside_notimpl`](../seq.lm2#L1610):**

```lm2
seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
```

**C implementation:** [apr_buckets.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-25)

Source: [apr_buckets.h:1132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1132) · [LMX adapter: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1591) · [apr_buckets.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1139) · [LMX adapter: seq.lm2:1591](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1591)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5faa19b502e2fb9e"></a>
## `apr_bucket_shared_copy`

Copy a refcounted bucket, incrementing the reference count. Most reference-counting bucket types will be able to use this function as their copy function without any additional type-specific handling.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_bucket` | The bucket to copy |
| `b` | `@@apr_bucket` | Returns a pointer to the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_copy ( apr_bucket * a , apr_bucket * * b )
```

**Result:** APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_shared_copy`](../seq.lm2#L1639):**

```lm2
seq\apr_util\bucket_shared_copy(input_a input_b)
```

**C implementation:** [apr_buckets_refcount.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-33)

Source: [apr_buckets.h:1312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1312) · [LMX adapter: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1629) · [apr_buckets.h:1321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1321) · [LMX adapter: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1629)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a5966b2f9444a8d4"></a>
## `apr_bucket_shared_destroy`

Decrement the refcount of the data in the bucket. This function should only be called by type-specific bucket destruction functions.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | The private data pointer from the bucket to be destroyed |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_bucket_shared_destroy ( void * data )
```

**Result:** TRUE or FALSE; TRUE if the reference count is now
zero, indicating that the shared resource itself can
be destroyed by the caller.

**Call shape [`apr_bucket_shared_destroy`](../seq.lm2#L1940):**

```lm2
seq\apr_util\bucket_shared_destroy(input_data)
```

**C implementation:** [apr_buckets_refcount.c:44](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-44)

Source: [apr_buckets.h:1288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1288) · [LMX adapter: seq.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1931) · [apr_buckets.h:1296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1296) · [LMX adapter: seq.lm2:1931](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1931)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c55598af80105969"></a>
## `apr_bucket_shared_make`

Initialize a bucket containing reference-counted data that may be shared. The caller must allocate the bucket if necessary and initialize its type-dependent fields, and allocate and initialize its own private data structure. This function should only be called by type-specific bucket creation functions.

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

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_shared_make`](../seq.lm2#L1533):**

```lm2
seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
```

**C implementation:** [apr_buckets_refcount.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-51)

Source: [apr_buckets.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1270) · [LMX adapter: seq.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1518) · [apr_buckets.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1284) · [LMX adapter: seq.lm2:1518](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1518)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e939898eca2903cd"></a>
## `apr_bucket_shared_split`

Split a bucket into two at the given point, and adjust the refcount to the underlying data. Most reference-counting bucket types will be able to use this function as their split function without any additional type-specific handling.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to be split |
| `point` | `apr_size_t` | The offset of the first byte in the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_shared_split ( apr_bucket * b , apr_size_t point )
```

**Result:** APR_EINVAL if the point is not within the bucket;
APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_shared_split`](../seq.lm2#L1128):**

```lm2
seq\apr_util\bucket_shared_split(input_b input_point)
```

**C implementation:** [apr_buckets_refcount.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-19)

Source: [apr_buckets.h:1298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1298) · [LMX adapter: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1117) · [apr_buckets.h:1309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1309) · [LMX adapter: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fa64cb98902e85f4"></a>
## `apr_bucket_simple_copy`

Copy a simple bucket. Most non-reference-counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their copy function without any additional type-specific handling.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `@apr_bucket` | The bucket to copy |
| `b` | `@@apr_bucket` | Returns a pointer to the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_copy ( apr_bucket * a , apr_bucket * * b )
```

**Result:** APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_simple_copy`](../seq.lm2#L1649):**

```lm2
seq\apr_util\bucket_simple_copy(input_a input_b)
```

**C implementation:** [apr_buckets_simple.c:19](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-19)

Source: [apr_buckets.h:1254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1254) · [LMX adapter: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1629) · [apr_buckets.h:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1264) · [LMX adapter: seq.lm2:1629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1629)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1f341daac9b324bb"></a>
## `apr_bucket_simple_split`

Split a simple bucket into two at the given point. Most non-reference counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their split function without any additional type-specific handling.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to be split |
| `point` | `apr_size_t` | The offset of the first byte in the new bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_simple_split ( apr_bucket * b , apr_size_t point )
```

**Result:** APR_EINVAL if the point is not within the bucket;
APR_ENOMEM if allocation failed;
or APR_SUCCESS

**Call shape [`apr_bucket_simple_split`](../seq.lm2#L1138):**

```lm2
seq\apr_util\bucket_simple_split(input_b input_point)
```

**C implementation:** [apr_buckets_simple.c:28](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-28)

Source: [apr_buckets.h:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1240) · [LMX adapter: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1117) · [apr_buckets.h:1251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1251) · [LMX adapter: seq.lm2:1117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d1cf72281c1fbb59"></a>
## `apr_bucket_socket_create`

Create a bucket referring to a socket.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thissock` | `@apr_socket_t` | The socket to put in the bucket |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_create ( apr_socket_t * thissock , apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_socket_create`](../seq.lm2#L1857):**

```lm2
seq\apr_util\bucket_socket_create(input_thissock input_list)
```

**C implementation:** [apr_buckets_socket.c:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-96)

Source: [apr_buckets.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1502) · [LMX adapter: seq.lm2:1848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1848) · [apr_buckets.h:1508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1508) · [LMX adapter: seq.lm2:1848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1848)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d462d986c1b01e75"></a>
## `apr_bucket_socket_make`

Make the bucket passed in a bucket refer to a socket

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a SOCKET bucket |
| `thissock` | `@apr_socket_t` | The socket to put in the bucket |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_socket_make ( apr_bucket * b , apr_socket_t * thissock )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_socket_make`](../seq.lm2#L1624):**

```lm2
seq\apr_util\bucket_socket_make(input_b input_thissock)
```

**C implementation:** [apr_buckets_socket.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-78)

Source: [apr_buckets.h:1510](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1510) · [LMX adapter: seq.lm2:1615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1615) · [apr_buckets.h:1516](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1516) · [LMX adapter: seq.lm2:1615](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1615)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_817c715a5d5d94b8"></a>
## `apr_bucket_split_notimpl`

A place holder function that signifies that the split function was not implemented for this bucket

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@apr_bucket` | The bucket to split |
| `point` | `apr_size_t` | The location to split the bucket |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE_NONSTD ( apr_status_t ) apr_bucket_split_notimpl ( apr_bucket * data , apr_size_t point )
```

**Result:** APR_ENOTIMPL

**Call shape [`apr_bucket_split_notimpl`](../seq.lm2#L1165):**

```lm2
seq\apr_util\bucket_split_notimpl(input_data input_point)
```

**C implementation:** [apr_buckets.c:31](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-31)

Source: [apr_buckets.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1142) · [LMX adapter: seq.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1156) · [apr_buckets.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1149) · [LMX adapter: seq.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_335ccf2dc8107726"></a>
## `apr_bucket_transient_create`

Create a bucket referring to data on the stack.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @char` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |
| `list` | `@apr_bucket_alloc_t` | The freelist from which this bucket should be allocated |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_create ( const char * buf , apr_size_t nbyte , apr_bucket_alloc_t * list )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_transient_create`](../seq.lm2#L1079):**

```lm2
seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
```

**C implementation:** [apr_buckets_simple.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-109)

Source: [apr_buckets.h:1394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1394) · [LMX adapter: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1059) · [apr_buckets.h:1401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1401) · [LMX adapter: seq.lm2:1059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1059)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_69ec586bff4816db"></a>
## `apr_bucket_transient_make`

Make the bucket passed in a bucket refer to stack data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `b` | `@apr_bucket` | The bucket to make into a TRANSIENT bucket |
| `buf` | `const: @char` | The data to insert into the bucket |
| `nbyte` | `apr_size_t` | The size of the data to insert. |

**LMX result type:** `@apr_bucket`.

```c
APU_DECLARE ( apr_bucket * ) apr_bucket_transient_make ( apr_bucket * b , const char * buf , apr_size_t nbyte )
```

**Result:** The new bucket, or NULL if allocation failed

**Call shape [`apr_bucket_transient_make`](../seq.lm2#L1462):**

```lm2
seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
```

**C implementation:** [apr_buckets_simple.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-98)

Source: [apr_buckets.h:1405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1405) · [LMX adapter: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1442) · [apr_buckets.h:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1412) · [LMX adapter: seq.lm2:1442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc907dbef6cca061"></a>
## `apr_crypto_block_cleanup`

Clean encryption / decryption context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_cleanup ( apr_crypto_block_t * ctx )
```

**Result:** Returns APR_ENOTIMPL if not supported.

**Call shape [`apr_crypto_block_cleanup`](../crypto.lm2#L435):**

```lm2
crypto\apr_util\crypto_block_cleanup(input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

note: After cleanup, a context is free to be reused if necessary.

</details>

**C implementation:** [apr_crypto.c:635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-635)

Source: [apr_crypto.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-475) · [LMX adapter: crypto.lm2:428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-428) · [apr_crypto.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-481) · [LMX adapter: crypto.lm2:428](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-428)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_569a026a2aa8cecc"></a>
## `apr_crypto_block_decrypt`

Decrypt data provided by in, write it to out.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Address of a buffer to which data will be written, see note. |
| `outlen` | `@apr_size_t` | Length of the output will be written here. |
| `in` | `const: @uchar` | Address of the buffer to read. |
| `inlen` | `apr_size_t` | Length of the buffer to read. |
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

**Result:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
not implemented.

**Call shape [`apr_crypto_block_decrypt`](../crypto.lm2#L383):**

```lm2
crypto\apr_util\crypto_block_decrypt(input_out input_outlen input_in input_inlen input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

note: The number of bytes written will be written to outlen. If
out is NULL, outlen will contain the maximum size of the
buffer needed to hold the data, including any data
generated by apr_crypto_block_decrypt_finish below. If *out points
to NULL, a buffer sufficiently large will be created from
the pool provided. If *out points to a not-NULL value, this
value will be used as a buffer instead.

</details>

**C implementation:** [apr_crypto.c:598](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-598)

Source: [apr_crypto.h:432](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-432) · [LMX adapter: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-368) · [apr_crypto.h:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-450) · [LMX adapter: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_468ea2c610d6aff7"></a>
## `apr_crypto_block_decrypt_finish`

Decrypt final data block, write it to out.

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

**Result:** APR_ECRYPT if an error occurred.
APR_EPADDING if padding was enabled and the block was incorrectly
formatted.
APR_ENOTIMPL if not implemented.

**Call shape [`apr_crypto_block_decrypt_finish`](../crypto.lm2#L412):**

```lm2
crypto\apr_util\crypto_block_decrypt_finish(input_out input_outlen input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

note: If necessary the final block will be written out after being
padded. Typically the final block will be written to the
same buffer used by apr_crypto_block_decrypt, offset by the
number of bytes returned as actually written by the
apr_crypto_block_decrypt() call. After this call, the context
is cleaned and can be reused by apr_crypto_block_decrypt_init().

</details>

**C implementation:** [apr_crypto.c:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-623)

Source: [apr_crypto.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-454) · [LMX adapter: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-399) · [apr_crypto.h:472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-472) · [LMX adapter: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35829cc15b231c92"></a>
## `apr_crypto_block_decrypt_init`

Initialise a context for decrypting arbitrary data using the given key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | The block context returned, see note. |
| `blockSize` | `@apr_size_t` | The block size of the cipher. |
| `iv` | `const: @uchar` | Optional initialisation vector. |
| `key` | `const: @apr_crypto_key_t` | The key structure to use. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_decrypt_init ( apr_crypto_block_t * * ctx , apr_size_t * blockSize , const unsigned char * iv , const apr_crypto_key_t * key , apr_pool_t * p )
```

**Result:** Returns APR_ENOIV if an initialisation vector is required but not specified.
Returns APR_EINIT if the backend failed to initialise the context. Returns
APR_ENOTIMPL if not implemented.

**Call shape [`apr_crypto_block_decrypt_init`](../crypto.lm2#L214):**

```lm2
crypto\apr_util\crypto_block_decrypt_init(input_ctx input_blockSize input_iv input_key input_p)
```

<details>
<summary>Details from the library documentation</summary>

note: If *ctx is NULL, a apr_crypto_block_t will be created from a pool. If
*ctx is not NULL, *ctx must point at a previously created structure.

</details>

**C implementation:** [apr_crypto.c:573](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-573)

Source: [apr_crypto.h:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-415) · [LMX adapter: crypto.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-198) · [apr_crypto.h:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-428) · [LMX adapter: crypto.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-198)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_241950f06d7beae7"></a>
## `apr_crypto_block_encrypt`

Encrypt data provided by in, write it to out.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@@uchar` | Address of a buffer to which data will be written, see note. |
| `outlen` | `@apr_size_t` | Length of the output will be written here. |
| `in` | `const: @uchar` | Address of the buffer to read. |
| `inlen` | `apr_size_t` | Length of the buffer to read. |
| `ctx` | `@apr_crypto_block_t` | The block context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt ( unsigned char * * out , apr_size_t * outlen , const unsigned char * in , apr_size_t inlen , apr_crypto_block_t * ctx )
```

**Result:** APR_ECRYPT if an error occurred. Returns APR_ENOTIMPL if
not implemented.

**Call shape [`apr_crypto_block_encrypt`](../crypto.lm2#L394):**

```lm2
crypto\apr_util\crypto_block_encrypt(input_out input_outlen input_in input_inlen input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

note: The number of bytes written will be written to outlen. If
out is NULL, outlen will contain the maximum size of the
buffer needed to hold the data, including any data
generated by apr_crypto_block_encrypt_finish below. If *out points
to NULL, a buffer sufficiently large will be created from
the pool provided. If *out points to a not-NULL value, this
value will be used as a buffer instead.

</details>

**C implementation:** [apr_crypto.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-529)

Source: [apr_crypto.h:372](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-372) · [LMX adapter: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-368) · [apr_crypto.h:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-390) · [LMX adapter: crypto.lm2:368](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-368)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_57b358449166ca40"></a>
## `apr_crypto_block_encrypt_finish`

Encrypt final data block, write it to out.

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

**Result:** APR_ECRYPT if an error occurred.
APR_EPADDING if padding was enabled and the block was incorrectly
formatted.
APR_ENOTIMPL if not implemented.

**Call shape [`apr_crypto_block_encrypt_finish`](../crypto.lm2#L423):**

```lm2
crypto\apr_util\crypto_block_encrypt_finish(input_out input_outlen input_ctx)
```

<details>
<summary>Details from the library documentation</summary>

note: If necessary the final block will be written out after being
padded. Typically the final block will be written to the
same buffer used by apr_crypto_block_encrypt, offset by the
number of bytes returned as actually written by the
apr_crypto_block_encrypt() call. After this call, the context
is cleaned and can be reused by apr_crypto_block_encrypt_init().

</details>

**C implementation:** [apr_crypto.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-554)

Source: [apr_crypto.h:394](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-394) · [LMX adapter: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-399) · [apr_crypto.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-412) · [LMX adapter: crypto.lm2:399](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-399)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3786d98a675ecaa6"></a>
## `apr_crypto_block_encrypt_init`

Initialise a context for encrypting arbitrary data using the given key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ctx` | `@@apr_crypto_block_t` | The block context returned, see note. |
| `iv` | `const: @@uchar` | Optional initialisation vector. If the buffer pointed to is NULL, an IV will be created at random, in space allocated from the pool. If the buffer pointed to is not NULL, the IV in the buffer will be used. |
| `key` | `const: @apr_crypto_key_t` | The key structure to use. |
| `blockSize` | `@apr_size_t` | The block size of the cipher. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_block_encrypt_init ( apr_crypto_block_t * * ctx , const unsigned char * * iv , const apr_crypto_key_t * key , apr_size_t * blockSize , apr_pool_t * p )
```

**Result:** Returns APR_ENOIV if an initialisation vector is required but not specified.
Returns APR_EINIT if the backend failed to initialise the context. Returns
APR_ENOTIMPL if not implemented.

**Call shape [`apr_crypto_block_encrypt_init`](../crypto.lm2#L193):**

```lm2
crypto\apr_util\crypto_block_encrypt_init(input_ctx input_iv input_key input_blockSize input_p)
```

<details>
<summary>Details from the library documentation</summary>

note: If *ctx is NULL, a apr_crypto_block_t will be created from a pool. If
*ctx is not NULL, *ctx must point at a previously created structure.

</details>

**C implementation:** [apr_crypto.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-504)

Source: [apr_crypto.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-352) · [LMX adapter: crypto.lm2:175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-175) · [apr_crypto.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-368) · [LMX adapter: crypto.lm2:175](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-175)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d6bb21ee3e862880"></a>
## `apr_crypto_cleanup`

Clean encryption / decryption context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@apr_crypto_t` | The context to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_cleanup ( apr_crypto_t * f )
```

**Result:** Returns APR_ENOTIMPL if not supported.

**Call shape [`apr_crypto_cleanup`](../crypto.lm2#L447):**

```lm2
crypto\apr_util\crypto_cleanup(input_f)
```

<a id="worked-capi_d6bb21ee3e862880"></a>
**LMX example · `apr_crypto_cleanup`**

Call `crypto_cleanup` once and compare the status with the one expected for this case.

```lm2
crypto\apr_util\apr_status_t: observed := crypto\apr_util\crypto_cleanup(f)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

<details>
<summary>Details from the library documentation</summary>

note: After cleanup, a context is free to be reused if necessary.

</details>

**C implementation:** [apr_crypto.c:646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-646)

Source: [apr_crypto.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-483) · [LMX adapter: crypto.lm2:440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-440) · [apr_crypto.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-489) · [LMX adapter: crypto.lm2:440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-440)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_db9a131f5676ec67"></a>
## `apr_crypto_clear`

Zero out the buffer provided when the pool is cleaned up.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_crypto_clear`](../crypto.lm2#L170):**

```lm2
crypto\apr_util\crypto_clear(input_pool input_buffer input_size)
```

**C implementation:** [apr_crypto.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-131)

Source: [apr_crypto.h:180](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-180) · [LMX adapter: crypto.lm2:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-160) · [apr_crypto.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-187) · [LMX adapter: crypto.lm2:160](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-160)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a58740df68124be2"></a>
## `apr_crypto_driver_name`

Return the name of the driver.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_crypto_driver_t` | - The driver in use. |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_crypto_driver_name ( const apr_crypto_driver_t * driver )
```

**Result:** The name of the driver.

**Call shape [`apr_crypto_driver_name`](../crypto.lm2#L482):**

```lm2
crypto\apr_util\crypto_driver_name(input_driver)
```

**C implementation:** [apr_crypto.c:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-353)

Source: [apr_crypto.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-234) · [LMX adapter: crypto.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-475) · [apr_crypto.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-240) · [LMX adapter: crypto.lm2:475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-475)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d550a1a2d4518eb2"></a>
## `apr_crypto_equals`

Timing attacks safe buffers comparison, where the executing time does not depend on the bytes compared but solely on the number of bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf1` | `const: @` | - first buffer to compare |
| `buf2` | `const: @` | - second buffer to compare |
| `size` | `apr_size_t` | - size of the buffers to compare |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_crypto_equals ( const void * buf1 , const void * buf2 , apr_size_t size )
```

**Result:** 1 if the buffers are equals, 0 otherwise.

**Call shape [`apr_crypto_equals`](../crypto.lm2#L142):**

```lm2
crypto\apr_util\crypto_equals(input_buf1 input_buf2 input_size)
```

**C implementation:** [apr_crypto.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-219)

Source: [apr_crypto.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-199) · [LMX adapter: crypto.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-130) · [apr_crypto.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-208) · [LMX adapter: crypto.lm2:130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-130)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bc1bd54834744ca8"></a>
## `apr_crypto_error`

Get the result of the last operation on a context. If the result is NULL, the operation was successful.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `const: @@apu_err_t` | - the result structure |
| `f` | `const: @apr_crypto_t` | - context pointer |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_error ( const apu_err_t * * result , const apr_crypto_t * f )
```

**Result:** APR_SUCCESS for success

**Call shape [`apr_crypto_error`](../crypto.lm2#L363):**

```lm2
crypto\apr_util\crypto_error(input_result input_f)
```

**C implementation:** [apr_crypto.c:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-366)

Source: [apr_crypto.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-243) · [LMX adapter: crypto.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-354) · [apr_crypto.h:250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-250) · [LMX adapter: crypto.lm2:354](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-354)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1287284031c59b07"></a>
## `apr_crypto_get_block_key_modes`

Get a hash table of key modes, keyed by the name of the mode against a pointer to apr_crypto_block_key_mode_t, which in turn begins with an integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `modes` | `@@apr_hash_t` | - hashtable of key modes keyed to constants. |
| `f` | `const: @apr_crypto_t` | - encryption context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_modes ( apr_hash_t * * modes , const apr_crypto_t * f )
```

**Result:** APR_SUCCESS for success

**Call shape [`apr_crypto_get_block_key_modes`](../crypto.lm2#L314):**

```lm2
crypto\apr_util\crypto_get_block_key_modes(input_modes input_f)
```

**C implementation:** [apr_crypto.c:421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-421)

Source: [apr_crypto.h:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-285) · [LMX adapter: crypto.lm2:304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-304) · [apr_crypto.h:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-294) · [LMX adapter: crypto.lm2:304](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-304)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34fe1c2bd4bccf18"></a>
## `apr_crypto_get_block_key_types`

Get a hash table of key types, keyed by the name of the type against a pointer to apr_crypto_block_key_type_t, which in turn begins with an integer.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `types` | `@@apr_hash_t` | - hashtable of key types keyed to constants. |
| `f` | `const: @apr_crypto_t` | - encryption context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_block_key_types ( apr_hash_t * * types , const apr_crypto_t * f )
```

**Result:** APR_SUCCESS for success

**Call shape [`apr_crypto_get_block_key_types`](../crypto.lm2#L328):**

```lm2
crypto\apr_util\crypto_get_block_key_types(input_types input_f)
```

**C implementation:** [apr_crypto.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-406)

Source: [apr_crypto.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-273) · [LMX adapter: crypto.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-318) · [apr_crypto.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-282) · [LMX adapter: crypto.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-318)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f6df5af38a9d3e8"></a>
## `apr_crypto_get_driver`

Get the driver struct for a name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @@apr_crypto_driver_t` | - pointer to driver struct. |
| `name` | `const: @char` | - driver name |
| `params` | `const: @char` | - array of initialisation parameters |
| `result` | `const: @@apu_err_t` | - result and error message on failure |
| `pool` | `@apr_pool_t` | - (process) pool to register cleanup |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_get_driver ( const apr_crypto_driver_t * * driver , const char * name , const char * params , const apu_err_t * * result , apr_pool_t * pool )
```

**Result:** APR_SUCCESS for success
APR_ENOTIMPL for no driver (when DSO not enabled)
APR_EDSOOPEN if DSO driver file can't be opened
APR_ESYMNOTFOUND if the driver file doesn't contain a driver

**Call shape [`apr_crypto_get_driver`](../crypto.lm2#L349):**

```lm2
crypto\apr_util\crypto_get_driver(input_driver input_name input_params input_result input_pool)
```

<details>
<summary>Details from the library documentation</summary>

NSS: the params can have "dir", "key3", "cert7" and "secmod"
keys, each followed by an equal sign and a value. Such key/value pairs can
be delimited by space or tab. If the value contains a space, surround the
whole key value pair in quotes: "dir=My Directory".
OpenSSL: currently no params are supported.

</details>

**C implementation:** [apr_crypto.c:241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-241)

Source: [apr_crypto.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-211) · [LMX adapter: crypto.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-333) · [apr_crypto.h:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-229) · [LMX adapter: crypto.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9fc638f157ca79a3"></a>
## `apr_crypto_init`

Perform once-only initialisation. Call once only.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - pool to register any shutdown cleanups, etc |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_init ( apr_pool_t * pool )
```

**Result:** APR_NOTIMPL in case of no crypto support.

**Call shape [`apr_crypto_init`](../crypto.lm2#L459):**

```lm2
crypto\apr_util\crypto_init(input_pool)
```

<a id="worked-capi_9fc638f157ca79a3"></a>
**LMX example · `apr_crypto_init`**

Call `crypto_init` once and compare the status with the one expected for this case.

```lm2
crypto\apr_util\apr_status_t: observed := crypto\apr_util\crypto_init(pool)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [apr_crypto.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-94)

Source: [apr_crypto.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-172) · [LMX adapter: crypto.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-452) · [apr_crypto.h:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-178) · [LMX adapter: crypto.lm2:452](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-452)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e6b57c375184449b"></a>
## `apr_crypto_key`

Create a key from the provided secret or passphrase. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | The key returned, see note. |
| `rec` | `const: @apr_crypto_key_rec_t` | The key record, from which the key will be derived. |
| `f` | `const: @apr_crypto_t` | The context to use. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_key ( apr_crypto_key_t * * key , const apr_crypto_key_rec_t * rec , const apr_crypto_t * f , apr_pool_t * p )
```

**Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
error occurred while generating the key. APR_ENOCIPHER if the type or mode
is not supported by the particular backend. APR_EKEYTYPE if the key type is
not known. APR_EPADDING if padding was requested but is not supported.
APR_ENOTIMPL if not implemented.

**Call shape [`apr_crypto_key`](../crypto.lm2#L277):**

```lm2
crypto\apr_util\crypto_key(input_key input_rec input_f input_p)
```

<details>
<summary>Details from the library documentation</summary>

note: If *key is NULL, a apr_crypto_key_t will be created from a pool. If
*key is not NULL, *key must point at a previously created structure.

</details>

**C implementation:** [apr_crypto.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-443)

Source: [apr_crypto.h:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-297) · [LMX adapter: crypto.lm2:260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-260) · [apr_crypto.h:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-313) · [LMX adapter: crypto.lm2:260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-260)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b7d698f2f353e928"></a>
## `apr_crypto_make`

Create a context for supporting encryption. Keys, certificates, algorithms and other parameters will be set per context. More than one context can be created at one time. A cleanup will be automatically registered with the given pool to guarantee a graceful shutdown. NSS: currently no params are supported. OpenSSL: the params can have "engine" as a key, followed by an equal sign and a value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `f` | `@@apr_crypto_t` | - context pointer will be written here |
| `driver` | `const: @apr_crypto_driver_t` | - driver to use |
| `params` | `const: @char` | - array of key parameters |
| `pool` | `@apr_pool_t` | - process pool |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_make ( apr_crypto_t * * f , const apr_crypto_driver_t * driver , const char * params , apr_pool_t * pool )
```

**Result:** APR_EINVAL if f, driver or pool is NULL. APR_ENOENGINE when the
engine specified does not exist. APR_EINITENGINE if the engine cannot be
initialised.

**Call shape [`apr_crypto_make`](../crypto.lm2#L299):**

```lm2
crypto\apr_util\crypto_make(input_f input_driver input_params input_pool)
```

**C implementation:** [apr_crypto.c:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-387)

Source: [apr_crypto.h:253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-253) · [LMX adapter: crypto.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-282) · [apr_crypto.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-269) · [LMX adapter: crypto.lm2:282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-282)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_23fe10a3d3c364cd"></a>
## `apr_crypto_memzero`

Always zero out the buffer provided, without being optimized out by the compiler.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | - buffer to zero out |
| `size` | `apr_size_t` | - size of the buffer to zero out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_memzero ( void * buffer , apr_size_t size )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_crypto_memzero`](../crypto.lm2#L155):**

```lm2
crypto\apr_util\crypto_memzero(input_buffer input_size)
```

**C implementation:** [apr_crypto.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-155)

Source: [apr_crypto.h:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-190) · [LMX adapter: crypto.lm2:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-147) · [apr_crypto.h:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-197) · [LMX adapter: crypto.lm2:147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_67da53c606587b9c"></a>
## `apr_crypto_passphrase`

Create a key from the given passphrase. By default, the PBKDF2 algorithm is used to generate the key from the passphrase. It is expected that the same pass phrase will generate the same key, regardless of the backend crypto platform used. The key is cleaned up when the context is cleaned, and may be reused with multiple encryption or decryption operations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `@@apr_crypto_key_t` | The key returned, see note. |
| `ivSize` | `@apr_size_t` | The size of the initialisation vector will be returned, based on whether an IV is relevant for this type of crypto. |
| `pass` | `const: @char` | The passphrase to use. |
| `passLen` | `apr_size_t` | The passphrase length in bytes |
| `salt` | `const: @uchar` | The salt to use. |
| `saltLen` | `apr_size_t` | The salt length in bytes |
| `type` | `const: apr_crypto_block_key_type_e` | 3DES_192, AES_128, AES_192, AES_256. |
| `mode` | `const: apr_crypto_block_key_mode_e` | Electronic Code Book / Cipher Block Chaining. |
| `doPad` | `const: int` | Pad if necessary. |
| `iterations` | `const: int` | Number of iterations to use in algorithm |
| `f` | `const: @apr_crypto_t` | The context to use. |
| `p` | `@apr_pool_t` | The pool to use. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_passphrase ( apr_crypto_key_t * * key , apr_size_t * ivSize , const char * pass , apr_size_t passLen , const unsigned char * salt , apr_size_t saltLen , const apr_crypto_block_key_type_e type , const apr_crypto_block_key_mode_e mode , const int doPad , const int iterations , const apr_crypto_t * f , apr_pool_t * p )
```

**Result:** Returns APR_ENOKEY if the pass phrase is missing or empty, or if a backend
error occurred while generating the key. APR_ENOCIPHER if the type or mode
is not supported by the particular backend. APR_EKEYTYPE if the key type is
not known. APR_EPADDING if padding was requested but is not supported.
APR_ENOTIMPL if not implemented.

**Call shape [`apr_crypto_passphrase`](../crypto.lm2#L255):**

```lm2
crypto\apr_util\crypto_passphrase(input_key input_ivSize input_pass input_passLen input_salt input_saltLen input_type input_mode input_doPad input_iterations input_f input_p)
```

<details>
<summary>Details from the library documentation</summary>

note: If *key is NULL, a apr_crypto_key_t will be created from a pool. If
*key is not NULL, *key must point at a previously created structure.
deprecated: Replaced by apr_crypto_key().

</details>

**C implementation:** [apr_crypto.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-477)

Source: [apr_crypto.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-316) · [LMX adapter: crypto.lm2:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-219) · [apr_crypto.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-345) · [LMX adapter: crypto.lm2:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-219)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c43a0e80529fa71f"></a>
## `apr_crypto_shutdown`

Shutdown the crypto library.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_crypto_driver_t` | - driver to use |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_crypto_shutdown ( const apr_crypto_driver_t * driver )
```

**Result:** Returns APR_ENOTIMPL if not supported.

**Call shape [`apr_crypto_shutdown`](../crypto.lm2#L471):**

```lm2
crypto\apr_util\crypto_shutdown(input_driver)
```

<details>
<summary>Details from the library documentation</summary>

note: After shutdown, it is expected that the init function can be called again.

</details>

**C implementation:** [apr_crypto.c:657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_crypto.c&lang=en#line-657)

Source: [apr_crypto.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-491) · [LMX adapter: crypto.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-464) · [apr_crypto.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_crypto.h&lang=en#line-497) · [LMX adapter: crypto.lm2:464](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fcrypto.lm2&lang=en#line-464)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c811f3898dfb9c57"></a>
## `apr_date_checkmask`

Compare a string to a mask The mask tests for an exact match for any other character

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @char` | The string to compare |
| `mask` | `const: @char` | Mask characters (arbitrary maximum is 256 characters):  '\@' - uppercase letter '\$' - lowercase letter '\&' - hex digit '#' - digit '~' - digit or space '*' - swallow remaining characters |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_date_checkmask ( const char * data , const char * mask )
```

**Result:** 1 if the string matches, 0 otherwise

**Call shape [`apr_date_checkmask`](../os.lm2#L13935):**

```lm2
os\time\apr_util\date_checkmask(input_data input_mask)
```

**C implementation:** [apr_date.c:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-55)

Source: [apr_date.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-45) · [LMX adapter: os.lm2:13925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13925) · [apr_date.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-60) · [LMX adapter: os.lm2:13925](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13925)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b368021b454eb48"></a>
## `apr_date_parse_http`

Parses an HTTP date in one of three standard forms:

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date` | `const: @char` | The date in one of the three formats above |

**LMX result type:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_http ( const char * date )
```

**Result:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
0 if this would be out of range or if the date is invalid.

**Call shape [`apr_date_parse_http`](../os.lm2#L13947):**

```lm2
os\time\apr_util\date_parse_http(input_date)
```

<details>
<summary>Details from the library documentation</summary>

Sun, 06 Nov 1994 08:49:37 GMT  ; RFC 822, updated by RFC 1123
Sunday, 06-Nov-94 08:49:37 GMT ; RFC 850, obsoleted by RFC 1036
Sun Nov  6 08:49:37 1994       ; ANSI C's asctime() format

</details>

**C implementation:** [apr_date.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-145)

Source: [apr_date.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-62) · [LMX adapter: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939) · [apr_date.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-73) · [LMX adapter: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bc8f1e28e0ba5d1"></a>
## `apr_date_parse_rfc`

Parses a string resembling an RFC 822 date. This is meant to be leinent in its parsing of dates. Hence, this will parse a wider range of dates than apr_date_parse_http.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `date` | `const: @char` | The date in one of the formats above |

**LMX result type:** `apr_time_t`.

```c
APU_DECLARE ( apr_time_t ) apr_date_parse_rfc ( const char * date )
```

**Result:** the apr_time_t number of microseconds since 1 Jan 1970 GMT, or
0 if this would be out of range or if the date is invalid.

**Call shape [`apr_date_parse_rfc`](../os.lm2#L13956):**

```lm2
os\time\apr_util\date_parse_rfc(input_date)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [apr_date.c:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_date.c&lang=en#line-319)

Source: [apr_date.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-75) · [LMX adapter: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939) · [apr_date.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_date.h&lang=en#line-99) · [LMX adapter: os.lm2:13939](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-13939)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ec09b7891bd18b77"></a>
## `apr_dbd_check_conn`

check_conn: check status of a database connection

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection to check |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_check_conn ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle )
```

**Result:** APR_SUCCESS or error

**Call shape [`apr_dbd_check_conn`](../db.lm2#L21348):**

```lm2
db\sql\apr_util\dbd_check_conn(input_driver input_pool input_handle)
```

**C implementation:** [apr_dbd.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-293)

Source: [apr_dbd.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-186) · [LMX adapter: db.lm2:21337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21337) · [apr_dbd.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-193) · [LMX adapter: db.lm2:21337](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21337)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a0419a6ef21d4ade"></a>
## `apr_dbd_close`

apr_dbd_close: close a connection to a backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - driver struct. |
| `handle` | `@apr_dbd_t` | - handle to close |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_close ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

**Result:** APR_SUCCESS for success or error status

**Call shape [`apr_dbd_close`](../db.lm2#L21178):**

```lm2
db\sql\apr_util\dbd_close(input_driver input_handle)
```

**C implementation:** [apr_dbd.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-276)

Source: [apr_dbd.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-159) · [LMX adapter: db.lm2:21169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21169) · [apr_dbd.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-165) · [LMX adapter: db.lm2:21169](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21169)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cd8bef857be86de5"></a>
## `apr_dbd_datum_get`

apr_dbd_datum_get: get a binary entry from a row

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `row` | `@apr_dbd_row_t` | - row pointer |
| `col` | `int` | - entry number |
| `type` | `apr_dbd_type_e` | - type of data to get |
| `data` | `@` | - pointer to data, allocated by the caller |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_datum_get ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col , apr_dbd_type_e type , void * data )
```

**Result:** APR_SUCCESS on success, APR_ENOENT if data is NULL or APR_EGENERAL

**Call shape [`apr_dbd_datum_get`](../db.lm2#L21164):**

```lm2
db\sql\apr_util\dbd_datum_get(input_driver input_row input_col input_type input_data)
```

**C implementation:** [apr_dbd.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-568)

Source: [apr_dbd.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-530) · [LMX adapter: db.lm2:21149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21149) · [apr_dbd.h:539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-539) · [LMX adapter: db.lm2:21149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3deef951a4aaabff"></a>
## `apr_dbd_error`

apr_dbd_error: get current error message (if any)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `handle` | `@apr_dbd_t` | - the connection |
| `errnum` | `int` | - error code from operation that returned an error |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_error ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int errnum )
```

**Result:** the database current error message, or message for errnum
(implementation-dependent whether errnum is ignored)

**Call shape [`apr_dbd_error`](../db.lm2#L21208):**

```lm2
db\sql\apr_util\dbd_error(input_driver input_handle input_errnum)
```

**C implementation:** [apr_dbd.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-354)

Source: [apr_dbd.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-344) · [LMX adapter: db.lm2:21196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21196) · [apr_dbd.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-352) · [LMX adapter: db.lm2:21196](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21196)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_accc3489094b6d87"></a>
## `apr_dbd_escape`

apr_dbd_escape: escape a string so it is safe for use in query/select

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to alloc the result from |
| `string` | `const: @char` | - the string to escape |
| `handle` | `@apr_dbd_t` | - the connection |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_escape ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * string , apr_dbd_t * handle )
```

**Result:** the escaped, safe string

**Call shape [`apr_dbd_escape`](../db.lm2#L21274):**

```lm2
db\sql\apr_util\dbd_escape(input_driver input_pool input_string input_handle)
```

**C implementation:** [apr_dbd.c:360](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-360)

Source: [apr_dbd.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-355) · [LMX adapter: db.lm2:21261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21261) · [apr_dbd.h:363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-363) · [LMX adapter: db.lm2:21261](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21261)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7b3340a9777762f7"></a>
## `apr_dbd_get_driver`

apr_dbd_get_driver: get the driver struct for a name

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - (process) pool to register cleanup |
| `name` | `const: @char` | - driver name |
| `driver` | `const: @@apr_dbd_driver_t` | - pointer to driver struct. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_get_driver ( apr_pool_t * pool , const char * name , const apr_dbd_driver_t * * driver )
```

**Result:** APR_SUCCESS for success
APR_ENOTIMPL for no driver (when DSO not enabled)
APR_EDSOOPEN if DSO driver file can't be opened
APR_ESYMNOTFOUND if the driver file doesn't contain a driver

**Call shape [`apr_dbd_get_driver`](../db.lm2#L21090):**

```lm2
db\sql\apr_util\dbd_get_driver(input_pool input_name input_driver)
```

**C implementation:** [apr_dbd.c:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-155)

Source: [apr_dbd.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-95) · [LMX adapter: db.lm2:21078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21078) · [apr_dbd.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-105) · [LMX adapter: db.lm2:21078](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21078)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a02ce0175e4c020"></a>
## `apr_dbd_get_entry`

apr_dbd_get_entry: get an entry from a row

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `row` | `@apr_dbd_row_t` | - row pointer |
| `col` | `int` | - entry number |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_entry ( const apr_dbd_driver_t * driver , apr_dbd_row_t * row , int col )
```

**Result:** value from the row, or NULL if col is out of bounds.

**Call shape [`apr_dbd_get_entry`](../db.lm2#L21144):**

```lm2
db\sql\apr_util\dbd_get_entry(input_driver input_row input_col)
```

**C implementation:** [apr_dbd.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-342)

Source: [apr_dbd.h:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-323) · [LMX adapter: db.lm2:21133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21133) · [apr_dbd.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-330) · [LMX adapter: db.lm2:21133](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21133)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_68a6a19f0d5a349b"></a>
## `apr_dbd_get_name`

apr_dbd_get_name: get an entry name from a result set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `res` | `@apr_dbd_results_t` | - result set pointer |
| `col` | `int` | - entry number |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_get_name ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res , int col )
```

**Result:** name of the entry, or NULL if col is out of bounds.

**Call shape [`apr_dbd_get_name`](../db.lm2#L21128):**

```lm2
db\sql\apr_util\dbd_get_name(input_driver input_res input_col)
```

**C implementation:** [apr_dbd.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-348)

Source: [apr_dbd.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-333) · [LMX adapter: db.lm2:21117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21117) · [apr_dbd.h:340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-340) · [LMX adapter: db.lm2:21117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4f118a40cefee3cf"></a>
## `apr_dbd_get_row`

apr_dbd_get_row: get a row from a result set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to allocate the row |
| `res` | `@apr_dbd_results_t` | - result set pointer |
| `row` | `@@apr_dbd_row_t` | - pointer to row pointer.  May point to NULL on entry |
| `rownum` | `int` | - row number (counting from 1), or -1 for "next row". Ignored if random access is not supported. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_get_row ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_results_t * res , apr_dbd_row_t * * row , int rownum )
```

**Result:** 0 for success, -1 for rownum out of range or data finished

**Call shape [`apr_dbd_get_row`](../db.lm2#L21332):**

```lm2
db\sql\apr_util\dbd_get_row(input_driver input_pool input_res input_row input_rownum)
```

**C implementation:** [apr_dbd.c:334](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-334)

Source: [apr_dbd.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-309) · [LMX adapter: db.lm2:21317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21317) · [apr_dbd.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-319) · [LMX adapter: db.lm2:21317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21317)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b5a20d7783e3a70d"></a>
## `apr_dbd_init`

apr_dbd_init: perform once-only initialisation. Call once only.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | - pool to register any shutdown cleanups, etc |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_init ( apr_pool_t * pool )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_dbd_init`](../db.lm2#L21553):**

```lm2
db\sql\apr_util\dbd_init(input_pool)
```

**C implementation:** [apr_dbd.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-90)

Source: [apr_dbd.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-89) · [LMX adapter: db.lm2:21547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21547) · [apr_dbd.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-93) · [LMX adapter: db.lm2:21547](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21547)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ecdcc3ba5f672b2d"></a>
## `apr_dbd_name`

apr_dbd_name: get the name of the driver

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_dbd_name ( const apr_dbd_driver_t * driver )
```

**Result:** - name

**Call shape [`apr_dbd_name`](../db.lm2#L21565):**

```lm2
db\sql\apr_util\dbd_name(input_driver)
```

**C implementation:** [apr_dbd.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-282)

Source: [apr_dbd.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-170) · [LMX adapter: db.lm2:21558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21558) · [apr_dbd.h:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-175) · [LMX adapter: db.lm2:21558](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21558)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3913aa85c9090c39"></a>
## `apr_dbd_native_handle`

apr_dbd_native_handle: get native database handle of the underlying db

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `handle` | `@apr_dbd_t` | - apr_dbd handle |

**LMX result type:** `@`.

```c
APU_DECLARE ( void * ) apr_dbd_native_handle ( const apr_dbd_driver_t * driver , apr_dbd_t * handle )
```

**Result:** - native handle

**Call shape [`apr_dbd_native_handle`](../db.lm2#L21191):**

```lm2
db\sql\apr_util\dbd_native_handle(input_driver input_handle)
```

**C implementation:** [apr_dbd.c:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-287)

Source: [apr_dbd.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-177) · [LMX adapter: db.lm2:21182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21182) · [apr_dbd.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-183) · [LMX adapter: db.lm2:21182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_82aed1ebad0c77a3"></a>
## `apr_dbd_num_cols`

apr_dbd_num_cols: get the number of columns in a results set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `res` | `@apr_dbd_results_t` | - result set. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_cols ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

**Result:** number of columns

**Call shape [`apr_dbd_num_cols`](../db.lm2#L21104):**

```lm2
db\sql\apr_util\dbd_num_cols(input_driver input_res)
```

**C implementation:** [apr_dbd.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-322)

Source: [apr_dbd.h:290](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-290) · [LMX adapter: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21095) · [apr_dbd.h:296](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-296) · [LMX adapter: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21095)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d5a16780e10b13f9"></a>
## `apr_dbd_num_tuples`

apr_dbd_num_tuples: get the number of rows in a results set of a synchronous select

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `res` | `@apr_dbd_results_t` | - result set. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_num_tuples ( const apr_dbd_driver_t * driver , apr_dbd_results_t * res )
```

**Result:** number of rows, or -1 if the results are asynchronous

**Call shape [`apr_dbd_num_tuples`](../db.lm2#L21112):**

```lm2
db\sql\apr_util\dbd_num_tuples(input_driver input_res)
```

**C implementation:** [apr_dbd.c:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-328)

Source: [apr_dbd.h:299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-299) · [LMX adapter: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21095) · [apr_dbd.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-306) · [LMX adapter: db.lm2:21095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21095)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dc9920e6c348060"></a>
## `apr_dbd_open`

apr_dbd_open: open a connection to a backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - driver struct. |
| `pool` | `@apr_pool_t` | - working pool |
| `params` | `const: @char` | - arguments to driver (implementation-dependent) |
| `handle` | `@@apr_dbd_t` | - pointer to handle to return |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle )
```

**Result:** APR_SUCCESS for success
APR_EGENERAL if driver exists but connection failed

**Call shape [`apr_dbd_open`](../db.lm2#L21312):**

```lm2
db\sql\apr_util\dbd_open(input_driver input_pool input_params input_handle)
```

<details>
<summary>Details from the library documentation</summary>

see: apr_dbd_open_ex

</details>

**C implementation:** [apr_dbd.c:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-235)

Source: [apr_dbd.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-145) · [LMX adapter: db.lm2:21299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21299) · [apr_dbd.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-155) · [LMX adapter: db.lm2:21299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21299)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_75d9368837832de1"></a>
## `apr_dbd_open_ex`

apr_dbd_open_ex: open a connection to a backend

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - driver struct. |
| `pool` | `@apr_pool_t` | - working pool |
| `params` | `const: @char` | - arguments to driver (implementation-dependent) |
| `handle` | `@@apr_dbd_t` | - pointer to handle to return |
| `error` | `const: @@char` | - descriptive error. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbd_open_ex ( const apr_dbd_driver_t * driver , apr_pool_t * pool , const char * params , apr_dbd_t * * handle , const char * * error )
```

**Result:** APR_SUCCESS for success
APR_EGENERAL if driver exists but connection failed

**Call shape [`apr_dbd_open_ex`](../db.lm2#L21294):**

```lm2
db\sql\apr_util\dbd_open_ex(input_driver input_pool input_params input_handle input_error)
```

<details>
<summary>Details from the library documentation</summary>

PostgreSQL: the params is passed directly to the PQconnectdb()
function (check PostgreSQL documentation for more details on the syntax). SQLite2: the params is split on a colon, with the first part used
as the filename and second part converted to an integer and used as file
mode. SQLite3: the params is passed directly to the sqlite3_open()
function as a filename to be opened (check SQLite3 documentation for more
details).

Oracle: the params can have "user", "pass", "dbname" and "server"
keys, each followed by an equal sign and a value. Such key/value pairs can
be delimited by space, CR, LF, tab, semicolon, vertical bar or comma. MySQL: the params can have "host", "port", "user", "pass",
"dbname", "sock", "flags" "fldsz", "group" and "reconnect" keys, each
followed by an equal sign and a value.

Such key/value pairs can be
delimited by space, CR, LF, tab, semicolon, vertical bar or comma. For
now, "flags" can only recognise CLIENT_FOUND_ROWS (check MySQL manual for
details). The value associated with "fldsz" determines maximum amount of
memory (in bytes) for each of the fields in the result set of prepared
statements.

By default, this value is 1 MB. The value associated with
"group" determines which group from configuration file to use (see
MYSQL_READ_DEFAULT_GROUP option of mysql_options() in MySQL manual). Reconnect is set to 1 by default (i.e. true).

</details>

**C implementation:** [apr_dbd.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-213)

Source: [apr_dbd.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-108) · [LMX adapter: db.lm2:21279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21279) · [apr_dbd.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-140) · [LMX adapter: db.lm2:21279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21279)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4da9dde6840d4781"></a>
## `apr_dbd_pbquery`

apr_dbd_pbquery: query using a prepared statement + binary args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `args` | `const: @@` | - binary args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , const void * * args )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pbquery`](../db.lm2#L21435):**

```lm2
db\sql\apr_util\dbd_pbquery(input_driver input_pool input_handle input_nrows input_statement input_args)
```

**C implementation:** [apr_dbd.c:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-523)

Source: [apr_dbd.h:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-466) · [LMX adapter: db.lm2:21418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21418) · [apr_dbd.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-476) · [LMX adapter: db.lm2:21418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6758ed56751e4344"></a>
## `apr_dbd_pbselect`

apr_dbd_pbselect: select using a prepared statement + binary args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to query results.  May point to NULL on entry |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `random` | `int` | - Whether to support random-access to results |
| `args` | `const: @@` | - binary args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pbselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , const void * * args )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pbselect`](../db.lm2#L21477):**

```lm2
db\sql\apr_util\dbd_pbselect(input_driver input_pool input_handle input_res input_statement input_random input_args)
```

**C implementation:** [apr_dbd.c:532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-532)

Source: [apr_dbd.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-481) · [LMX adapter: db.lm2:21458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21458) · [apr_dbd.h:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-492) · [LMX adapter: db.lm2:21458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21458)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4306b2ba5257e0f7"></a>
## `apr_dbd_pquery`

apr_dbd_pquery: query using a prepared statement + args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `nargs` | `int` | - ignored (for backward compatibility only) |
| `args` | `const: @@char` | - args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pquery ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , int * nrows , apr_dbd_prepared_t * statement , int nargs , const char * * args )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pquery`](../db.lm2#L21413):**

```lm2
db\sql\apr_util\dbd_pquery(input_driver input_pool input_handle input_nrows input_statement input_nargs input_args)
```

**C implementation:** [apr_dbd.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-478)

Source: [apr_dbd.h:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-401) · [LMX adapter: db.lm2:21394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21394) · [apr_dbd.h:412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-412) · [LMX adapter: db.lm2:21394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21394)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ca87bd9112208903"></a>
## `apr_dbd_prepare`

apr_dbd_prepare: prepare a statement

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to alloc the result from |
| `handle` | `@apr_dbd_t` | - the connection |
| `query` | `const: @char` | - the SQL query |
| `label` | `const: @char` | - A label for the prepared statement. use NULL for temporary prepared statements (eg within a Request in httpd) |
| `statement` | `@@apr_dbd_prepared_t` | - statement to prepare.  May point to null on entry. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_prepare ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * query , const char * label , apr_dbd_prepared_t * * statement )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_prepare`](../db.lm2#L21389):**

```lm2
db\sql\apr_util\dbd_prepare(input_driver input_pool input_handle input_query input_label input_statement)
```

<details>
<summary>Details from the library documentation</summary>

To specify parameters of the prepared query, use \%s, \%d etc.
(see below for full list) in place of database specific parameter syntax
(e.g.  for PostgreSQL, this would be $1, $2, for SQLite3 this would be ?
etc.). For instance: "SELECT name FROM customers WHERE name=%s" would be
a query that this function understands.

Here is the full list of format specifiers that this function
understands and what they map to in SQL: \%hhd (TINY INT), \%hhu (UNSIGNED
TINY INT), \%hd (SHORT), \%hu (UNSIGNED SHORT), \%d (INT), \%u (UNSIGNED
INT), \%ld (LONG), \%lu (UNSIGNED LONG), \%lld (LONG LONG), \%llu
(UNSIGNED LONG LONG), \%f (FLOAT, REAL), \%lf (DOUBLE PRECISION), \%s
(VARCHAR), \%pDt (TEXT), \%pDi (TIME), \%pDd (DATE), \%pDa (DATETIME),
\%pDs (TIMESTAMP), \%pDz (TIMESTAMP WITH TIME ZONE), \%pDb (BLOB), \%pDc
(CLOB) and \%pDn (NULL).

Not all databases have support for all these
types, so the underlying driver will attempt the "best match" where
possible. A \% followed by any letter not in the above list will be
interpreted as VARCHAR (i.e. \%s).

</details>

**C implementation:** [apr_dbd.c:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-367)

Source: [apr_dbd.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-367) · [LMX adapter: db.lm2:21371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21371) · [apr_dbd.h:395](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-395) · [LMX adapter: db.lm2:21371](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21371)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_301b14438ea34b9d"></a>
## `apr_dbd_pselect`

apr_dbd_pselect: select using a prepared statement + args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to query results.  May point to NULL on entry |
| `statement` | `@apr_dbd_prepared_t` | - the prepared statement to execute |
| `random` | `int` | - Whether to support random-access to results |
| `nargs` | `int` | - ignored (for backward compatibility only) |
| `args` | `const: @@char` | - args to prepared statement |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_pselect ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , apr_dbd_prepared_t * statement , int random , int nargs , const char * * args )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_pselect`](../db.lm2#L21526):**

```lm2
db\sql\apr_util\dbd_pselect(input_driver input_pool input_handle input_res input_statement input_random input_nargs input_args)
```

**C implementation:** [apr_dbd.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-487)

Source: [apr_dbd.h:417](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-417) · [LMX adapter: db.lm2:21505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21505) · [apr_dbd.h:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-429) · [LMX adapter: db.lm2:21505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21505)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6de3d6ed4849493a"></a>
## `apr_dbd_pvbquery`

apr_dbd_pvbquery: query using a prepared statement + binary args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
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

**Result:** 0 for success or error code

**Call form `apr_dbd_pvbquery`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

... - varargs list of binary args

</details>

**C implementation:** [apr_dbd.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-541)

Source: [apr_dbd.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-498) · [LMX description: platform_extra_apr_util.lmx:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-263) · [apr_dbd.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-508) · [LMX description: platform_extra_apr_util.lmx:263](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-263)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c66a9a5a109a231a"></a>
## `apr_dbd_pvbselect`

apr_dbd_pvbselect: select using a prepared statement + binary args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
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

**Result:** 0 for success or error code

**Call form `apr_dbd_pvbselect`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

... - varargs list of binary args

</details>

**C implementation:** [apr_dbd.c:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-554)

Source: [apr_dbd.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-513) · [LMX description: platform_extra_apr_util.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-264) · [apr_dbd.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-524) · [LMX description: platform_extra_apr_util.lmx:264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6be10522cff7f7dd"></a>
## `apr_dbd_pvquery`

apr_dbd_pvquery: query using a prepared statement + args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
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

**Result:** 0 for success or error code

**Call form `apr_dbd_pvquery`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

... - varargs list

</details>

**C implementation:** [apr_dbd.c:496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-496)

Source: [apr_dbd.h:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-434) · [LMX description: platform_extra_apr_util.lmx:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-265) · [apr_dbd.h:444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-444) · [LMX description: platform_extra_apr_util.lmx:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-265)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dad671ab628af7bd"></a>
## `apr_dbd_pvselect`

apr_dbd_pvselect: select using a prepared statement + args

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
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

**Result:** 0 for success or error code

**Call form `apr_dbd_pvselect`:** variadic arguments require a finite typed specialization

<details>
<summary>Details from the library documentation</summary>

... - varargs list

</details>

**C implementation:** [apr_dbd.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-509)

Source: [apr_dbd.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-449) · [LMX description: platform_extra_apr_util.lmx:266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-266) · [apr_dbd.h:460](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-460) · [LMX description: platform_extra_apr_util.lmx:266](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-266)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2dfcaea9b96b059f"></a>
## `apr_dbd_query`

apr_dbd_query: execute an SQL query that doesn't return a result set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `handle` | `@apr_dbd_t` | - the connection |
| `nrows` | `@int` | - number of rows affected. |
| `statement` | `const: @char` | - the SQL statement to execute |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_query ( const apr_dbd_driver_t * driver , apr_dbd_t * handle , int * nrows , const char * statement )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_query`](../db.lm2#L21226):**

```lm2
db\sql\apr_util\dbd_query(input_driver input_handle input_nrows input_statement)
```

**C implementation:** [apr_dbd.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-307)

Source: [apr_dbd.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-263) · [LMX adapter: db.lm2:21213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21213) · [apr_dbd.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-271) · [LMX adapter: db.lm2:21213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21213)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_62a68b8865d915f3"></a>
## `apr_dbd_select`

apr_dbd_select: execute an SQL query that returns a result set

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - pool to allocate the result set |
| `handle` | `@apr_dbd_t` | - the connection |
| `res` | `@@apr_dbd_results_t` | - pointer to result set pointer.  May point to NULL on entry |
| `statement` | `const: @char` | - the SQL statement to execute |
| `random` | `int` | - 1 to support random access to results (seek any row); 0 to support only looping through results in order (async access - faster) |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_select ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_results_t * * res , const char * statement , int random )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_select`](../db.lm2#L21500):**

```lm2
db\sql\apr_util\dbd_select(input_driver input_pool input_handle input_res input_statement input_random)
```

**C implementation:** [apr_dbd.c:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-314)

Source: [apr_dbd.h:274](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-274) · [LMX adapter: db.lm2:21482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21482) · [apr_dbd.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-286) · [LMX adapter: db.lm2:21482](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21482)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_614a4ae39d730047"></a>
## `apr_dbd_set_dbname`

apr_dbd_set_dbname: select database name. May be a no-op if not supported.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - working pool |
| `handle` | `@apr_dbd_t` | - the connection |
| `name` | `const: @char` | - the database to select |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_set_dbname ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , const char * name )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_set_dbname`](../db.lm2#L21366):**

```lm2
db\sql\apr_util\dbd_set_dbname(input_driver input_pool input_handle input_name)
```

**C implementation:** [apr_dbd.c:300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-300)

Source: [apr_dbd.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-196) · [LMX adapter: db.lm2:21353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21353) · [apr_dbd.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-204) · [LMX adapter: db.lm2:21353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7db1e1860bf07ebe"></a>
## `apr_dbd_transaction_end`

apr_dbd_transaction_end: end a transaction (commit on success, rollback on error). May be a no-op.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | APR pool associated with the database transaction and its cleanup. † |
| `trans` | `@apr_dbd_transaction_t` | - the transaction. |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_end ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_transaction_t * trans )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_transaction_end`](../db.lm2#L21542):**

```lm2
db\sql\apr_util\dbd_transaction_end(input_driver input_pool input_trans)
```

**C implementation:** [apr_dbd.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-255)

Source: [apr_dbd.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-226) · [LMX adapter: db.lm2:21531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21531) · [apr_dbd.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-235) · [LMX adapter: db.lm2:21531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21531)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0de1514c4ba9fff3"></a>
## `apr_dbd_transaction_mode_get`

apr_dbd_transaction_mode_get: get the mode of transaction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `trans` | `@apr_dbd_transaction_t` | - the transaction |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_get ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans )
```

**Result:** mode of transaction

**Call shape [`apr_dbd_transaction_mode_get`](../db.lm2#L21240):**

```lm2
db\sql\apr_util\dbd_transaction_mode_get(input_driver input_trans)
```

<a id="worked-capi_0de1514c4ba9fff3"></a>
**LMX example · `apr_dbd_transaction_mode_get`**

Compare the result of `dbd_transaction_mode_get` with a reference value `expected` of the same type.

```lm2
int: observed := db\sql\apr_util\dbd_transaction_mode_get(driver trans)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [apr_dbd.c:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-263)

Source: [apr_dbd.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-243) · [LMX adapter: db.lm2:21231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21231) · [apr_dbd.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-249) · [LMX adapter: db.lm2:21231](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21231)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f9f461b6f2e2de6"></a>
## `apr_dbd_transaction_mode_set`

apr_dbd_transaction_mode_set: set the mode of transaction

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `trans` | `@apr_dbd_transaction_t` | - the transaction |
| `mode` | `int` | - new mode of the transaction |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_mode_set ( const apr_dbd_driver_t * driver , apr_dbd_transaction_t * trans , int mode )
```

**Result:** the mode of transaction in force after the call

**Call shape [`apr_dbd_transaction_mode_set`](../db.lm2#L21256):**

```lm2
db\sql\apr_util\dbd_transaction_mode_set(input_driver input_trans input_mode)
```

**C implementation:** [apr_dbd.c:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-269)

Source: [apr_dbd.h:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-252) · [LMX adapter: db.lm2:21245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21245) · [apr_dbd.h:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-259) · [LMX adapter: db.lm2:21245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21245)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_737c2c23dc136946"></a>
## `apr_dbd_transaction_start`

apr_dbd_transaction_start: start a transaction. May be a no-op.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `driver` | `const: @apr_dbd_driver_t` | - the driver |
| `pool` | `@apr_pool_t` | - a pool to use for error messages (if any). |
| `handle` | `@apr_dbd_t` | - the db connection |
| `trans` | `@@apr_dbd_transaction_t` | - ptr to a transaction.  May be null on entry |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbd_transaction_start ( const apr_dbd_driver_t * driver , apr_pool_t * pool , apr_dbd_t * handle , apr_dbd_transaction_t * * trans )
```

**Result:** 0 for success or error code

**Call shape [`apr_dbd_transaction_start`](../db.lm2#L21453):**

```lm2
db\sql\apr_util\dbd_transaction_start(input_driver input_pool input_handle input_trans)
```

<details>
<summary>Details from the library documentation</summary>

Note that transaction modes, set by calling
apr_dbd_transaction_mode_set(), will affect all query/select calls within
a transaction. By default, any error in query/select during a transaction
will cause the transaction to inherit the error code and any further
query/select calls will fail immediately. Put transaction in "ignore
errors" mode to avoid that. Use "rollback" mode to do explicit rollback.

</details>

**C implementation:** [apr_dbd.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbd%2Fapr_dbd.c&lang=en#line-242)

Source: [apr_dbd.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-207) · [LMX adapter: db.lm2:21440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21440) · [apr_dbd.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbd.h&lang=en#line-221) · [LMX adapter: db.lm2:21440](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-21440)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7026fee57f8e0ae9"></a>
## `apr_dbm_close`

Close a dbm file previously opened by apr_dbm_open

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database to close |

```c
APU_DECLARE ( void ) apr_dbm_close ( apr_dbm_t * dbm )
```

**Native result:** `void`.

**Call shape [`apr_dbm_close`](../db.lm2#L818):**

```lm2
db\apr_util\dbm_close(input_dbm)
```

**C implementation:** [apr_dbm.c:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-215)

Source: [apr_dbm.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-115) · [LMX adapter: db.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813) · [apr_dbm.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-119) · [LMX adapter: db.lm2:813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-813)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_24b7bb54c796a78b"></a>
## `apr_dbm_delete`

Delete a dbm record value by key It is not an error to delete a non-existent record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `key` | `apr_datum_t` | The key datum of the record to delete |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_delete ( apr_dbm_t * dbm , apr_datum_t key )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_delete`](../db.lm2#L233):**

```lm2
db\apr_util\dbm_delete(input_dbm input_key)
```

<a id="worked-capi_24b7bb54c796a78b"></a>
**LMX example · `apr_dbm_delete`**

Call `dbm_delete` once and compare the status with the one expected for this case.

```lm2
db\apr_util\apr_status_t: observed := db\apr_util\dbm_delete(dbm key)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [apr_dbm.c:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-232)

Source: [apr_dbm.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-138) · [LMX adapter: db.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-225) · [apr_dbm.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-144) · [LMX adapter: db.lm2:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-225)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_edb335f19c671368"></a>
## `apr_dbm_exists`

Search for a key within the dbm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `key` | `apr_datum_t` | The datum describing a key to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_dbm_exists ( apr_dbm_t * dbm , apr_datum_t key )
```

**Native result:** `int`.

**Call shape [`apr_dbm_exists`](../db.lm2#L245):**

```lm2
db\apr_util\dbm_exists(input_dbm input_key)
```

**C implementation:** [apr_dbm.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-237)

Source: [apr_dbm.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-146) · [LMX adapter: db.lm2:237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-237) · [apr_dbm.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-151) · [LMX adapter: db.lm2:237](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-237)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7f2bb196cb2228e3"></a>
## `apr_dbm_fetch`

Fetch a dbm record value by key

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

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_fetch`](../db.lm2#L275):**

```lm2
db\apr_util\dbm_fetch(input_dbm input_key input_pvalue)
```

**C implementation:** [apr_dbm.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-220)

Source: [apr_dbm.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-121) · [LMX adapter: db.lm2:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-265) · [apr_dbm.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-127) · [LMX adapter: db.lm2:265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-265)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_512008832dec1efe"></a>
## `apr_dbm_firstkey`

Retrieve the first record key from a dbm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `pkey` | `@apr_datum_t` | The key datum of the first record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_firstkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_firstkey`](../db.lm2#L288):**

```lm2
db\apr_util\dbm_firstkey(input_dbm input_pkey)
```

**C implementation:** [apr_dbm.c:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-242)

Source: [apr_dbm.h:153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-153) · [LMX adapter: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280) · [apr_dbm.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-158) · [LMX adapter: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_606fbf4113556aaa"></a>
## `apr_dbm_freedatum`

Proactively toss any memory associated with the apr_datum_t.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `data` | `apr_datum_t` | The datum to free. |

```c
APU_DECLARE ( void ) apr_dbm_freedatum ( apr_dbm_t * dbm , apr_datum_t data )
```

**Native result:** `void`.

**Call shape [`apr_dbm_freedatum`](../db.lm2#L221):**

```lm2
db\apr_util\dbm_freedatum(input_dbm input_data)
```

**C implementation:** [apr_dbm.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-252)

Source: [apr_dbm.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-167) · [LMX adapter: db.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-214) · [apr_dbm.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-172) · [LMX adapter: db.lm2:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-214)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d05e60315cfecc43"></a>
## `apr_dbm_get_usednames`

If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for allocating used1 and used2. |
| `pathname` | `const: @char` | The path name to generate used-names from. |
| `used1` | `const: @@char` | The first pathname used by the apr_dbm implementation. |
| `used2` | `const: @@char` | The second pathname used by apr_dbm. If only one file is used by the specific implementation, this will be set to NULL. |

```c
APU_DECLARE ( void ) apr_dbm_get_usednames ( apr_pool_t * pool , const char * pathname , const char * * used1 , const char * * used2 )
```

**Native result:** `void`.

**Call shape [`apr_dbm_get_usednames`](../db.lm2#L638):**

```lm2
db\apr_util\dbm_get_usednames(input_pool input_pathname input_used1 input_used2)
```

**C implementation:** [apr_dbm.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-288)

Source: [apr_dbm.h:205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-205) · [LMX adapter: db.lm2:624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-624) · [apr_dbm.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-217) · [LMX adapter: db.lm2:624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-624)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_97f5c7a50d6273a9"></a>
## `apr_dbm_get_usednames_ex`

If the specified file/path were passed to apr_dbm_open(), return the actual file/path names which would be (created and) used. At most, two files may be used; used2 may be NULL if only one file is used. The dbm file(s) don't need to exist. This function only manipulates the pathnames.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for allocating used1 and used2. |
| `type` | `const: @char` | The type of DBM you require info on @see apr_dbm_open_ex |
| `pathname` | `const: @char` | The path name to generate used-names from. |
| `used1` | `const: @@char` | The first pathname used by the apr_dbm implementation. |
| `used2` | `const: @@char` | The second pathname used by apr_dbm. If only one file is used by the specific implementation, this will be set to NULL. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_get_usednames_ex ( apr_pool_t * pool , const char * type , const char * pathname , const char * * used1 , const char * * used2 )
```

**Result:** An error if the specified type is invalid.

**Call shape [`apr_dbm_get_usednames_ex`](../db.lm2#L619):**

```lm2
db\apr_util\dbm_get_usednames_ex(input_pool input_type input_pathname input_used1 input_used2)
```

**C implementation:** [apr_dbm.c:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-272)

Source: [apr_dbm.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-185) · [LMX adapter: db.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-601) · [apr_dbm.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-199) · [LMX adapter: db.lm2:601](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-601)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0f108be064c1a753"></a>
## `apr_dbm_geterror`

Report more information when an apr_dbm function fails.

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

**Result:** The errbuf parameter, for convenience.

**Call shape [`apr_dbm_geterror`](../db.lm2#L313):**

```lm2
db\apr_util\dbm_geterror(input_dbm input_errcode input_errbuf input_errbufsize)
```

**C implementation:** [apr_dbm.c:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-257)

Source: [apr_dbm.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-174) · [LMX adapter: db.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-300) · [apr_dbm.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-183) · [LMX adapter: db.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0e2e91b990ac8996"></a>
## `apr_dbm_nextkey`

Retrieve the next record key from a dbm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@apr_dbm_t` | The database |
| `pkey` | `@apr_datum_t` | The key datum of the next record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_nextkey ( apr_dbm_t * dbm , apr_datum_t * pkey )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_nextkey`](../db.lm2#L295):**

```lm2
db\apr_util\dbm_nextkey(input_dbm input_pkey)
```

**C implementation:** [apr_dbm.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-247)

Source: [apr_dbm.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-160) · [LMX adapter: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280) · [apr_dbm.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-165) · [LMX adapter: db.lm2:280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-280)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fdf570a0e1102c99"></a>
## `apr_dbm_open`

Open a dbm file by file name The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | The newly opened database |
| `name` | `const: @char` | The dbm file name to open |
| `mode` | `apr_int32_t` | The flag value  APR_DBM_READONLY   open for read-only access APR_DBM_READWRITE  open for read-write access APR_DBM_RWCREATE   open for r/w, create if needed APR_DBM_RWTRUNC    open for r/w, truncate if already there |
| `perm` | `apr_fileperms_t` | Permissions to apply to if created |
| `cntxt` | `@apr_pool_t` | The pool to use when creating the dbm |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open ( apr_dbm_t * * dbm , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_open`](../db.lm2#L758):**

```lm2
db\apr_util\dbm_open(input_dbm input_name input_mode input_perm input_cntxt)
```

**C implementation:** [apr_dbm.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-208)

Source: [apr_dbm.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-95) · [LMX adapter: db.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-741) · [apr_dbm.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-111) · [LMX adapter: db.lm2:741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-741)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_44e6098ad66969fb"></a>
## `apr_dbm_open_ex`

Open a dbm file by file name and type of DBM The dbm name may not be a true file name, as many dbm packages append suffixes for seperate data and index files. In apr-util 0.9 and 1.x, the type arg was case insensitive. This was highly inefficient, and as of 2.x the dbm name must be provided in the correct case (lower case for all bundled providers)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dbm` | `@@apr_dbm_t` | The newly opened database |
| `type` | `const: @char` | The type of the DBM (not all may be available at run time)  db   for Berkeley DB files gdbm for GDBM files ndbm for NDBM files sdbm for SDBM files (always available) default for the default DBM type |
| `name` | `const: @char` | The dbm file name to open |
| `mode` | `apr_int32_t` | The flag value  APR_DBM_READONLY   open for read-only access APR_DBM_READWRITE  open for read-write access APR_DBM_RWCREATE   open for r/w, create if needed APR_DBM_RWTRUNC    open for r/w, truncate if already there |
| `perm` | `apr_fileperms_t` | Permissions to apply to if created |
| `cntxt` | `@apr_pool_t` | The pool to use when creating the dbm |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_dbm_open_ex ( apr_dbm_t * * dbm , const char * type , const char * name , apr_int32_t mode , apr_fileperms_t perm , apr_pool_t * cntxt )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_open_ex`](../db.lm2#L785):**

```lm2
db\apr_util\dbm_open_ex(input_dbm input_type input_name input_mode input_perm input_cntxt)
```

**C implementation:** [apr_dbm.c:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-193)

Source: [apr_dbm.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-61) · [LMX adapter: db.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-763) · [apr_dbm.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-89) · [LMX adapter: db.lm2:763](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-763)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_759a2985990f25c3"></a>
## `apr_dbm_store`

Store a dbm record value by key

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

**Native result:** `apr_status_t`.

**Call shape [`apr_dbm_store`](../db.lm2#L260):**

```lm2
db\apr_util\dbm_store(input_dbm input_key input_value)
```

**C implementation:** [apr_dbm.c:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fapr_dbm.c&lang=en#line-226)

Source: [apr_dbm.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-129) · [LMX adapter: db.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-250) · [apr_dbm.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_dbm.h&lang=en#line-135) · [LMX adapter: db.lm2:250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-250)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f8d951be2bf15aaa"></a>
## `apr_dynamic_fn_register`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const: @char` | Registry name of the optional function to register or retrieve. † |
| `pfn` | `@apr_opt_fn_t` | Function implementation to expose under the optional-function registry name. † |

```c
APU_DECLARE_NONSTD ( void ) apr_dynamic_fn_register ( const char * szName , apr_opt_fn_t * pfn )
```

**Native result:** `void`.

**Call shape [`apr_dynamic_fn_register`](../os.lm2#L1904):**

```lm2
os\apr_util\dynamic_fn_register(input_szName input_pfn)
```

**C implementation:** [apr_hooks.c:384](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-384)

Source: [apr_optional.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-60) · [LMX adapter: os.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1898) · [apr_optional.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-61) · [LMX adapter: os.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1898)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_574657af30eabda2"></a>
## `apr_dynamic_fn_retrieve`

Private function! DO NOT USE!

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const: @char` | Registry name of the optional function to register or retrieve. † |

**LMX result type:** `@apr_opt_fn_t`.

```c
APU_DECLARE ( apr_opt_fn_t * ) apr_dynamic_fn_retrieve ( const char * szName )
```

**Native result:** `apr_opt_fn_t *`.

**Call shape [`apr_dynamic_fn_retrieve`](../os.lm2#L1837):**

```lm2
os\apr_util\dynamic_fn_retrieve(input_szName)
```

**C implementation:** [apr_hooks.c:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-373)

Source: [apr_optional.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-75) · [LMX adapter: os.lm2:1831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1831) · [apr_optional.h:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional.h&lang=en#line-78) · [LMX adapter: os.lm2:1831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1831)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2798b17fcef3bf4"></a>
## `apr_hook_debug_show`

Print all of the information about the current hook. This is used for debugging purposes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const: @char` | The name of the hook |
| `aszPre` | `const_char_ptr_const_ptr` | All of the functions in the predecessor array |
| `aszSucc` | `const_char_ptr_const_ptr` | All of the functions in the successor array |

```c
APU_DECLARE ( void ) apr_hook_debug_show ( const char * szName , const char * const * aszPre , const char * const * aszSucc )
```

**Native result:** `void`.

**Call shape [`apr_hook_debug_show`](../os.lm2#L1893):**

```lm2
os\apr_util\hook_debug_show(input_szName input_aszPre input_aszSucc)
```

**C implementation:** [apr_hooks.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-286)

Source: [apr_hooks.h:337](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-337) · [LMX adapter: os.lm2:1884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1884) · [apr_hooks.h:344](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-344) · [LMX adapter: os.lm2:1884](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1884)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bad3f18a02484903"></a>
## `apr_hook_deregister_all`

Remove all currently registered functions.

### Arguments

No arguments.

```c
APU_DECLARE ( void ) apr_hook_deregister_all ( void )
```

**Native result:** `void`.

**Call shape [`apr_hook_deregister_all`](../os.lm2#L1960):**

```lm2
os\apr_util\hook_deregister_all()
```

**C implementation:** [apr_hooks.c:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-266)

Source: [apr_hooks.h:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-348) · [LMX adapter: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955) · [apr_hooks.h:351](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-351) · [LMX adapter: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3f57e94f41348b69"></a>
## `apr_hook_sort_all`

Sort all of the registered functions for a given hook.

### Arguments

No arguments.

```c
APU_DECLARE ( void ) apr_hook_sort_all ( void )
```

**Native result:** `void`.

**Call shape [`apr_hook_sort_all`](../os.lm2#L1966):**

```lm2
os\apr_util\hook_sort_all()
```

**C implementation:** [apr_hooks.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-244)

Source: [apr_hooks.h:332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-332) · [LMX adapter: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955) · [apr_hooks.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-335) · [LMX adapter: os.lm2:1955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1955)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_140d5b89a8157590"></a>
## `apr_hook_sort_register`

Register a hook function to be sorted.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szHookName` | `const: @char` | The name of the Hook the function is registered for |
| `aHooks` | `@@apr_array_header_t` | The array which stores all of the functions for this hook |

```c
APU_DECLARE ( void ) apr_hook_sort_register ( const char * szHookName , apr_array_header_t * * aHooks )
```

**Native result:** `void`.

**Call shape [`apr_hook_sort_register`](../os.lm2#L1916):**

```lm2
os\apr_util\hook_sort_register(input_szHookName input_aHooks)
```

**C implementation:** [apr_hooks.c:229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-229)

Source: [apr_hooks.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-325) · [LMX adapter: os.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1909) · [apr_hooks.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_hooks.h&lang=en#line-330) · [LMX adapter: os.lm2:1909](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1909)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_efbec99ade192405"></a>
## `apr_ldap_is_ldap_url`

Is this URL an ldap url? ldap://

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const: @char` | The url to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldap_url ( const char * url )
```

**Native result:** `int`.

**Call shape [`apr_ldap_is_ldap_url`](../os.lm2#L1847):**

```lm2
os\apr_util\ldap_is_ldap_url(input_url)
```

<a id="worked-capi_efbec99ade192405"></a>
**LMX example · `apr_ldap_is_ldap_url`**

Record the answer from `ldap_is_ldap_url` and count true results.

```lm2
int: matches := 0
int: flag := os\apr_util\ldap_is_ldap_url(url)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**C implementation:** [apr_ldap_url.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-117)

Source: [apr_ldap_url.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-70) · [LMX adapter: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841) · [apr_ldap_url.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-74) · [LMX adapter: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3ed1f46050fa5750"></a>
## `apr_ldap_is_ldapi_url`

Is this URL an ldap socket url? ldapi://

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const: @char` | The url to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldapi_url ( const char * url )
```

**Native result:** `int`.

**Call shape [`apr_ldap_is_ldapi_url`](../os.lm2#L1853):**

```lm2
os\apr_util\ldap_is_ldapi_url(input_url)
```

**C implementation:** [apr_ldap_url.c:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-157)

Source: [apr_ldap_url.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-82) · [LMX adapter: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841) · [apr_ldap_url.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-86) · [LMX adapter: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02b19af014b32af1"></a>
## `apr_ldap_is_ldaps_url`

Is this URL an SSL ldap url? ldaps://

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `url` | `const: @char` | The url to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_is_ldaps_url ( const char * url )
```

**Native result:** `int`.

**Call shape [`apr_ldap_is_ldaps_url`](../os.lm2#L1859):**

```lm2
os\apr_util\ldap_is_ldaps_url(input_url)
```

**C implementation:** [apr_ldap_url.c:137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-137)

Source: [apr_ldap_url.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-76) · [LMX adapter: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841) · [apr_ldap_url.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-80) · [LMX adapter: os.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1841)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2024a8a47aa497c8"></a>
## `apr_ldap_rebind_add`

APR LDAP rebind_add function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `ld` | `@LDAP` | The LDAP connectionhandle |
| `bindDN` | `const: @char` | The bind DN to be used for any binds while chasing referrals on this ldap connection. |
| `bindPW` | `const: @char` | The bind Password to be used for any binds while chasing referrals on this ldap connection. |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_add ( apr_pool_t * pool , LDAP * ld , const char * bindDN , const char * bindPW )
```

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Call form `apr_ldap_rebind_add`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

<details>
<summary>Details from the library documentation</summary>

This function creates a cross reference entry for the specified ldap
connection. The rebind callback function will look up this ldap
connection so it can retrieve the bindDN and bindPW for use in any
binds while referrals are being chased.

This function will add the callback to the LDAP handle passed in.

A cleanup is registered within the pool provided to remove this
entry when the pool is removed. Alternatively apr_ldap_rebind_remove()
can be called to explicitly remove the entry at will.

</details>

**C implementation — source variants:** [apr_ldap_rebind.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-98) · [apr_ldap_stub.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-126)

Source: [apr_ldap_rebind.h:54](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-54) · [LMX description: platform_extra_apr_util.lmx:299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-299) · [apr_ldap_rebind.h:75](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-75) · [LMX description: platform_extra_apr_util.lmx:299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-299)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e1f4fa297c19e7b4"></a>
## `apr_ldap_rebind_remove`

APR LDAP rebind_remove function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ld` | `@LDAP` | The LDAP connectionhandle |

```c
APU_DECLARE_LDAP ( apr_status_t ) apr_ldap_rebind_remove ( LDAP * ld )
```

**Native result:** `APU_DECLARE_LDAP ( apr_status_t )`.

**Call form `apr_ldap_rebind_remove`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

<details>
<summary>Details from the library documentation</summary>

This function removes the rebind cross reference entry for the
specified ldap connection.

If not explicitly removed, this function will be called automatically
when the pool is cleaned up.

</details>

**C implementation — source variants:** [apr_ldap_rebind.c:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-156) · [apr_ldap_stub.c:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_stub.c&lang=en#line-135)

Source: [apr_ldap_rebind.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-80) · [LMX description: platform_extra_apr_util.lmx:301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-301) · [apr_ldap_rebind.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_rebind.h&lang=en#line-91) · [LMX description: platform_extra_apr_util.lmx:301](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-301)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9a39d891d8398ac"></a>
## `apr_ldap_url_parse`

Parse an LDAP URL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `url_in` | `const: @char` | The URL to parse |
| `ludpp` | `@@apr_ldap_url_desc_t` | The structure to return the exploded URL |
| `result_err` | `@@apr_ldap_err_t` | The result structure of the operation |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

**Native result:** `int`.

**Call shape [`apr_ldap_url_parse`](../os.lm2#L1933):**

```lm2
os\apr_util\ldap_url_parse(input_pool input_url_in input_ludpp input_result_err)
```

**C implementation:** [apr_ldap_url.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-582)

Source: [apr_ldap_url.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-100) · [LMX adapter: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921) · [apr_ldap_url.h:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-107) · [LMX adapter: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bec7663d376d29b6"></a>
## `apr_ldap_url_parse_ext`

Parse an LDAP URL.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool to use |
| `url_in` | `const: @char` | The URL to parse |
| `ludpp` | `@@apr_ldap_url_desc_t` | The structure to return the exploded URL |
| `result_err` | `@@apr_ldap_err_t` | The result structure of the operation |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_ldap_url_parse_ext ( apr_pool_t * pool , const char * url_in , apr_ldap_url_desc_t * * ludpp , apr_ldap_err_t * * result_err )
```

**Native result:** `int`.

**Call shape [`apr_ldap_url_parse_ext`](../os.lm2#L1942):**

```lm2
os\apr_util\ldap_url_parse_ext(input_pool input_url_in input_ludpp input_result_err)
```

**C implementation:** [apr_ldap_url.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_url.c&lang=en#line-259)

Source: [apr_ldap_url.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-88) · [LMX adapter: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921) · [apr_ldap_url.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_ldap_url.h&lang=en#line-95) · [LMX adapter: os.lm2:1921](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1921)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2e62a922beaef536"></a>
## `apr_md4`

MD4 digest computation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `@[]uchar` | The MD4 digest |
| `input` | `const: @uchar` | message block to use |
| `inputLen` | `apr_size_t` | The length of the message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4 ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , const unsigned char * input , apr_size_t inputLen )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md4`](../hash.lm2#L295):**

```lm2
hash\apr_util\md4(input_digest input_input input_inputLen)
```

**C implementation:** [apr_md4.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-280)

Source: [apr_md4.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-120) · [LMX adapter: hash.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-285) · [apr_md4.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-126) · [LMX adapter: hash.lm2:285](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-285)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_14fdb0e8c57c6028"></a>
## `apr_md4_final`

MD4 finalization. Ends an MD4 message-digest operation, writing the message digest and zeroing the context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `@[]uchar` | The final MD4 digest |
| `context` | `@apr_md4_ctx_t` | The MD4 content we are finalizing. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_final ( unsigned char digest [ APR_MD4_DIGESTSIZE ] , apr_md4_ctx_t * context )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_final`](../hash.lm2#L308):**

```lm2
hash\apr_util\md4_final(input_digest input_context)
```

**C implementation:** [apr_md4.c:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-246)

Source: [apr_md4.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-110) · [LMX adapter: hash.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-300) · [apr_md4.h:116](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-116) · [LMX adapter: hash.lm2:300](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-300)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c98dc22cfc652bad"></a>
## `apr_md4_init`

MD4 Initialize. Begins an MD4 operation, writing a new context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | The MD4 context to initialize. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_init ( apr_md4_ctx_t * context )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_init`](../hash.lm2#L413):**

```lm2
hash\apr_util\md4_init(input_context)
```

<a id="worked-capi_c98dc22cfc652bad"></a>
**LMX example · `apr_md4_init`**

Call `md4_init` once and compare the status with the one expected for this case.

```lm2
hash\apr_util\apr_status_t: observed := hash\apr_util\md4_init(context)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [apr_md4.c:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-114)

Source: [apr_md4.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-80) · [LMX adapter: hash.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-407) · [apr_md4.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-84) · [LMX adapter: hash.lm2:407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-407)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3b3cf4cec83b1962"></a>
## `apr_md4_set_xlate`

MDr4 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | The MD4 content to set the translation for. |
| `xlate` | `@apr_xlate_t` | The translation handle to use for this MD4 context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_set_xlate ( apr_md4_ctx_t * context , apr_xlate_t * xlate )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_set_xlate`](../hash.lm2#L222):**

```lm2
hash\apr_util\md4_set_xlate(input_context input_xlate)
```

**C implementation:** [apr_md4.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-136)

Source: [apr_md4.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-87) · [LMX adapter: hash.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-213) · [apr_md4.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-93) · [LMX adapter: hash.lm2:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-213)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_55407dfe1f9da87b"></a>
## `apr_md4_update`

MD4 block update operation. Continue an MD4 message-digest operation, processing another message block, and updating the context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md4_ctx_t` | The MD4 content to update. |
| `input` | `const: @uchar` | next message block to update |
| `inputLen` | `apr_size_t` | The length of the next message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md4_update ( apr_md4_ctx_t * context , const unsigned char * input , apr_size_t inputLen )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md4_update`](../hash.lm2#L208):**

```lm2
hash\apr_util\md4_update(input_context input_input input_inputLen)
```

**C implementation:** [apr_md4.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md4.c&lang=en#line-160)

Source: [apr_md4.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-99) · [LMX adapter: hash.lm2:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-197) · [apr_md4.h:106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md4.h&lang=en#line-106) · [LMX adapter: hash.lm2:197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-197)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1ab1e4ac11333a53"></a>
## `apr_md5`

MD5 in one step

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `@[]uchar` | The final MD5 digest |
| `input` | `const: @` | The message block to use |
| `inputLen` | `apr_size_t` | The length of the message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5 ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , const void * input , apr_size_t inputLen )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md5`](../hash.lm2#L323):**

```lm2
hash\apr_util\md5(input_digest input_input input_inputLen)
```

**C implementation:** [apr_md5.c:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-321)

Source: [apr_md5.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-122) · [LMX adapter: hash.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-313) · [apr_md5.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-128) · [LMX adapter: hash.lm2:313](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-313)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1675876de42f295f"></a>
## `apr_md5_encode`

Encode a password using an MD5 algorithm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `password` | `const: @char` | The password to encode |
| `salt` | `const: @char` | The salt string to use for the encoding |
| `result` | `@char` | The string to store the encoded password in |
| `nbytes` | `apr_size_t` | The size of the result buffer |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_encode ( const char * password , const char * salt , char * result , apr_size_t nbytes )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_encode`](../hash.lm2#L108):**

```lm2
hash\apr_util\md5_encode(input_password input_salt input_result input_nbytes)
```

**C implementation:** [apr_md5.c:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-504)

Source: [apr_md5.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-132) · [LMX adapter: hash.lm2:96](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-96) · [apr_md5.h:139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-139) · [LMX adapter: hash.lm2:96](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-96)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a44d7ef737ab2cb6"></a>
## `apr_md5_final`

MD5 finalization. Ends an MD5 message-digest operation, writing the message digest and zeroing the context

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `@[]uchar` | The final MD5 digest |
| `context` | `@apr_md5_ctx_t` | The MD5 content we are finalizing. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_final ( unsigned char digest [ APR_MD5_DIGESTSIZE ] , apr_md5_ctx_t * context )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_final`](../hash.lm2#L336):**

```lm2
hash\apr_util\md5_final(input_digest input_context)
```

**C implementation:** [apr_md5.c:288](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-288)

Source: [apr_md5.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-113) · [LMX adapter: hash.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-328) · [apr_md5.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-119) · [LMX adapter: hash.lm2:328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-328)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cb9b413e34888401"></a>
## `apr_md5_init`

MD5 Initialize. Begins an MD5 operation, writing a new context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | The MD5 context to initialize. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_init ( apr_md5_ctx_t * context )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_init`](../hash.lm2#L424):**

```lm2
hash\apr_util\md5_init(input_context)
```

**C implementation:** [apr_md5.c:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-145)

Source: [apr_md5.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-87) · [LMX adapter: hash.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-418) · [apr_md5.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-91) · [LMX adapter: hash.lm2:418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-418)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_234d00a809100534"></a>
## `apr_md5_set_xlate`

MD5 translation setup. Provides the APR translation handle to be used for translating the content before calculating the digest.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | The MD5 content to set the translation for. |
| `xlate` | `@apr_xlate_t` | The translation handle to use for this MD5 context |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_set_xlate ( apr_md5_ctx_t * context , apr_xlate_t * xlate )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_set_xlate`](../hash.lm2#L252):**

```lm2
hash\apr_util\md5_set_xlate(input_context input_xlate)
```

**C implementation:** [apr_md5.c:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-163)

Source: [apr_md5.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-93) · [LMX adapter: hash.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-243) · [apr_md5.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-99) · [LMX adapter: hash.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-243)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f3ad172afc5d1165"></a>
## `apr_md5_update`

MD5 block update operation. Continue an MD5 message-digest operation, processing another message block, and updating the context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_md5_ctx_t` | The MD5 content to update. |
| `input` | `const: @` | next message block to update |
| `inputLen` | `apr_size_t` | The length of the next message block |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_md5_update ( apr_md5_ctx_t * context , const void * input , apr_size_t inputLen )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_md5_update`](../hash.lm2#L238):**

```lm2
hash\apr_util\md5_update(input_context input_input input_inputLen)
```

**C implementation:** [apr_md5.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_md5.c&lang=en#line-278)

Source: [apr_md5.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-102) · [LMX adapter: hash.lm2:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-227) · [apr_md5.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-109) · [LMX adapter: hash.lm2:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-227)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95b2ceac299340d7"></a>
## `apr_memcache_add`

Adds value by key on the server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const: apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
already exists on the server.

**Call shape [`apr_memcache_add`](../db.lm2#L460):**

```lm2
db\apr_util\memcache_add(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

**C implementation:** [apr_memcache.c:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-706)

Source: [apr_memcache.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-298) · [LMX adapter: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443) · [apr_memcache.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-309) · [LMX adapter: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_dc65b67bace5e8c0"></a>
## `apr_memcache_add_multget_key`

Add a key to a hash for a multiget query if the hash (*value) is NULL it will be created

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data_pool` | `@apr_pool_t` | pool from where the hash and their items are created from |
| `key` | `const: @char` | null terminated string containing the key |
| `values` | `@@apr_hash_t` | hash of keys and values that this key will be added to |

```c
APU_DECLARE ( void ) apr_memcache_add_multget_key ( apr_pool_t * data_pool , const char * key , apr_hash_t * * values )
```

**Native result:** `void`.

**Call shape [`apr_memcache_add_multget_key`](../db.lm2#L652):**

```lm2
db\apr_util\memcache_add_multget_key(input_data_pool input_key input_values)
```

**C implementation:** [apr_memcache.c:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1147)

Source: [apr_memcache.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-255) · [LMX adapter: db.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-643) · [apr_memcache.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-263) · [LMX adapter: db.lm2:643](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-643)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_92aa75cf9e6612c8"></a>
## `apr_memcache_add_server`

Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `server` | `@apr_memcache_server_t` | Server to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_add_server ( apr_memcache_t * mc , apr_memcache_server_t * server )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_add_server`](../db.lm2#L515):**

```lm2
db\apr_util\memcache_add_server(input_mc input_server)
```

<details>
<summary>Details from the library documentation</summary>

warning: Changing servers after startup may cause keys to go to
different servers.

</details>

**C implementation:** [apr_memcache.c:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-132)

Source: [apr_memcache.h:164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-164) · [LMX adapter: db.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-507) · [apr_memcache.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-172) · [LMX adapter: db.lm2:507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-507)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_64982c7826ce7213"></a>
## `apr_memcache_create`

Creates a new memcached client object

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

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_create`](../db.lm2#L571):**

```lm2
db\apr_util\memcache_create(input_p input_max_servers input_flags input_mc)
```

**C implementation:** [apr_memcache.c:448](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-448)

Source: [apr_memcache.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-225) · [LMX adapter: db.lm2:559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-559) · [apr_memcache.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-232) · [LMX adapter: db.lm2:559](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-559)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_603189dd797aa704"></a>
## `apr_memcache_decr`

Decrements a value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `n` | `apr_int32_t` | number to decrement by |
| `new_value` | `@apr_uint32_t` | new value after decrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_decr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * new_value )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_decr`](../db.lm2#L374):**

```lm2
db\apr_util\memcache_decr(input_mc input_key input_n input_new_value)
```

**C implementation:** [apr_memcache.c:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1043)

Source: [apr_memcache.h:355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-355) · [LMX adapter: db.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-362) · [apr_memcache.h:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-362) · [LMX adapter: db.lm2:362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-362)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7da03f3e2e1c21e3"></a>
## `apr_memcache_delete`

Deletes a key from a server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `timeout` | `apr_uint32_t` | time for the delete to stop other clients from adding |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_delete ( apr_memcache_t * mc , const char * key , apr_uint32_t timeout )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_delete`](../db.lm2#L421):**

```lm2
db\apr_util\memcache_delete(input_mc input_key input_timeout)
```

**C implementation:** [apr_memcache.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-889)

Source: [apr_memcache.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-333) · [LMX adapter: db.lm2:411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-411) · [apr_memcache.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-339) · [LMX adapter: db.lm2:411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-411)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_77abd9a50fb77688"></a>
## `apr_memcache_disable_server`

Disable a Server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `ms` | `@apr_memcache_server_t` | Server to Disable |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_disable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_disable_server`](../db.lm2#L496):**

```lm2
db\apr_util\memcache_disable_server(input_mc input_ms)
```

**C implementation:** [apr_memcache.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-283)

Source: [apr_memcache.h:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-196) · [LMX adapter: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488) · [apr_memcache.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-201) · [LMX adapter: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_29c17075638c577f"></a>
## `apr_memcache_enable_server`

Enables a Server for use again

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `ms` | `@apr_memcache_server_t` | Server to Activate |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_enable_server ( apr_memcache_t * mc , apr_memcache_server_t * ms )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_enable_server`](../db.lm2#L503):**

```lm2
db\apr_util\memcache_enable_server(input_mc input_ms)
```

**C implementation:** [apr_memcache.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-271)

Source: [apr_memcache.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-187) · [LMX adapter: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488) · [apr_memcache.h:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-192) · [LMX adapter: db.lm2:488](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-488)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_456f4df0fd1e0324"></a>
## `apr_memcache_find_server`

Finds a Server object based on a hostname/port pair

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `host` | `const: @char` | Hostname of the server |
| `port` | `apr_port_t` | Port of the server |

**LMX result type:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server ( apr_memcache_t * mc , const char * host , apr_port_t port )
```

**Result:** Server with matching Hostname and Port, or NULL if none was found.

**Call shape [`apr_memcache_find_server`](../db.lm2#L406):**

```lm2
db\apr_util\memcache_find_server(input_mc input_host input_port)
```

**C implementation:** [apr_memcache.c:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-210)

Source: [apr_memcache.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-176) · [LMX adapter: db.lm2:395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-395) · [apr_memcache.h:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-183) · [LMX adapter: db.lm2:395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-395)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2b6d3fc64f9f5bce"></a>
## `apr_memcache_find_server_hash`

Picks a server based on a hash

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `hash` | `const: apr_uint32_t` | Hashed value of a Key |

**LMX result type:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash ( apr_memcache_t * mc , const apr_uint32_t hash )
```

**Result:** server that controls specified hash

**Call shape [`apr_memcache_find_server_hash`](../db.lm2#L357):**

```lm2
db\apr_util\memcache_find_server_hash(input_mc input_hash)
```

<a id="worked-capi_2b6d3fc64f9f5bce"></a>
**LMX example · `apr_memcache_find_server_hash`**

Save the address returned by `memcache_find_server_hash` and check it before accessing the data.

```lm2
@db\apr_util\apr_memcache_server_t: address := db\apr_util\memcache_find_server_hash(mc hash)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

see: apr_memcache_hash

</details>

**C implementation:** [apr_memcache.c:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-149)

Source: [apr_memcache.h:147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-147) · [LMX adapter: db.lm2:348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-348) · [apr_memcache.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-154) · [LMX adapter: db.lm2:348](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-348)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d170f44d549ae52"></a>
## `apr_memcache_find_server_hash_default`

server selection compatible with the standard Perl Client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `mc` | `@apr_memcache_t` | Cache-client server pool from which the key hash selects a server. † |
| `hash` | `const: apr_uint32_t` | Hash of the cache key used to select a server. † |

**LMX result type:** `@apr_memcache_server_t`.

```c
APU_DECLARE ( apr_memcache_server_t * ) apr_memcache_find_server_hash_default ( void * baton , apr_memcache_t * mc , const apr_uint32_t hash )
```

**Native result:** `apr_memcache_server_t *`.

**Call shape [`apr_memcache_find_server_hash_default`](../db.lm2#L209):**

```lm2
db\apr_util\memcache_find_server_hash_default(input_baton input_mc input_hash)
```

**C implementation:** [apr_memcache.c:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-160)

Source: [apr_memcache.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-157) · [LMX adapter: db.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-198) · [apr_memcache.h:160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-160) · [LMX adapter: db.lm2:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-198)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7faa0608d08e93a9"></a>
## `apr_memcache_getp`

Gets a value from the server, allocating the value out of p

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `p` | `@apr_pool_t` | Pool to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@@char` | location of the allocated value |
| `len` | `@apr_size_t` | length of data at baton |
| `flags` | `@apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_getp ( apr_memcache_t * mc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_getp`](../db.lm2#L536):**

```lm2
db\apr_util\memcache_getp(input_mc input_p input_key input_baton input_len input_flags)
```

**C implementation:** [apr_memcache.c:757](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-757)

Source: [apr_memcache.h:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-237) · [LMX adapter: db.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-520) · [apr_memcache.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-247) · [LMX adapter: db.lm2:520](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-520)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8c3eacb21d55add6"></a>
## `apr_memcache_hash`

Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old memcached clients.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | The memcache client object to use |
| `data` | `const: @char` | Data to be hashed |
| `data_len` | `const: apr_size_t` | Length of the data to use |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash ( apr_memcache_t * mc , const char * data , const apr_size_t data_len )
```

**Result:** crc32 hash of data

**Call shape [`apr_memcache_hash`](../db.lm2#L438):**

```lm2
db\apr_util\memcache_hash(input_mc input_data input_data_len)
```

<a id="worked-capi_8c3eacb21d55add6"></a>
**LMX example · `apr_memcache_hash`**

Collect the inputs of `memcache_hash` in one method description.

```lm2
ReadMemcacheHash:
    @db\apr_util\apr_memcache_t: mc
    const: @char: data
    const: db\apr_util\apr_size_t: data_len
    return: db\apr_util\apr_uint32_t
    run:
        return: db\apr_util\memcache_hash(mc data data_len)
```

Calling `run` yields a `apr_uint32_t` value that another method of the same input type can receive.

**C implementation:** [apr_memcache.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-566)

Source: [apr_memcache.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-121) · [LMX adapter: db.lm2:426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-426) · [apr_memcache.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-129) · [LMX adapter: db.lm2:426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-426)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_794037e333283ba7"></a>
## `apr_memcache_hash_crc32`

Pure CRC32 Hash. Used by some clients.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const: @char` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const: apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

**Native result:** `apr_uint32_t`.

**Call shape [`apr_memcache_hash_crc32`](../db.lm2#L184):**

```lm2
db\apr_util\memcache_hash_crc32(input_baton input_data input_data_len)
```

**C implementation:** [apr_memcache.c:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-542)

Source: [apr_memcache.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-133) · [LMX adapter: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173) · [apr_memcache.h:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-136) · [LMX adapter: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f9653edc442fba7e"></a>
## `apr_memcache_hash_default`

hash compatible with the standard Perl Client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const: @char` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const: apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_memcache_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

**Native result:** `apr_uint32_t`.

**Call shape [`apr_memcache_hash_default`](../db.lm2#L193):**

```lm2
db\apr_util\memcache_hash_default(input_baton input_data input_data_len)
```

**C implementation:** [apr_memcache.c:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-556)

Source: [apr_memcache.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-140) · [LMX adapter: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173) · [apr_memcache.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-143) · [LMX adapter: db.lm2:173](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-173)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_85cb906e34078fa8"></a>
## `apr_memcache_incr`

Increments a value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `n` | `apr_int32_t` | number to increment by |
| `nv` | `@apr_uint32_t` | new value after incrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_incr ( apr_memcache_t * mc , const char * key , apr_int32_t n , apr_uint32_t * nv )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_incr`](../db.lm2#L390):**

```lm2
db\apr_util\memcache_incr(input_mc input_key input_n input_nv)
```

**C implementation:** [apr_memcache.c:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1028)

Source: [apr_memcache.h:343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-343) · [LMX adapter: db.lm2:378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-378) · [apr_memcache.h:350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-350) · [LMX adapter: db.lm2:378](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-378)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b2fee75698c739e2"></a>
## `apr_memcache_multgetp`

Gets multiple values from the server, allocating the values out of p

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

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_multgetp`](../db.lm2#L554):**

```lm2
db\apr_util\memcache_multgetp(input_mc input_temp_pool input_data_pool input_values)
```

**C implementation:** [apr_memcache.c:1206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1206)

Source: [apr_memcache.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-267) · [LMX adapter: db.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-541) · [apr_memcache.h:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-277) · [LMX adapter: db.lm2:541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_72ee629275c2064b"></a>
## `apr_memcache_replace`

Replaces value by key on the server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const: apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_replace ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Result:** APR_SUCCESS if the key was added, APR_EEXIST if the key
did not exist on the server.

**Call shape [`apr_memcache_replace`](../db.lm2#L472):**

```lm2
db\apr_util\memcache_replace(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

**C implementation:** [apr_memcache.c:721](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-721)

Source: [apr_memcache.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-316) · [LMX adapter: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443) · [apr_memcache.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-327) · [LMX adapter: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b395613eb883ed7"></a>
## `apr_memcache_server_create`

Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to use |
| `host` | `const: @char` | hostname of the server |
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

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_server_create`](../db.lm2#L596):**

```lm2
db\apr_util\memcache_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_ns)
```

<details>
<summary>Details from the library documentation</summary>

see: apr_reslist_create

</details>

**C implementation:** [apr_memcache.c:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-399)

Source: [apr_memcache.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-204) · [LMX adapter: db.lm2:576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-576) · [apr_memcache.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-217) · [LMX adapter: db.lm2:576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-576)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7c4ba6470f4f3f72"></a>
## `apr_memcache_set`

Sets a value by key on the server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mc` | `@apr_memcache_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const: apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time in seconds for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_memcache_set ( apr_memcache_t * mc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_set`](../db.lm2#L483):**

```lm2
db\apr_util\memcache_set(input_mc input_key input_baton input_data_size input_timeout input_flags)
```

**C implementation:** [apr_memcache.c:691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-691)

Source: [apr_memcache.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-282) · [LMX adapter: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443) · [apr_memcache.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-291) · [LMX adapter: db.lm2:443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-443)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8980fbd56ecd6fa2"></a>
## `apr_memcache_stats`

Query a server for statistics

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

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_stats`](../db.lm2#L328):**

```lm2
db\apr_util\memcache_stats(input_ms input_p input_stats)
```

**C implementation:** [apr_memcache.c:1687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1687)

Source: [apr_memcache.h:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-427) · [LMX adapter: db.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-318) · [apr_memcache.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-433) · [LMX adapter: db.lm2:318](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-318)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_04c4c2555bbefdf2"></a>
## `apr_memcache_version`

Query a server's version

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

**Native result:** `apr_status_t`.

**Call shape [`apr_memcache_version`](../db.lm2#L343):**

```lm2
db\apr_util\memcache_version(input_ms input_p input_baton)
```

**C implementation:** [apr_memcache.c:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmemcache%2Fapr_memcache.c&lang=en#line-1059)

Source: [apr_memcache.h:367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-367) · [LMX adapter: db.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-333) · [apr_memcache.h:374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_memcache.h&lang=en#line-374) · [LMX adapter: db.lm2:333](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-333)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9e37ab8e8043b221"></a>
## `apr_optional_hook_add`

Function to implement the APR_OPTIONAL_HOOK Macro

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const: @char` | The name of the hook |
| `pfn` | `apr_optional_hook_add_pfn_callback` | A pointer to a function that will be called |
| `aszPre` | `const_char_ptr_const_ptr` | a NULL-terminated array of strings that name modules whose hooks should precede this one |
| `aszSucc` | `const_char_ptr_const_ptr` | a NULL-terminated array of strings that name modules whose hooks should succeed this one |
| `nOrder` | `int` | an integer determining order before honouring aszPre and aszSucc (for example HOOK_MIDDLE) |

```c
APU_DECLARE ( void ) apr_optional_hook_add ( const char * szName , void ( * pfn ) ( void ) , const char * const * aszPre , const char * const * aszSucc , int nOrder )
```

**Native result:** `void`.

**Call shape [`apr_optional_hook_add`](../os.lm2#L1879):**

```lm2
os\apr_util\optional_hook_add(input_szName input_pfn input_aszPre input_aszSucc input_nOrder)
```

<details>
<summary>Details from the library documentation</summary>

see: APR_OPTIONAL_HOOK

</details>

**C implementation:** [apr_hooks.c:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-339)

Source: [apr_optional_hooks.h:35](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-35) · [LMX adapter: os.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1864) · [apr_optional_hooks.h:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-48) · [LMX adapter: os.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1864)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_46f0e26ed0b5aefd"></a>
## `apr_optional_hook_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `szName` | `const: @char` | - the name of the function |

**LMX result type:** `@apr_array_header_t`.

```c
APU_DECLARE ( apr_array_header_t * ) apr_optional_hook_get ( const char * szName )
```

**Result:** the hook structure for a given hook

**Call shape [`apr_optional_hook_get`](../os.lm2#L1827):**

```lm2
os\apr_util\optional_hook_get(input_szName)
```

**C implementation:** [apr_hooks.c:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fhooks%2Fapr_hooks.c&lang=en#line-324)

Source: [apr_optional_hooks.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-69) · [LMX adapter: os.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1821) · [apr_optional_hooks.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_optional_hooks.h&lang=en#line-74) · [LMX adapter: os.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1821)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a8a5d9888e0f0ac"></a>
## `apr_password_validate`

Validate hashes created by APR-supported algorithms: md5, bcrypt, and sha1. hashes created by crypt are supported only on platforms that provide crypt(3), so don't rely on that function unless you know that your application will be run only on platforms that support it. On platforms that don't support crypt(3), this falls back to a clear text string comparison.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `passwd` | `const: @char` | The password to validate |
| `hash` | `const: @char` | The password to validate against |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_password_validate ( const char * passwd , const char * hash )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_password_validate`](../hash.lm2#L91):**

```lm2
hash\apr_util\password_validate(input_passwd input_hash)
```

**C implementation:** [apr_passwd.c:192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_passwd.c&lang=en#line-192)

Source: [apr_md5.h:157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-157) · [LMX adapter: hash.lm2:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-80) · [apr_md5.h:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_md5.h&lang=en#line-167) · [LMX adapter: hash.lm2:80](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-80)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_878aec08cbfda9c7"></a>
## `apr_queue_create`

create a FIFO queue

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

**Native result:** `apr_status_t`.

**Call shape [`apr_queue_create`](../seq.lm2#L1872):**

```lm2
seq\apr_util\queue_create(input_queue input_queue_capacity input_a)
```

**C implementation:** [apr_queue.c:101](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-101)

Source: [apr_queue.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-49) · [LMX adapter: seq.lm2:1862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1862) · [apr_queue.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-55) · [LMX adapter: seq.lm2:1862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1862)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ccd478834ba21042"></a>
## `apr_queue_interrupt_all`

interrupt all the threads blocking on this queue.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_interrupt_all ( apr_queue_t * queue )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_queue_interrupt_all`](../seq.lm2#L2054):**

```lm2
seq\apr_util\queue_interrupt_all(input_queue)
```

**C implementation:** [apr_queue.c:362](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-362)

Source: [apr_queue.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-115) · [LMX adapter: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048) · [apr_queue.h:120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-120) · [LMX adapter: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_cdbe1f6b87177fbf"></a>
## `apr_queue_pop`

pop/get an object from the queue, blocking if the queue is already empty

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_pop ( apr_queue_t * queue , void * * data )
```

**Result:** APR_EINTR the blocking was interrupted (try again)
APR_EOF if the queue has been terminated
APR_SUCCESS on a successful pop

**Call shape [`apr_queue_pop`](../seq.lm2#L1772):**

```lm2
seq\apr_util\queue_pop(input_queue input_data)
```

**C implementation:** [apr_queue.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-261)

Source: [apr_queue.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-70) · [LMX adapter: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762) · [apr_queue.h:79](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-79) · [LMX adapter: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1b945eb1c646749e"></a>
## `apr_queue_push`

push/add an object to the queue, blocking if the queue is already full

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_push ( apr_queue_t * queue , void * data )
```

**Result:** APR_EINTR the blocking was interrupted (try again)
APR_EOF the queue has been terminated
APR_SUCCESS on a successful push

**Call shape [`apr_queue_push`](../seq.lm2#L1748):**

```lm2
seq\apr_util\queue_push(input_queue input_data)
```

**C implementation:** [apr_queue.c:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-148)

Source: [apr_queue.h:59](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-59) · [LMX adapter: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738) · [apr_queue.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-68) · [LMX adapter: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abec617f584ee888"></a>
## `apr_queue_size`

returns the size of the queue.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |

**LMX result type:** `uint`.

```c
APU_DECLARE ( unsigned int ) apr_queue_size ( apr_queue_t * queue )
```

**Result:** the size of the queue

**Call shape [`apr_queue_size`](../seq.lm2#L2071):**

```lm2
seq\apr_util\queue_size(input_queue)
```

<a id="worked-capi_abec617f584ee888"></a>
**LMX example · `apr_queue_size`**

Compare the result of `queue_size` with a threshold of 16, including the boundary.

```lm2
uint: measured := seq\apr_util\queue_size(queue)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

<details>
<summary>Details from the library documentation</summary>

warning: this is not threadsafe, and is intended for reporting/monitoring
of the queue.

</details>

**C implementation:** [apr_queue.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-251)

Source: [apr_queue.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-105) · [LMX adapter: seq.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2064) · [apr_queue.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-113) · [LMX adapter: seq.lm2:2064](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2064)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ac23af31f64b6cf7"></a>
## `apr_queue_term`

terminate the queue, sending an interrupt to all the blocking threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_term ( apr_queue_t * queue )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_queue_term`](../seq.lm2#L2060):**

```lm2
seq\apr_util\queue_term(input_queue)
```

**C implementation:** [apr_queue.c:379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-379)

Source: [apr_queue.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-122) · [LMX adapter: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048) · [apr_queue.h:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-128) · [LMX adapter: seq.lm2:2048](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2048)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a50a9805998f358"></a>
## `apr_queue_trypop`

pop/get an object to the queue, returning immediately if the queue is empty

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypop ( apr_queue_t * queue , void * * data )
```

**Result:** APR_EINTR the blocking operation was interrupted (try again)
APR_EAGAIN the queue is empty
APR_EOF the queue has been terminated
APR_SUCCESS on a successful pop

**Call shape [`apr_queue_trypop`](../seq.lm2#L1781):**

```lm2
seq\apr_util\queue_trypop(input_queue input_data)
```

**C implementation:** [apr_queue.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-325)

Source: [apr_queue.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-93) · [LMX adapter: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762) · [apr_queue.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-103) · [LMX adapter: seq.lm2:1762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1762)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1db793b2cc6401a6"></a>
## `apr_queue_trypush`

push/add an object to the queue, returning immediately if the queue is full

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `queue` | `@apr_queue_t` | the queue |
| `data` | `@` | the data |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_queue_trypush ( apr_queue_t * queue , void * data )
```

**Result:** APR_EINTR the blocking operation was interrupted (try again)
APR_EAGAIN the queue is full
APR_EOF the queue has been terminated
APR_SUCCESS on a successful push

**Call shape [`apr_queue_trypush`](../seq.lm2#L1757):**

```lm2
seq\apr_util\queue_trypush(input_queue input_data)
```

**C implementation:** [apr_queue.c:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_queue.c&lang=en#line-211)

Source: [apr_queue.h:81](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-81) · [LMX adapter: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738) · [apr_queue.h:91](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_queue.h&lang=en#line-91) · [LMX adapter: seq.lm2:1738](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1738)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_02111ffbc879e844"></a>
## `apr_redis_add_server`

Adds a server to a client object Adding servers is not thread safe, and should be done once at startup.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `server` | `@apr_redis_server_t` | Server to add |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_add_server ( apr_redis_t * rc , apr_redis_server_t * server )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_add_server`](../db.lm2#L16724):**

```lm2
db\redis\apr_util\redis_add_server(input_rc input_server)
```

<details>
<summary>Details from the library documentation</summary>

warning: Changing servers after startup may cause keys to go to
different servers.

</details>

**C implementation:** [apr_redis.c:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-143)

Source: [apr_redis.h:176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-176) · [LMX adapter: db.lm2:16716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16716) · [apr_redis.h:184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-184) · [LMX adapter: db.lm2:16716](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16716)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0e1566f5fa06fc1"></a>
## `apr_redis_create`

Creates a new redisd client object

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

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_create`](../db.lm2#L16461):**

```lm2
db\redis\apr_util\redis_create(input_p input_max_servers input_flags input_rc)
```

**C implementation:** [apr_redis.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-483)

Source: [apr_redis.h:239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-239) · [LMX adapter: db.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16449) · [apr_redis.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-246) · [LMX adapter: db.lm2:16449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16449)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eaa565f194e81e59"></a>
## `apr_redis_decr`

Decrements a value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `inc` | `apr_int32_t` | number to decrement by |
| `new_value` | `@apr_uint32_t` | new value after decrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_decr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_decr`](../db.lm2#L16557):**

```lm2
db\redis\apr_util\redis_decr(input_rc input_key input_inc input_new_value)
```

**C implementation:** [apr_redis.c:1403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1403)

Source: [apr_redis.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-339) · [LMX adapter: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16545) · [apr_redis.h:346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-346) · [LMX adapter: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_58d75b1a88e7f02f"></a>
## `apr_redis_delete`

Deletes a key from a server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `timeout` | `apr_uint32_t` | time for the delete to stop other clients from adding |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_delete ( apr_redis_t * rc , const char * key , apr_uint32_t timeout )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_delete`](../db.lm2#L16597):**

```lm2
db\redis\apr_util\redis_delete(input_rc input_key input_timeout)
```

**C implementation:** [apr_redis.c:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1030)

Source: [apr_redis.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-298) · [LMX adapter: db.lm2:16587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16587) · [apr_redis.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-304) · [LMX adapter: db.lm2:16587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16587)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a3d190135de4c7e"></a>
## `apr_redis_disable_server`

Disable a Server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `rs` | `@apr_redis_server_t` | Server to Disable |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_disable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_disable_server`](../db.lm2#L16705):**

```lm2
db\redis\apr_util\redis_disable_server(input_rc input_rs)
```

**C implementation:** [apr_redis.c:297](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-297)

Source: [apr_redis.h:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-208) · [LMX adapter: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16697) · [apr_redis.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-213) · [LMX adapter: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16697)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_adb2913a005881ce"></a>
## `apr_redis_enable_server`

Enables a Server for use again

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `rs` | `@apr_redis_server_t` | Server to Activate |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_enable_server ( apr_redis_t * rc , apr_redis_server_t * rs )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_enable_server`](../db.lm2#L16712):**

```lm2
db\redis\apr_util\redis_enable_server(input_rc input_rs)
```

**C implementation:** [apr_redis.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-285)

Source: [apr_redis.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-199) · [LMX adapter: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16697) · [apr_redis.h:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-204) · [LMX adapter: db.lm2:16697](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16697)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6c9ccb4c518c0e89"></a>
## `apr_redis_find_server`

Finds a Server object based on a hostname/port pair

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `host` | `const: @char` | Hostname of the server |
| `port` | `apr_port_t` | Port of the server |

**LMX result type:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server ( apr_redis_t * rc , const char * host , apr_port_t port )
```

**Result:** Server with matching Hostname and Port, or NULL if none was found.

**Call shape [`apr_redis_find_server`](../db.lm2#L16582):**

```lm2
db\redis\apr_util\redis_find_server(input_rc input_host input_port)
```

**C implementation:** [apr_redis.c:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-219)

Source: [apr_redis.h:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-188) · [LMX adapter: db.lm2:16571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16571) · [apr_redis.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-195) · [LMX adapter: db.lm2:16571](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16571)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0ea96f1bf90f2e84"></a>
## `apr_redis_find_server_hash`

Picks a server based on a hash

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `hash` | `const: apr_uint32_t` | Hashed value of a Key |

**LMX result type:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash ( apr_redis_t * rc , const apr_uint32_t hash )
```

**Result:** server that controls specified hash

**Call shape [`apr_redis_find_server_hash`](../db.lm2#L16540):**

```lm2
db\redis\apr_util\redis_find_server_hash(input_rc input_hash)
```

<a id="worked-capi_0ea96f1bf90f2e84"></a>
**LMX example · `apr_redis_find_server_hash`**

Save the address returned by `redis_find_server_hash` and check it before accessing the data.

```lm2
@db\redis\apr_util\apr_redis_server_t: address := db\redis\apr_util\redis_find_server_hash(rc hash)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

see: apr_redis_hash

</details>

**C implementation:** [apr_redis.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-158)

Source: [apr_redis.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-159) · [LMX adapter: db.lm2:16531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16531) · [apr_redis.h:166](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-166) · [LMX adapter: db.lm2:16531](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16531)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a13472fb8435ba91"></a>
## `apr_redis_find_server_hash_default`

server selection compatible with the standard Perl Client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `rc` | `@apr_redis_t` | Cache-client server pool from which the key hash selects a server. † |
| `hash` | `const: apr_uint32_t` | Hash of the cache key used to select a server. † |

**LMX result type:** `@apr_redis_server_t`.

```c
APU_DECLARE ( apr_redis_server_t * ) apr_redis_find_server_hash_default ( void * baton , apr_redis_t * rc , const apr_uint32_t hash )
```

**Native result:** `apr_redis_server_t *`.

**Call shape [`apr_redis_find_server_hash_default`](../db.lm2#L16444):**

```lm2
db\redis\apr_util\redis_find_server_hash_default(input_baton input_rc input_hash)
```

**C implementation:** [apr_redis.c:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-169)

Source: [apr_redis.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-169) · [LMX adapter: db.lm2:16433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16433) · [apr_redis.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-172) · [LMX adapter: db.lm2:16433](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16433)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f21095fc223f0872"></a>
## `apr_redis_getp`

Gets a value from the server, allocating the value out of p

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `p` | `@apr_pool_t` | Pool to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@@char` | location of the allocated value |
| `len` | `@apr_size_t` | length of data at baton |
| `flags` | `@apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_getp ( apr_redis_t * rc , apr_pool_t * p , const char * key , char * * baton , apr_size_t * len , apr_uint16_t * flags )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_getp`](../db.lm2#L16675):**

```lm2
db\redis\apr_util\redis_getp(input_rc input_p input_key input_baton input_len input_flags)
```

**C implementation:** [apr_redis.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-938)

Source: [apr_redis.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-251) · [LMX adapter: db.lm2:16659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16659) · [apr_redis.h:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-261) · [LMX adapter: db.lm2:16659](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16659)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b24fb25c54aac5c7"></a>
## `apr_redis_hash`

Creates a crc32 hash used to split keys between servers The crc32 hash is not compatible with old redisd clients.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | The redis client object to use |
| `data` | `const: @char` | Data to be hashed |
| `data_len` | `const: apr_size_t` | Length of the data to use |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash ( apr_redis_t * rc , const char * data , const apr_size_t data_len )
```

**Result:** crc32 hash of data

**Call shape [`apr_redis_hash`](../db.lm2#L16614):**

```lm2
db\redis\apr_util\redis_hash(input_rc input_data input_data_len)
```

**C implementation:** [apr_redis.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-603)

Source: [apr_redis.h:133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-133) · [LMX adapter: db.lm2:16602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16602) · [apr_redis.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-141) · [LMX adapter: db.lm2:16602](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16602)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4505ddcc0ec4daa8"></a>
## `apr_redis_hash_crc32`

Pure CRC32 Hash. Used by some clients.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const: @char` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const: apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_crc32 ( void * baton , const char * data , const apr_size_t data_len )
```

**Native result:** `apr_uint32_t`.

**Call shape [`apr_redis_hash_crc32`](../db.lm2#L16419):**

```lm2
db\redis\apr_util\redis_hash_crc32(input_baton input_data input_data_len)
```

**C implementation:** [apr_redis.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-579)

Source: [apr_redis.h:145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-145) · [LMX adapter: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16408) · [apr_redis.h:148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-148) · [LMX adapter: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_960531d96badc468"></a>
## `apr_redis_hash_default`

hash compatible with the standard Perl Client.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `baton` | `@` | Callback-context slot of the hashing/server-selection interface; the default implementation does not use it. † |
| `data` | `const: @char` | Cache-key bytes supplied to the server-distribution hash function. † |
| `data_len` | `const: apr_size_t` | Length or extent of the data referenced by `data`. † |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_redis_hash_default ( void * baton , const char * data , const apr_size_t data_len )
```

**Native result:** `apr_uint32_t`.

**Call shape [`apr_redis_hash_default`](../db.lm2#L16428):**

```lm2
db\redis\apr_util\redis_hash_default(input_baton input_data input_data_len)
```

**C implementation:** [apr_redis.c:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-593)

Source: [apr_redis.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-152) · [LMX adapter: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16408) · [apr_redis.h:155](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-155) · [LMX adapter: db.lm2:16408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ef8ec22de442f1ba"></a>
## `apr_redis_incr`

Increments a value

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `inc` | `apr_int32_t` | number to increment by |
| `new_value` | `@apr_uint32_t` | new value after incrementing |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_incr ( apr_redis_t * rc , const char * key , apr_int32_t inc , apr_uint32_t * new_value )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_incr`](../db.lm2#L16566):**

```lm2
db\redis\apr_util\redis_incr(input_rc input_key input_inc input_new_value)
```

**C implementation:** [apr_redis.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1397)

Source: [apr_redis.h:328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-328) · [LMX adapter: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16545) · [apr_redis.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-335) · [LMX adapter: db.lm2:16545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16545)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_38172d803dec10d1"></a>
## `apr_redis_info`

Query a server's INFO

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

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_info`](../db.lm2#L16518):**

```lm2
db\redis\apr_util\redis_info(input_rs input_p input_baton)
```

**C implementation:** [apr_redis.c:1159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1159)

Source: [apr_redis.h:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-318) · [LMX adapter: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16508) · [apr_redis.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-324) · [LMX adapter: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6263fa623c9a745"></a>
## `apr_redis_multgetp`

Gets multiple values from the server, allocating the values out of p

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

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_multgetp`](../db.lm2#L16692):**

```lm2
db\redis\apr_util\redis_multgetp(input_rc input_temp_pool input_data_pool input_values)
```

**C implementation:** [apr_redis.c:1409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1409)

Source: [apr_redis.h:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-358) · [LMX adapter: db.lm2:16680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16680) · [apr_redis.h:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-368) · [LMX adapter: db.lm2:16680](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16680)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_11ab2d4c063bdbd4"></a>
## `apr_redis_ping`

Pings the server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rs` | `@apr_redis_server_t` | Server to ping |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_ping ( apr_redis_server_t * rs )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_ping`](../db.lm2#L16735):**

```lm2
db\redis\apr_util\redis_ping(input_rs)
```

**C implementation:** [apr_redis.c:1112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1112)

Source: [apr_redis.h:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-352) · [LMX adapter: db.lm2:16729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16729) · [apr_redis.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-356) · [LMX adapter: db.lm2:16729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16729)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_412f78c8ad3acb3e"></a>
## `apr_redis_server_create`

Creates a new Server Object min, smax, and max are only used when APR_HAS_THREADS

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | Pool to use |
| `host` | `const: @char` | hostname of the server |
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

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_server_create`](../db.lm2#L16488):**

```lm2
db\redis\apr_util\redis_server_create(input_p input_host input_port input_min input_smax input_max input_ttl input_rwto input_ns)
```

<details>
<summary>Details from the library documentation</summary>

see: apr_reslist_create

</details>

**C implementation:** [apr_redis.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-425)

Source: [apr_redis.h:216](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-216) · [LMX adapter: db.lm2:16466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16466) · [apr_redis.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-230) · [LMX adapter: db.lm2:16466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16466)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_80c8ecce28d0e018"></a>
## `apr_redis_set`

Sets a value by key on the server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const: apr_size_t` | length of data at baton |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_set ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint16_t flags )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_set`](../db.lm2#L16633):**

```lm2
db\redis\apr_util\redis_set(input_rc input_key input_baton input_data_size input_flags)
```

**C implementation:** [apr_redis.c:639](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-639)

Source: [apr_redis.h:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-268) · [LMX adapter: db.lm2:16619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16619) · [apr_redis.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-276) · [LMX adapter: db.lm2:16619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0a2ec092cfb05510"></a>
## `apr_redis_setex`

Sets a value by key on the server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rc` | `@apr_redis_t` | client to use |
| `key` | `const: @char` | null terminated string containing the key |
| `baton` | `@char` | data to store on the server |
| `data_size` | `const: apr_size_t` | length of data at baton |
| `timeout` | `apr_uint32_t` | time in seconds for the data to live on the server |
| `flags` | `apr_uint16_t` | any flags set by the client for this key |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_redis_setex ( apr_redis_t * rc , const char * key , char * baton , const apr_size_t data_size , apr_uint32_t timeout , apr_uint16_t flags )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_setex`](../db.lm2#L16654):**

```lm2
db\redis\apr_util\redis_setex(input_rc input_key input_baton input_data_size input_timeout input_flags)
```

**C implementation:** [apr_redis.c:740](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-740)

Source: [apr_redis.h:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-282) · [LMX adapter: db.lm2:16638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16638) · [apr_redis.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-291) · [LMX adapter: db.lm2:16638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16638)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_583fa44a8e49f382"></a>
## `apr_redis_stats`

Query a server for statistics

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

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_stats`](../db.lm2#L16503):**

```lm2
db\redis\apr_util\redis_stats(input_rs input_p input_stats)
```

**C implementation:** [apr_redis.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1520)

Source: [apr_redis.h:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-443) · [LMX adapter: db.lm2:16493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16493) · [apr_redis.h:449](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-449) · [LMX adapter: db.lm2:16493](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16493)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1dba297c8f4325cd"></a>
## `apr_redis_version`

Query a server's version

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

**Native result:** `apr_status_t`.

**Call shape [`apr_redis_version`](../db.lm2#L16526):**

```lm2
db\redis\apr_util\redis_version(input_rs input_p input_baton)
```

**C implementation:** [apr_redis.c:1221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fredis%2Fapr_redis.c&lang=en#line-1221)

Source: [apr_redis.h:308](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-308) · [LMX adapter: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16508) · [apr_redis.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_redis.h&lang=en#line-314) · [LMX adapter: db.lm2:16508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-16508)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7721f189dbafa6bc"></a>
## `apr_reslist_acquire`

Retrieve a resource from the list, creating a new one if necessary. If we have met our maximum number of resources, we will block until one becomes available.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `resource` | `@@` | An address where the pointer to the resource will be stored. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_acquire ( apr_reslist_t * reslist , void * * resource )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_acquire`](../seq.lm2#L1843):**

```lm2
seq\apr_util\reslist_acquire(input_reslist input_resource)
```

**C implementation:** [apr_reslist.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-330)

Source: [apr_reslist.h:110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-110) · [LMX adapter: seq.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1834) · [apr_reslist.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-118) · [LMX adapter: seq.lm2:1834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1834)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d40a2e59ee3ad70"></a>
## `apr_reslist_acquired_count`

Return the number of outstanding resources.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |

**LMX result type:** `apr_uint32_t`.

```c
APU_DECLARE ( apr_uint32_t ) apr_reslist_acquired_count ( apr_reslist_t * reslist )
```

**Native result:** `apr_uint32_t`.

**Call shape [`apr_reslist_acquired_count`](../seq.lm2#L2102):**

```lm2
seq\apr_util\reslist_acquired_count(input_reslist)
```

**C implementation:** [apr_reslist.c:439](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-439)

Source: [apr_reslist.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-138) · [LMX adapter: seq.lm2:2096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2096) · [apr_reslist.h:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-142) · [LMX adapter: seq.lm2:2096](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2096)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c984ed69b916d02"></a>
## `apr_reslist_cleanup_order_set`

Set reslist cleanup order. If APR_RESLIST_CLEANUP_FIRST is used the destructors will be called before child pools of the pool used to create the reslist are destroyed. This allows to explicitly destroy the child pools inside reslist destructors.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `mode` | `apr_uint32_t` | Cleanup order mode  APR_RESLIST_CLEANUP_DEFAULT  default pool cleanup order APR_RESLIST_CLEANUP_FIRST    use pool pre cleanup |

```c
APU_DECLARE ( void ) apr_reslist_cleanup_order_set ( apr_reslist_t * reslist , apr_uint32_t mode )
```

**Native result:** `void`.

**Call shape [`apr_reslist_cleanup_order_set`](../seq.lm2#L1808):**

```lm2
seq\apr_util\reslist_cleanup_order_set(input_reslist input_mode)
```

**C implementation:** [apr_reslist.c:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-470)

Source: [apr_reslist.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-161) · [LMX adapter: seq.lm2:1798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1798) · [apr_reslist.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-174) · [LMX adapter: seq.lm2:1798](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1798)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ae5ebb2e4509d7b5"></a>
## `apr_reslist_create`

Create a new resource list with the following parameters: If APR has been compiled without thread support, hmax will be automatically set to 1 and values of min and smax will be forced to 1 for any non-zero value.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_create`](../seq.lm2#L1904):**

```lm2
seq\apr_util\reslist_create(input_reslist input_min input_smax input_hmax input_ttl input_con input_de input_params input_pool)
```

**C implementation:** [apr_reslist.c:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-255)

Source: [apr_reslist.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-66) · [LMX adapter: seq.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1877) · [apr_reslist.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-89) · [LMX adapter: seq.lm2:1877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1877)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d49dd64f5abbecab"></a>
## `apr_reslist_destroy`

Destroy the given resource list and all resources controlled by this list. FIXME: Should this block until all resources become available, or maybe just destroy all the free ones, or maybe destroy them even though they might be in use by something else? Currently it will abort if there are resources that haven't been released, so there is an assumption that all resources have been released to the list before calling this function.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The reslist to destroy |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_destroy ( apr_reslist_t * reslist )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_destroy`](../seq.lm2#L2085):**

```lm2
seq\apr_util\reslist_destroy(input_reslist)
```

**C implementation:** [apr_reslist.c:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-325)

Source: [apr_reslist.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-97) · [LMX adapter: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076) · [apr_reslist.h:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-108) · [LMX adapter: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6a292ae0fc583572"></a>
## `apr_reslist_invalidate`

Invalidate a resource in the pool - e.g. a database connection that returns a "lost connection" error and can't be restored. Use this instead of apr_reslist_release if the resource is bad.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `resource` | `@` | The resource to invalidate. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_invalidate ( apr_reslist_t * reslist , void * resource )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_invalidate`](../seq.lm2#L1822):**

```lm2
seq\apr_util\reslist_invalidate(input_reslist input_resource)
```

**C implementation:** [apr_reslist.c:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-454)

Source: [apr_reslist.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-144) · [LMX adapter: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813) · [apr_reslist.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-151) · [LMX adapter: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_07e13cec6174dec1"></a>
## `apr_reslist_maintain`

Perform routine maintenance on the resource list. This call may instantiate new resources or expire old resources.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_maintain ( apr_reslist_t * reslist )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_maintain`](../seq.lm2#L2092):**

```lm2
seq\apr_util\reslist_maintain(input_reslist)
```

**C implementation:** [apr_reslist.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-178)

Source: [apr_reslist.h:154](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-154) · [LMX adapter: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076) · [apr_reslist.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-159) · [LMX adapter: seq.lm2:2076](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2076)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c913bd736cb83e6"></a>
## `apr_reslist_release`

Return a resource back to the list of available resources.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `resource` | `@` | The resource to return to the list. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_reslist_release ( apr_reslist_t * reslist , void * resource )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_reslist_release`](../seq.lm2#L1829):**

```lm2
seq\apr_util\reslist_release(input_reslist input_resource)
```

**C implementation:** [apr_reslist.c:414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-414)

Source: [apr_reslist.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-121) · [LMX adapter: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813) · [apr_reslist.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-126) · [LMX adapter: seq.lm2:1813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1813)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5fe60ccf3a413a16"></a>
## `apr_reslist_timeout_set`

Set the timeout the acquire will wait for a free resource when the maximum number of resources is exceeded.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `reslist` | `@apr_reslist_t` | The resource list. |
| `timeout` | `apr_interval_time_t` | Timeout to wait. The zero waits forever. |

```c
APU_DECLARE ( void ) apr_reslist_timeout_set ( apr_reslist_t * reslist , apr_interval_time_t timeout )
```

**Native result:** `void`.

**Call shape [`apr_reslist_timeout_set`](../seq.lm2#L1793):**

```lm2
seq\apr_util\reslist_timeout_set(input_reslist input_timeout)
```

**C implementation:** [apr_reslist.c:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_reslist.c&lang=en#line-433)

Source: [apr_reslist.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-129) · [LMX adapter: seq.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1786) · [apr_reslist.h:135](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_reslist.h&lang=en#line-135) · [LMX adapter: seq.lm2:1786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1786)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1c80865e12352976"></a>
## `apr_rmm_addr_get`

Retrieve the physical address of a relocatable allocation of memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `apr_rmm_off_t` | The memory allocation to free |

**LMX result type:** `@`.

```c
APU_DECLARE ( void * ) apr_rmm_addr_get ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

**Result:** address The address, aligned with APR_ALIGN_DEFAULT.

**Call shape [`apr_rmm_addr_get`](../os.lm2#L4417):**

```lm2
os\memory\apr_util\rmm_addr_get(input_rmm input_entity)
```

<a id="worked-capi_1c80865e12352976"></a>
**LMX example · `apr_rmm_addr_get`**

Save the address returned by `rmm_addr_get` and check it before accessing the data.

```lm2
@: address := os\memory\apr_util\rmm_addr_get(rmm entity)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [apr_rmm.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-434)

Source: [apr_rmm.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-111) · [LMX adapter: os.lm2:4408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4408) · [apr_rmm.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-117) · [LMX adapter: os.lm2:4408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4408)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e3e9a267d77b5f92"></a>
## `apr_rmm_attach`

Attach to a relocatable memory block already managed by the apr_rmm API.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_attach`](../os.lm2#L4502):**

```lm2
os\memory\apr_util\rmm_attach(input_rmm input_lock input_membuf input_cont)
```

**C implementation:** [apr_rmm.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-281)

Source: [apr_rmm.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-66) · [LMX adapter: os.lm2:4490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4490) · [apr_rmm.h:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-73) · [LMX adapter: os.lm2:4490](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4490)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_550e422b805d0719"></a>
## `apr_rmm_calloc`

Allocate memory from the block of relocatable memory and initialize it to zero.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `reqsize` | `apr_size_t` | How much memory to allocate |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_calloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_calloc`](../os.lm2#L4430):**

```lm2
os\memory\apr_util\rmm_calloc(input_rmm input_reqsize)
```

**C implementation:** [apr_rmm.c:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-330)

Source: [apr_rmm.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-97) · [LMX adapter: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4422) · [apr_rmm.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-102) · [LMX adapter: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4422)

**Further reading:** [DevDocs: calloc (related C operation)](https://devdocs.io/c/memory/calloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4eee75ff7cdc2c0b"></a>
## `apr_rmm_destroy`

Destroy a managed memory block.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block to destroy |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_destroy ( apr_rmm_t * rmm )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_destroy`](../os.lm2#L4513):**

```lm2
os\memory\apr_util\rmm_destroy(input_rmm)
```

<a id="worked-capi_4eee75ff7cdc2c0b"></a>
**LMX example · `apr_rmm_destroy`**

Call `rmm_destroy` once and compare the status with the one expected for this case.

```lm2
os\memory\apr_util\apr_status_t: observed := os\memory\apr_util\rmm_destroy(rmm)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [apr_rmm.c:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-248)

Source: [apr_rmm.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-60) · [LMX adapter: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4507) · [apr_rmm.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-64) · [LMX adapter: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4507)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_648e56c36331dad3"></a>
## `apr_rmm_detach`

Detach from the managed block of memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block to detach from |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_detach ( apr_rmm_t * rmm )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_detach`](../os.lm2#L4519):**

```lm2
os\memory\apr_util\rmm_detach(input_rmm)
```

**C implementation:** [apr_rmm.c:301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-301)

Source: [apr_rmm.h:76](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-76) · [LMX adapter: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4507) · [apr_rmm.h:80](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-80) · [LMX adapter: os.lm2:4507](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4507)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36ebf50e001f6120"></a>
## `apr_rmm_free`

Free allocation returned by apr_rmm_malloc or apr_rmm_calloc.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `apr_rmm_off_t` | The memory allocation to free |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_rmm_free ( apr_rmm_t * rmm , apr_rmm_off_t entity )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_free`](../os.lm2#L4404):**

```lm2
os\memory\apr_util\rmm_free(input_rmm input_entity)
```

**C implementation:** [apr_rmm.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-386)

Source: [apr_rmm.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-104) · [LMX adapter: os.lm2:4396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4396) · [apr_rmm.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-109) · [LMX adapter: os.lm2:4396](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4396)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b15de209146a276e"></a>
## `apr_rmm_init`

Initialize a relocatable memory block to be managed by the apr_rmm API. Both @param membuf and @param memsize must be aligned (for instance using APR_ALIGN_DEFAULT).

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

**Native result:** `apr_status_t`.

**Call shape [`apr_rmm_init`](../os.lm2#L4485):**

```lm2
os\memory\apr_util\rmm_init(input_rmm input_lock input_membuf input_memsize input_cont)
```

**C implementation:** [apr_rmm.c:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-213)

Source: [apr_rmm.h:45](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-45) · [LMX adapter: os.lm2:4470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4470) · [apr_rmm.h:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-56) · [LMX adapter: os.lm2:4470](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4470)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_79be1dcd7b38e37c"></a>
## `apr_rmm_malloc`

Allocate memory from the block of relocatable memory.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `reqsize` | `apr_size_t` | How much memory to allocate |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_malloc ( apr_rmm_t * rmm , apr_size_t reqsize )
```

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_malloc`](../os.lm2#L4437):**

```lm2
os\memory\apr_util\rmm_malloc(input_rmm input_reqsize)
```

**C implementation:** [apr_rmm.c:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-307)

Source: [apr_rmm.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-82) · [LMX adapter: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4422) · [apr_rmm.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-87) · [LMX adapter: os.lm2:4422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4422)

**Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c25aa7678e28dd85"></a>
## `apr_rmm_offset_get`

Compute the offset of a relocatable allocation of memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rmm` | `@apr_rmm_t` | The relocatable memory block |
| `entity` | `@` | The physical address to convert to an offset |

**LMX result type:** `apr_rmm_off_t`.

```c
APU_DECLARE ( apr_rmm_off_t ) apr_rmm_offset_get ( apr_rmm_t * rmm , void * entity )
```

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_offset_get`](../os.lm2#L4450):**

```lm2
os\memory\apr_util\rmm_offset_get(input_rmm input_entity)
```

**C implementation:** [apr_rmm.c:441](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-441)

Source: [apr_rmm.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-119) · [LMX adapter: os.lm2:4442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4442) · [apr_rmm.h:124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-124) · [LMX adapter: os.lm2:4442](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eba4e2407d9643f6"></a>
## `apr_rmm_overhead_get`

Compute the required overallocation of memory needed to fit n allocs

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `n` | `int` | The number of alloc/calloc regions desired |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_rmm_overhead_get ( int n )
```

**Native result:** `apr_size_t`.

**Call shape [`apr_rmm_overhead_get`](../os.lm2#L4391):**

```lm2
os\memory\apr_util\rmm_overhead_get(input_n)
```

**C implementation:** [apr_rmm.c:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-451)

Source: [apr_rmm.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-126) · [LMX adapter: os.lm2:4385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4385) · [apr_rmm.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-130) · [LMX adapter: os.lm2:4385](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4385)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d0a88c3024ebeec0"></a>
## `apr_rmm_realloc`

Realloc memory from the block of relocatable memory.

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

**Native result:** `apr_rmm_off_t`.

**Call shape [`apr_rmm_realloc`](../os.lm2#L4465):**

```lm2
os\memory\apr_util\rmm_realloc(input_rmm input_entity input_reqsize)
```

**C implementation:** [apr_rmm.c:354](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_rmm.c&lang=en#line-354)

Source: [apr_rmm.h:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-89) · [LMX adapter: os.lm2:4455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4455) · [apr_rmm.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_rmm.h&lang=en#line-95) · [LMX adapter: os.lm2:4455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-4455)

**Further reading:** [DevDocs: realloc (related C operation)](https://devdocs.io/c/memory/realloc) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b3631c9a235488a1"></a>
## `apr_sdbm_close`

Close an sdbm file previously opened by apr_sdbm_open

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to close |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_close ( apr_sdbm_t * db )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_close`](../db.lm2#L829):**

```lm2
db\apr_util\sdbm_close(input_db)
```

**C implementation:** [sdbm.c:181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-181)

Source: [apr_sdbm.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-90) · [LMX adapter: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823) · [apr_sdbm.h:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-94) · [LMX adapter: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_51e17f8493138e3d"></a>
## `apr_sdbm_delete`

Delete an sdbm record value by key It is not an error to delete a non-existent record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `const: apr_sdbm_datum_t` | The key datum of the record to delete |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_delete ( apr_sdbm_t * db , const apr_sdbm_datum_t key )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_delete`](../db.lm2#L683):**

```lm2
db\apr_util\sdbm_delete(input_db input_key)
```

**C implementation:** [sdbm.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-218)

Source: [apr_sdbm.h:143](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-143) · [LMX adapter: db.lm2:675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-675) · [apr_sdbm.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-149) · [LMX adapter: db.lm2:675](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-675)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_03c75b7017e169b0"></a>
## `apr_sdbm_fetch`

Fetch an sdbm record value by key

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

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_fetch`](../db.lm2#L736):**

```lm2
db\apr_util\sdbm_fetch(input_db input_value input_key)
```

**C implementation:** [sdbm.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-186)

Source: [apr_sdbm.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-119) · [LMX adapter: db.lm2:726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-726) · [apr_sdbm.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-125) · [LMX adapter: db.lm2:726](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-726)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_95d188689366ea65"></a>
## `apr_sdbm_firstkey`

Retrieve the first record key from a dbm The keys returned are not ordered. To traverse the list of keys for an sdbm opened with APR_SHARELOCK, the caller must use apr_sdbm_lock prior to retrieving the first record, and hold the lock until after the last call to apr_sdbm_nextkey.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `@apr_sdbm_datum_t` | The key datum of the first record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_firstkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_firstkey`](../db.lm2#L714):**

```lm2
db\apr_util\sdbm_firstkey(input_db input_key)
```

**C implementation:** [sdbm.c:405](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-405)

Source: [apr_sdbm.h:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-152) · [LMX adapter: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704) · [apr_sdbm.h:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-161) · [LMX adapter: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_1a689573b3ef2860"></a>
## `apr_sdbm_lock`

Lock an sdbm database for concurency of multiple operations Calls to apr_sdbm_lock may be nested. All apr_sdbm functions perform implicit locking. Since an APR_FLOCK_SHARED lock cannot be portably promoted to an APR_FLOCK_EXCLUSIVE lock, apr_sdbm_store and apr_sdbm_delete calls will fail if an APR_FLOCK_SHARED lock is held. The apr_sdbm_lock call requires the database to be opened with the APR_SHARELOCK mode value.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to lock |
| `type` | `int` | The lock type  APR_FLOCK_SHARED APR_FLOCK_EXCLUSIVE |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_lock ( apr_sdbm_t * db , int type )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_lock`](../db.lm2#L699):**

```lm2
db\apr_util\sdbm_lock(input_db input_type)
```

**C implementation:** [sdbm_lock.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-25)

Source: [apr_sdbm.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-96) · [LMX adapter: db.lm2:688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-688) · [apr_sdbm.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-111) · [LMX adapter: db.lm2:688](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-688)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9d0f48b2143b074c"></a>
## `apr_sdbm_nextkey`

Retrieve the next record key from an sdbm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database |
| `key` | `@apr_sdbm_datum_t` | The key datum of the next record |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_nextkey ( apr_sdbm_t * db , apr_sdbm_datum_t * key )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_nextkey`](../db.lm2#L721):**

```lm2
db\apr_util\sdbm_nextkey(input_db input_key)
```

**C implementation:** [sdbm.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-427)

Source: [apr_sdbm.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-163) · [LMX adapter: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704) · [apr_sdbm.h:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-168) · [LMX adapter: db.lm2:704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-704)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6bb49cc1a685f934"></a>
## `apr_sdbm_open`

Open an sdbm database by file name The sdbm name is not a true file name, as sdbm appends suffixes for seperate data and index files.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@@apr_sdbm_t` | The newly opened database |
| `name` | `const: @char` | The sdbm file to open |
| `mode` | `apr_int32_t` | The flag values (APR_READ and APR_BINARY flags are implicit)  APR_WRITE          open for read-write access APR_CREATE         create the sdbm if it does not exist APR_TRUNCATE       empty the contents of the sdbm APR_EXCL           fail for APR_CREATE if the file exists APR_DELONCLOSE     delete the sdbm when closed APR_SHARELOCK      support locking across process/machines |
| `perms` | `apr_fileperms_t` | Permissions to apply to if created |
| `p` | `@apr_pool_t` | The pool to use when creating the sdbm |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_open ( apr_sdbm_t * * db , const char * name , apr_int32_t mode , apr_fileperms_t perms , apr_pool_t * p )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_open`](../db.lm2#L808):**

```lm2
db\apr_util\sdbm_open(input_db input_name input_mode input_perms input_p)
```

**C implementation:** [sdbm.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-171)

Source: [apr_sdbm.h:68](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-68) · [LMX adapter: db.lm2:790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-790) · [apr_sdbm.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-86) · [LMX adapter: db.lm2:790](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-790)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_abf2b51056f12322"></a>
## `apr_sdbm_rdonly`

Returns true if the sdbm database opened for read-only access

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to test |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_sdbm_rdonly ( apr_sdbm_t * db )
```

**Native result:** `int`.

**Call shape [`apr_sdbm_rdonly`](../db.lm2#L845):**

```lm2
db\apr_util\sdbm_rdonly(input_db)
```

**C implementation:** [sdbm.c:577](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-577)

Source: [apr_sdbm.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-170) · [LMX adapter: db.lm2:839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-839) · [apr_sdbm.h:174](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-174) · [LMX adapter: db.lm2:839](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-839)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_eef53e8a725c1929"></a>
## `apr_sdbm_store`

Store an sdbm record value by key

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

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_store`](../db.lm2#L670):**

```lm2
db\apr_util\sdbm_store(input_db input_key input_value input_opt)
```

**C implementation:** [sdbm.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm.c&lang=en#line-244)

Source: [apr_sdbm.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-129) · [LMX adapter: db.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-657) · [apr_sdbm.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-140) · [LMX adapter: db.lm2:657](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-657)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_a72d9ada74410c64"></a>
## `apr_sdbm_unlock`

Release an sdbm lock previously aquired by apr_sdbm_lock

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `db` | `@apr_sdbm_t` | The database to unlock |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_sdbm_unlock ( apr_sdbm_t * db )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_sdbm_unlock`](../db.lm2#L835):**

```lm2
db\apr_util\sdbm_unlock(input_db)
```

**C implementation:** [sdbm_lock.c:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fdbm%2Fsdbm%2Fsdbm_lock.c&lang=en#line-71)

Source: [apr_sdbm.h:113](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-113) · [LMX adapter: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823) · [apr_sdbm.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sdbm.h&lang=en#line-117) · [LMX adapter: db.lm2:823](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-823)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2aaf8354e842b63b"></a>
## `apr_sha1_base64`

Provide a means to SHA1 crypt/encode a plaintext password in a way which makes password file compatible with those commonly use in netscape web and ldap installations.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `clear` | `const: @char` | The plaintext password |
| `len` | `int` | The length of the plaintext password |
| `out` | `@char` | The encrypted/encoded password |

```c
APU_DECLARE ( void ) apr_sha1_base64 ( const char * clear , int len , char * out )
```

**Native result:** `void`.

**Call shape [`apr_sha1_base64`](../hash.lm2#L123):**

```lm2
hash\apr_util\sha1_base64(input_clear input_len input_out)
```

<details>
<summary>Details from the library documentation</summary>

note: SHA1 support is useful for migration purposes, but is less
secure than Apache's password format, since Apache's (MD5)
password format uses a random eight character salt to generate
one of many possible hashes for the same password.  Netscape
uses plain SHA1 without a salt, so the same password
will always generate the same hash, making it easier
to break since the search space is smaller.

</details>

**C implementation:** [apr_sha1.c:348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-348)

Source: [apr_sha1.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-67) · [LMX adapter: hash.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-113) · [apr_sha1.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-82) · [LMX adapter: hash.lm2:113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-113)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b728ed9a844c0ca4"></a>
## `apr_sha1_final`

Finish computing the SHA digest

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `digest` | `@[]uchar` | the output buffer in which to store the digest |
| `context` | `@apr_sha1_ctx_t` | The context to finalize |

```c
APU_DECLARE ( void ) apr_sha1_final ( unsigned char digest [ APR_SHA1_DIGESTSIZE ] , apr_sha1_ctx_t * context )
```

**Native result:** `void`.

**Call shape [`apr_sha1_final`](../hash.lm2#L348):**

```lm2
hash\apr_util\sha1_final(input_digest input_context)
```

**C implementation:** [apr_sha1.c:313](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-313)

Source: [apr_sha1.h:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-109) · [LMX adapter: hash.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-341) · [apr_sha1.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-114) · [LMX adapter: hash.lm2:341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-341)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9c1da02650e06b80"></a>
## `apr_sha1_init`

Initialize the SHA digest

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | The SHA context to initialize |

```c
APU_DECLARE ( void ) apr_sha1_init ( apr_sha1_ctx_t * context )
```

**Native result:** `void`.

**Call shape [`apr_sha1_init`](../hash.lm2#L434):**

```lm2
hash\apr_util\sha1_init(input_context)
```

**C implementation:** [apr_sha1.c:206](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-206)

Source: [apr_sha1.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-84) · [LMX adapter: hash.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-429) · [apr_sha1.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-88) · [LMX adapter: hash.lm2:429](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-429)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2de77e29514fb87"></a>
## `apr_sha1_update`

Update the SHA digest

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | The SHA1 context to update |
| `input` | `const: @char` | The buffer to add to the SHA digest |
| `inputLen` | `uint` | The length of the input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update ( apr_sha1_ctx_t * context , const char * input , unsigned int inputLen )
```

**Native result:** `void`.

**Call shape [`apr_sha1_update`](../hash.lm2#L266):**

```lm2
hash\apr_util\sha1_update(input_context input_input input_inputLen)
```

**C implementation:** [apr_sha1.c:259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-259)

Source: [apr_sha1.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-90) · [LMX adapter: hash.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-257) · [apr_sha1.h:96](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-96) · [LMX adapter: hash.lm2:257](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-257)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f73327a5e4540cbf"></a>
## `apr_sha1_update_binary`

Update the SHA digest with binary data

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `context` | `@apr_sha1_ctx_t` | The SHA1 context to update |
| `input` | `const: @uchar` | The buffer to add to the SHA digest |
| `inputLen` | `uint` | The length of the input buffer |

```c
APU_DECLARE ( void ) apr_sha1_update_binary ( apr_sha1_ctx_t * context , const unsigned char * input , unsigned int inputLen )
```

**Native result:** `void`.

**Call shape [`apr_sha1_update_binary`](../hash.lm2#L280):**

```lm2
hash\apr_util\sha1_update_binary(input_context input_input input_inputLen)
```

**C implementation:** [apr_sha1.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_sha1.c&lang=en#line-220)

Source: [apr_sha1.h:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-99) · [LMX adapter: hash.lm2:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-271) · [apr_sha1.h:105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_sha1.h&lang=en#line-105) · [LMX adapter: hash.lm2:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-271)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f68c5b92d62ea62e"></a>
## `apr_siphash`

Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const: @[]uchar` | The secret key |
| `c` | `uint` | The number of compression rounds |
| `d` | `uint` | The number of finalization rounds |

**LMX result type:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash`](../hash.lm2#L192):**

```lm2
hash\apr_util\siphash(input_src input_len input_key input_c input_d)
```

**C implementation:** [apr_siphash.c:98](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-98)

Source: [apr_siphash.h:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-60) · [LMX adapter: hash.lm2:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-176) · [apr_siphash.h:70](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-70) · [LMX adapter: hash.lm2:176](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-176)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_8188a964af2c756b"></a>
## `apr_siphash24`

Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | The message to hash |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const: @[]uchar` | The secret key |

**LMX result type:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash24 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash24`](../hash.lm2#L161):**

```lm2
hash\apr_util\siphash24(input_src input_len input_key)
```

**C implementation:** [apr_siphash.c:131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-131)

Source: [apr_siphash.h:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-92) · [LMX adapter: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-149) · [apr_siphash.h:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-100) · [LMX adapter: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f7bcfdebf05b8cca"></a>
## `apr_siphash24_auth`

Computes SipHash-2-4, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@[]uchar` | The output buffer (or MAC) |
| `src` | `const: @` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const: @[]uchar` | The secret key |

```c
APU_DECLARE ( void ) apr_siphash24_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash24_auth`](../hash.lm2#L367):**

```lm2
hash\apr_util\siphash24_auth(input_out input_src input_len input_key)
```

**C implementation:** [apr_siphash.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-152)

Source: [apr_siphash.h:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-103) · [LMX adapter: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-353) · [apr_siphash.h:114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-114) · [LMX adapter: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5a5eeb223edae854"></a>
## `apr_siphash48`

Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const: @[]uchar` | The secret key |

**LMX result type:** `apr_uint64_t`.

```c
APU_DECLARE ( apr_uint64_t ) apr_siphash48 ( const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash48`](../hash.lm2#L171):**

```lm2
hash\apr_util\siphash48(input_src input_len input_key)
```

**C implementation:** [apr_siphash.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-161)

Source: [apr_siphash.h:118](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-118) · [LMX adapter: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-149) · [apr_siphash.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-126) · [LMX adapter: hash.lm2:149](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-149)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_806be4195b2a6f08"></a>
## `apr_siphash48_auth`

Computes SipHash-4-8, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@[]uchar` | The output buffer (or MAC) |
| `src` | `const: @` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const: @[]uchar` | The secret key |

```c
APU_DECLARE ( void ) apr_siphash48_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] )
```

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash48_auth`](../hash.lm2#L379):**

```lm2
hash\apr_util\siphash48_auth(input_out input_src input_len input_key)
```

**C implementation:** [apr_siphash.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-188)

Source: [apr_siphash.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-129) · [LMX adapter: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-353) · [apr_siphash.h:140](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-140) · [LMX adapter: hash.lm2:353](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-353)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e9ac09439bcd11b0"></a>
## `apr_siphash_auth`

Computes SipHash-c-d, producing a 64bit (APR_SIPHASH_DSIZE) hash from a message and a 128bit (APR_SIPHASH_KSIZE) secret key, into a possibly unaligned buffer (using the little endian representation as defined by the authors for interoperabilty) usable as a MAC.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@[]uchar` | The output buffer (or MAC) |
| `src` | `const: @` | The message |
| `len` | `apr_size_t` | The length of the message |
| `key` | `const: @[]uchar` | The secret key |
| `c` | `uint` | The number of compression rounds |
| `d` | `uint` | The number of finalization rounds |

```c
APU_DECLARE ( void ) apr_siphash_auth ( unsigned char out [ APR_SIPHASH_DSIZE ] , const void * src , apr_size_t len , const unsigned char key [ APR_SIPHASH_KSIZE ] , unsigned int c , unsigned int d )
```

**Result:** The hash value as a 64bit unsigned integer

**Call shape [`apr_siphash_auth`](../hash.lm2#L402):**

```lm2
hash\apr_util\siphash_auth(input_out input_src input_len input_key input_c input_d)
```

**C implementation:** [apr_siphash.c:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fapr_siphash.c&lang=en#line-121)

Source: [apr_siphash.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-74) · [LMX adapter: hash.lm2:384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-384) · [apr_siphash.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_siphash.h&lang=en#line-87) · [LMX adapter: hash.lm2:384](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-384)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_43bcca599d1a80e1"></a>
## `apr_strmatch`

Search for a precompiled pattern within a string

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pattern` | `const: @apr_strmatch_pattern` | The pattern |
| `s` | `const: @char` | The string in which to search for the pattern |
| `slen` | `apr_size_t` | The length of s (excluding null terminator) |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_strmatch ( const apr_strmatch_pattern * pattern , const char * s , apr_size_t slen )
```

**Result:** A pointer to the first instance of the pattern in s, or
NULL if not found

**Call shape [`apr_strmatch`](../text.lm2#L9018):**

```lm2
text\search\apr_util\strmatch(input_pattern input_s input_slen)
```

<a id="worked-capi_43bcca599d1a80e1"></a>
**LMX example · `apr_strmatch`**

Save the address returned by `strmatch` and check it before accessing the data.

```lm2
const: @char: address := text\search\apr_util\strmatch(pattern s slen)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

Source: [apr_strmatch.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-53) · [LMX adapter: text.lm2:9007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9007) · [apr_strmatch.h:61](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-61) · [LMX adapter: text.lm2:9007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9007)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e7359a2f60634b1"></a>
## `apr_strmatch_precompile`

Precompile a pattern for matching using the Boyer-Moore-Horspool algorithm

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool from which to allocate the pattern |
| `s` | `const: @char` | The pattern string |
| `case_sensitive` | `int` | Whether the matching should be case-sensitive |

**LMX result type:** `const: @apr_strmatch_pattern`.

```c
APU_DECLARE ( const apr_strmatch_pattern * ) apr_strmatch_precompile ( apr_pool_t * p , const char * s , int case_sensitive )
```

**Result:** a pointer to the compiled pattern, or NULL if compilation fails

**Call shape [`apr_strmatch_precompile`](../text.lm2#L9002):**

```lm2
text\search\apr_util\strmatch_precompile(input_p input_s input_case_sensitive)
```

<a id="worked-capi_3e7359a2f60634b1"></a>
**LMX example · `apr_strmatch_precompile`**

Save the address returned by `strmatch_precompile` and check it before accessing the data.

```lm2
const: @text\search\apr_util\apr_strmatch_pattern: address := text\search\apr_util\strmatch_precompile(p s case_sensitive)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [apr_strmatch.c:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fstrmatch%2Fapr_strmatch.c&lang=en#line-82)

Source: [apr_strmatch.h:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-67) · [LMX adapter: text.lm2:8991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8991) · [apr_strmatch.h:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_strmatch.h&lang=en#line-74) · [LMX adapter: text.lm2:8991](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-8991)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_19c7d87691b5cabe"></a>
## `apr_text_append`

Append a piece of text to the end of a list

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `hdr` | `@apr_text_header` | The text header to append to |
| `text` | `const: @char` | The new text to append |

```c
APU_DECLARE ( void ) apr_text_append ( apr_pool_t * p , apr_text_header * hdr , const char * text )
```

**Native result:** `void`.

**Call shape [`apr_text_append`](../document.lm2#L107156):**

```lm2
document\xml\apr_util\text_append(input_p input_hdr input_text)
```

**C implementation:** [apr_xml.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-572)

Source: [apr_xml.h:71](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-71) · [LMX adapter: document.lm2:107147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107147) · [apr_xml.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-77) · [LMX adapter: document.lm2:107147](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107147)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_204596c318ad5316"></a>
## `apr_thread_pool_busy_count`

Get the current number of busy threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_busy_count ( apr_thread_pool_t * me )
```

**Result:** Number of busy threads

**Call shape [`apr_thread_pool_busy_count`](../os.lm2#L10503):**

```lm2
os\thread\apr_util\thread_pool_busy_count(input_me)
```

<a id="worked-capi_204596c318ad5316"></a>
**LMX example · `apr_thread_pool_busy_count`**

Collect the inputs of `thread_pool_busy_count` in one method description.

```lm2
ReadThreadPoolBusyCount:
    @os\thread\apr_util\apr_thread_pool_t: me
    return: os\thread\apr_util\apr_size_t
    run:
        return: os\thread\apr_util\thread_pool_busy_count(me)
```

Calling `run` yields a `apr_size_t` value that another method of the same input type can receive.

**C implementation:** [apr_thread_pool.c:821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-821)

Source: [apr_thread_pool.h:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-165) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:170](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-170) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_bfd9d89b0197d32c"></a>
## `apr_thread_pool_create`

Create a thread pool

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

**Result:** APR_SUCCESS if the thread pool was created successfully. Otherwise,
the error code.

**Call shape [`apr_thread_pool_create`](../os.lm2#L10482):**

```lm2
os\thread\apr_util\thread_pool_create(input_me input_init_threads input_max_threads input_pool)
```

**C implementation:** [apr_thread_pool.c:413](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-413)

Source: [apr_thread_pool.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-66) · [LMX adapter: os.lm2:10467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10467) · [apr_thread_pool.h:77](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-77) · [LMX adapter: os.lm2:10467](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10467)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_88df12da0f7d12c4"></a>
## `apr_thread_pool_destroy`

Destroy the thread pool and stop all the threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | Thread pool containing its worker threads and queued tasks to shut down. † |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_destroy ( apr_thread_pool_t * me )
```

**Result:** APR_SUCCESS if all threads are stopped.

**Call shape [`apr_thread_pool_destroy`](../os.lm2#L10583):**

```lm2
os\thread\apr_util\thread_pool_destroy(input_me)
```

**C implementation:** [apr_thread_pool.c:453](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-453)

Source: [apr_thread_pool.h:82](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-82) · [LMX adapter: os.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10576) · [apr_thread_pool.h:86](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-86) · [LMX adapter: os.lm2:10576](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10576)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7fdc8f58edf28c2f"></a>
## `apr_thread_pool_idle_count`

Get the current number of idle threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_count ( apr_thread_pool_t * me )
```

**Result:** Number of idle threads

**Call shape [`apr_thread_pool_idle_count`](../os.lm2#L10510):**

```lm2
os\thread\apr_util\thread_pool_idle_count(input_me)
```

**C implementation:** [apr_thread_pool.c:826](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-826)

Source: [apr_thread_pool.h:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-172) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-177) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c0124367dbcfa6ba"></a>
## `apr_thread_pool_idle_max_get`

Access function for the maximum number of idle threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_get ( apr_thread_pool_t * me )
```

**Result:** The current maximum number

**Call shape [`apr_thread_pool_idle_max_get`](../os.lm2#L10517):**

```lm2
os\thread\apr_util\thread_pool_idle_max_get(input_me)
```

**C implementation:** [apr_thread_pool.c:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-856)

Source: [apr_thread_pool.h:221](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-221) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-226) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7dbe38e14bd04a33"></a>
## `apr_thread_pool_idle_max_set`

Access function for the maximum number of idle threads. Number of current idle threads will be reduced to the new limit.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `cnt` | `apr_size_t` | The number |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_idle_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

**Result:** The number of threads that were stopped.

**Call shape [`apr_thread_pool_idle_max_set`](../os.lm2#L10361):**

```lm2
os\thread\apr_util\thread_pool_idle_max_set(input_me input_cnt)
```

**C implementation:** [apr_thread_pool.c:930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-930)

Source: [apr_thread_pool.h:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-179) · [LMX adapter: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10351) · [apr_thread_pool.h:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-186) · [LMX adapter: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10351)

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

**Call shape [`apr_thread_pool_idle_wait_get`](../os.lm2#L10492):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_get(input_me)
```

**C implementation:** [apr_thread_pool.c:862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-862)

Source: [apr_thread_pool.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-258) · [LMX adapter: os.lm2:10487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10487) · [apr_thread_pool.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-254) · [LMX adapter: os.lm2:10487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10487)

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

**Call shape [`apr_thread_pool_idle_wait_set`](../os.lm2#L10346):**

```lm2
os\thread\apr_util\thread_pool_idle_wait_set(input_me input_timeout)
```

**C implementation:** [apr_thread_pool.c:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-938)

Source: [apr_thread_pool.h:248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-248) · [LMX adapter: os.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10339) · [apr_thread_pool.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-242) · [LMX adapter: os.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10339) · [apr_thread_pool.h:243](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-243) · [LMX adapter: os.lm2:10339](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10339)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d53e43e5987cda07"></a>
## `apr_thread_pool_push`

Schedule a task to the bottom of the tasks of same priority.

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

**Result:** APR_SUCCESS if the task had been scheduled successfully

**Call shape [`apr_thread_pool_push`](../os.lm2#L10402):**

```lm2
os\thread\apr_util\thread_pool_push(input_me input_func input_param input_priority input_owner)
```

**C implementation:** [apr_thread_pool.c:671](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-671)

Source: [apr_thread_pool.h:88](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-88) · [LMX adapter: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10387) · [apr_thread_pool.h:97](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-97) · [LMX adapter: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10387)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b8f8bbae54ccd615"></a>
## `apr_thread_pool_schedule`

Schedule a task to be run after a delay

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

**Result:** APR_SUCCESS if the task had been scheduled successfully

**Call shape [`apr_thread_pool_schedule`](../os.lm2#L10433):**

```lm2
os\thread\apr_util\thread_pool_schedule(input_me input_func input_param input_time input_owner)
```

**C implementation:** [apr_thread_pool.c:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-680)

Source: [apr_thread_pool.h:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-102) · [LMX adapter: os.lm2:10418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10418) · [apr_thread_pool.h:111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-111) · [LMX adapter: os.lm2:10418](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10418)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_509f92dc1b8e975e"></a>
## `apr_thread_pool_scheduled_tasks_count`

Get the current number of scheduled tasks waiting in the queue

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_scheduled_tasks_count ( apr_thread_pool_t * me )
```

**Result:** Number of scheduled tasks in the queue

**Call shape [`apr_thread_pool_scheduled_tasks_count`](../os.lm2#L10524):**

```lm2
os\thread\apr_util\thread_pool_scheduled_tasks_count(input_me)
```

**C implementation:** [apr_thread_pool.c:811](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-811)

Source: [apr_thread_pool.h:151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-151) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-156) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_5cefbb7a8cf8eed5"></a>
## `apr_thread_pool_task_owner_get`

Get owner of the task currently been executed by the thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `thd` | `@apr_thread_t` | The thread is executing a task |
| `owner` | `@@` | Pointer to receive owner of the task. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_task_owner_get ( apr_thread_t * thd , void * * owner )
```

**Result:** APR_SUCCESS if the owner is retrieved successfully

**Call shape [`apr_thread_pool_task_owner_get`](../os.lm2#L10462):**

```lm2
os\thread\apr_util\thread_pool_task_owner_get(input_thd input_owner)
```

**C implementation:** [apr_thread_pool.c:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-995)

Source: [apr_thread_pool.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-283) · [LMX adapter: os.lm2:10453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10453) · [apr_thread_pool.h:289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-289) · [LMX adapter: os.lm2:10453](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10453)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_35a5859698f17857"></a>
## `apr_thread_pool_tasks_cancel`

Cancel tasks submitted by the owner. If there is any task from the owner that is currently running, the function will spin until the task finished.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `owner` | `@` | Owner of the task |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_thread_pool_tasks_cancel ( apr_thread_pool_t * me , void * owner )
```

**Result:** APR_SUCCESS if the task has been cancelled successfully

**Call shape [`apr_thread_pool_tasks_cancel`](../os.lm2#L10448):**

```lm2
os\thread\apr_util\thread_pool_tasks_cancel(input_me input_owner)
```

<details>
<summary>Details from the library documentation</summary>

note: The task function should not be calling cancel, otherwise the function
may get stuck forever. The function assert if it detect such a case.

</details>

**C implementation:** [apr_thread_pool.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-784)

Source: [apr_thread_pool.h:132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-132) · [LMX adapter: os.lm2:10438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10438) · [apr_thread_pool.h:141](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-141) · [LMX adapter: os.lm2:10438](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10438)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_f2c3ffecdf6cda05"></a>
## `apr_thread_pool_tasks_count`

Get the current number of tasks waiting in the queue

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_tasks_count ( apr_thread_pool_t * me )
```

**Result:** Number of tasks in the queue

**Call shape [`apr_thread_pool_tasks_count`](../os.lm2#L10531):**

```lm2
os\thread\apr_util\thread_pool_tasks_count(input_me)
```

**C implementation:** [apr_thread_pool.c:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-805)

Source: [apr_thread_pool.h:144](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-144) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-149) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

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

**Call shape [`apr_thread_pool_tasks_high_count`](../os.lm2#L10536):**

```lm2
os\thread\apr_util\thread_pool_tasks_high_count(input_me)
```

**C implementation:** [apr_thread_pool.c:838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-838)

Source: [apr_thread_pool.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-203) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-199) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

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

**Call shape [`apr_thread_pool_tasks_run_count`](../os.lm2#L10541):**

```lm2
os\thread\apr_util\thread_pool_tasks_run_count(input_me)
```

**C implementation:** [apr_thread_pool.c:832](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-832)

Source: [apr_thread_pool.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-195) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-191) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e23172f7a633e45b"></a>
## `apr_thread_pool_thread_max_get`

Access function for the maximum number of threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_get ( apr_thread_pool_t * me )
```

**Result:** The current maximum number

**Call shape [`apr_thread_pool_thread_max_get`](../os.lm2#L10548):**

```lm2
os\thread\apr_util\thread_pool_thread_max_get(input_me)
```

**C implementation:** [apr_thread_pool.c:949](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-949)

Source: [apr_thread_pool.h:260](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-260) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-265) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d3832a4be273cb2"></a>
## `apr_thread_pool_thread_max_set`

Access function for the maximum number of threads.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `cnt` | `apr_size_t` | Number of threads |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_thread_max_set ( apr_thread_pool_t * me , apr_size_t cnt )
```

**Result:** The original maximum number of threads

**Call shape [`apr_thread_pool_thread_max_set`](../os.lm2#L10369):**

```lm2
os\thread\apr_util\thread_pool_thread_max_set(input_me input_cnt)
```

**C implementation:** [apr_thread_pool.c:958](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-958)

Source: [apr_thread_pool.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-228) · [LMX adapter: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10351) · [apr_thread_pool.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-234) · [LMX adapter: os.lm2:10351](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10351)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d8f0aadb4c652ec3"></a>
## `apr_thread_pool_threads_count`

Get the current number of threads

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threads_count ( apr_thread_pool_t * me )
```

**Result:** Total number of threads

**Call shape [`apr_thread_pool_threads_count`](../os.lm2#L10555):**

```lm2
os\thread\apr_util\thread_pool_threads_count(input_me)
```

**C implementation:** [apr_thread_pool.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-816)

Source: [apr_thread_pool.h:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-158) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-163) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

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

**Call shape [`apr_thread_pool_threads_high_count`](../os.lm2#L10560):**

```lm2
os\thread\apr_util\thread_pool_threads_high_count(input_me)
```

**C implementation:** [apr_thread_pool.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-844)

Source: [apr_thread_pool.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-211) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-207) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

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

**Call shape [`apr_thread_pool_threads_idle_timeout_count`](../os.lm2#L10565):**

```lm2
os\thread\apr_util\thread_pool_threads_idle_timeout_count(input_me)
```

**C implementation:** [apr_thread_pool.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-850)

Source: [apr_thread_pool.h:219](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-219) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-215) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_63c46f447c13c4e3"></a>
## `apr_thread_pool_threshold_get`

Access function for the threshold of tasks in queue to trigger a new thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_get ( apr_thread_pool_t * me )
```

**Result:** The current threshold

**Call shape [`apr_thread_pool_threshold_get`](../os.lm2#L10572):**

```lm2
os\thread\apr_util\thread_pool_threshold_get(input_me)
```

**C implementation:** [apr_thread_pool.c:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-980)

Source: [apr_thread_pool.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-276) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496) · [apr_thread_pool.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-281) · [LMX adapter: os.lm2:10496](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10496)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0b4b73150f470152"></a>
## `apr_thread_pool_threshold_set`

Access function for the threshold of tasks in queue to trigger a new thread.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `me` | `@apr_thread_pool_t` | The thread pool |
| `val` | `apr_size_t` | Queued-task threshold above which the pool may create an additional worker thread. † |

**LMX result type:** `apr_size_t`.

```c
APU_DECLARE ( apr_size_t ) apr_thread_pool_threshold_set ( apr_thread_pool_t * me , apr_size_t val )
```

**Result:** The original threshold

**Call shape [`apr_thread_pool_threshold_set`](../os.lm2#L10382):**

```lm2
os\thread\apr_util\thread_pool_threshold_set(input_me input_val)
```

**C implementation:** [apr_thread_pool.c:985](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-985)

Source: [apr_thread_pool.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-267) · [LMX adapter: os.lm2:10373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10373) · [apr_thread_pool.h:273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-273) · [LMX adapter: os.lm2:10373](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10373)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9af599ef291c5f7b"></a>
## `apr_thread_pool_top`

Schedule a task to the top of the tasks of same priority.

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

**Result:** APR_SUCCESS if the task had been scheduled successfully

**Call shape [`apr_thread_pool_top`](../os.lm2#L10413):**

```lm2
os\thread\apr_util\thread_pool_top(input_me input_func input_param input_priority input_owner)
```

**C implementation:** [apr_thread_pool.c:689](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapr_thread_pool.c&lang=en#line-689)

Source: [apr_thread_pool.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-117) · [LMX adapter: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10387) · [apr_thread_pool.h:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_thread_pool.h&lang=en#line-126) · [LMX adapter: os.lm2:10387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-10387)

**Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Thread (computing)](https://en.wikipedia.org/wiki/Thread_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3e5d83a8f4dbb99d"></a>
## `apr_uri_parse`

Parse a given URI, fill in all supplied fields of a apr_uri_t structure. This eliminates the necessity of extracting host, port, path, query info repeatedly in the modules.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `uri` | `const: @char` | The uri to parse |
| `uptr` | `@apr_uri_t` | The apr_uri_t to fill out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse ( apr_pool_t * p , const char * uri , apr_uri_t * uptr )
```

**Result:** APR_SUCCESS for success or error code

**Call shape [`apr_uri_parse`](../net.lm2#L1065):**

```lm2
net\apr_util\uri_parse(input_p input_uri input_uptr)
```

**C implementation:** [apr_uri.c:722](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-722)

Source: [apr_uri.h:150](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-150) · [LMX adapter: net.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1053) · [apr_uri.h:159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-159) · [LMX adapter: net.lm2:1053](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1053)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

<a id="scenario-more_systems_apu_uri_components"></a>
**Build a public URL from parsed components**

Parse a URL containing a user name, port and query. apr_uri_unparse selects which components to include in a new string.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/platform_extra_apr_util.lm2"

MoreSystemsApuUriComponents:
    return: int
    run:
        Standard\assert(os\apr\initialize() = AprUtilNative\APR_SUCCESS())
        @os\memory\apr\apr_pool_t: pool := 0
        Standard\assert(os\memory\apr\pool_create_ex(@pool 0 0 0) = AprUtilNative\APR_SUCCESS())
        net\apr_util\apr_uri_t: parts
        Standard\assert(net\apr_util\uri_parse(pool "https://user@example.test:8443/a?x=1" @parts) = AprUtilNative\APR_SUCCESS())
        Standard\assert(Standard\strcmp(parts\hostname "example.test") = 0 && parts\port = 8443)
        Standard\assert(Standard\strcmp(parts\path "/a") = 0 && Standard\strcmp(parts\query "x=1") = 0)
        @char: publicUrl := net\apr_util\uri_unparse(pool @parts AprUtilNative\APR_URI_UNP_OMITUSERINFO() | AprUtilNative\APR_URI_UNP_OMITQUERY())
        Standard\assert(publicUrl != 0 && Standard\strcmp(publicUrl "https://example.test:8443/a") = 0)
        os\memory\apr\pool_destroy(pool)
        os\apr\terminate()
        Standard\puts("public URL = https://example.test:8443/a")
        return: 0
```

The new URL https://example.test:8443/a preserves the host, port and path while omitting user information and the query. All strings live until the pool is destroyed.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_apu_uri_components.lm3&lang=en&ref=main#line-1)


<a id="method-capi_91c7f4fd77a10eaf"></a>
## `apr_uri_parse_hostinfo`

Special case for CONNECT parsing: it comes with the hostinfo part only

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `hostinfo` | `const: @char` | The hostinfo string to parse |
| `uptr` | `@apr_uri_t` | The apr_uri_t to fill out |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uri_parse_hostinfo ( apr_pool_t * p , const char * hostinfo , apr_uri_t * uptr )
```

**Result:** APR_SUCCESS for success or error code

**Call shape [`apr_uri_parse_hostinfo`](../net.lm2#L1049):**

```lm2
net\apr_util\uri_parse_hostinfo(input_p input_hostinfo input_uptr)
```

**C implementation:** [apr_uri.c:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-916)

Source: [apr_uri.h:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-162) · [LMX adapter: net.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1038) · [apr_uri.h:169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-169) · [LMX adapter: net.lm2:1038](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1038)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_83d297b6a90ebddd"></a>
## `apr_uri_port_of_scheme`

Return the default port for a given scheme. The schemes recognized are http, ftp, https, gopher, wais, nntp, snews, and prospero

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `scheme_str` | `const: @char` | The string that contains the current scheme |

**LMX result type:** `apr_port_t`.

```c
APU_DECLARE ( apr_port_t ) apr_uri_port_of_scheme ( const char * scheme_str )
```

**Result:** The default port for this scheme

**Call shape [`apr_uri_port_of_scheme`](../net.lm2#L1033):**

```lm2
net\apr_util\uri_port_of_scheme(input_scheme_str)
```

<a id="worked-capi_83d297b6a90ebddd"></a>
**LMX example · `apr_uri_port_of_scheme`**

Collect the inputs of `uri_port_of_scheme` in one method description.

```lm2
ReadUriPortOfScheme:
    const: @char: scheme_str
    return: net\apr_util\apr_port_t
    run:
        return: net\apr_util\uri_port_of_scheme(scheme_str)
```

Calling `run` yields a `apr_port_t` value that another method of the same input type can receive.

**C implementation:** [apr_uri.c:73](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-73)

Source: [apr_uri.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-121) · [LMX adapter: net.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1025) · [apr_uri.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-127) · [LMX adapter: net.lm2:1025](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1025)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_264d6a2fe0d67480"></a>
## `apr_uri_unparse`

Unparse a apr_uri_t structure to an URI string. Optionally suppress the password for security reasons.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `uptr` | `const: @apr_uri_t` | All of the parts of the uri |
| `flags` | `uint` | How to unparse the uri.  One of:  APR_URI_UNP_OMITSITEPART        Suppress "scheme://user\@site:port" APR_URI_UNP_OMITUSER            Just omit user APR_URI_UNP_OMITPASSWORD        Just omit password APR_URI_UNP_OMITUSERINFO        Omit "user:password\@" part APR_URI_UNP_REVEALPASSWORD      Show plain text password (default: show XXXXXXXX) APR_URI_UNP_OMITPATHINFO        Show "scheme://user\@site:port" only APR_URI_UNP_OMITQUERY           Omit "?queryarg" or "#fragment" |

**LMX result type:** `@char`.

```c
APU_DECLARE ( char * ) apr_uri_unparse ( apr_pool_t * p , const apr_uri_t * uptr , unsigned flags )
```

**Result:** The uri as a string

**Call shape [`apr_uri_unparse`](../net.lm2#L1085):**

```lm2
net\apr_util\uri_unparse(input_p input_uptr input_flags)
```

**C implementation:** [apr_uri.c:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Furi%2Fapr_uri.c&lang=en#line-90)

Source: [apr_uri.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-129) · [LMX adapter: net.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1070) · [apr_uri.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uri.h&lang=en#line-146) · [LMX adapter: net.lm2:1070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-1070)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_fbe994e41d96a8ff"></a>
## `apr_uuid_format`

Format a UUID into a string, following the standard format

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@char` | The buffer to place the formatted UUID string into. It must be at least APR_UUID_FORMATTED_LENGTH + 1 bytes long to hold the formatted UUID and a null terminator |
| `uuid` | `const: @apr_uuid_t` | The UUID to format |

```c
APU_DECLARE ( void ) apr_uuid_format ( char * buffer , const apr_uuid_t * uuid )
```

**Native result:** `void`.

**Call shape [`apr_uuid_format`](../random.lm2#L251):**

```lm2
random\apr_util\uuid_format(input_buffer input_uuid)
```

**C implementation:** [uuid.c:25](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-25)

Source: [apr_uuid.h:55](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-55) · [LMX adapter: random.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-243) · [apr_uuid.h:62](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-62) · [LMX adapter: random.lm2:243](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-243)

**Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_87c7ce6e046291dd"></a>
## `apr_uuid_get`

Generate and return a (new) UUID

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uuid` | `@apr_uuid_t` | The resulting UUID |

```c
APU_DECLARE ( void ) apr_uuid_get ( apr_uuid_t * uuid )
```

**Native result:** `void`.

**Call shape [`apr_uuid_get`](../random.lm2#L261):**

```lm2
random\apr_util\uuid_get(input_uuid)
```

**C implementation:** [getuuid.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fgetuuid.c&lang=en#line-175)

Source: [apr_uuid.h:49](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-49) · [LMX adapter: random.lm2:256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-256) · [apr_uuid.h:53](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-53) · [LMX adapter: random.lm2:256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-256)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_34b97f96923644e7"></a>
## `apr_uuid_parse`

Parse a standard-format string into a UUID

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uuid` | `@apr_uuid_t` | The resulting UUID |
| `uuid_str` | `const: @char` | The formatted UUID |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_uuid_parse ( apr_uuid_t * uuid , const char * uuid_str )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_uuid_parse`](../random.lm2#L238):**

```lm2
random\apr_util\uuid_parse(input_uuid input_uuid_str)
```

**C implementation:** [uuid.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fcrypto%2Fuuid.c&lang=en#line-94)

Source: [apr_uuid.h:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-64) · [LMX adapter: random.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-230) · [apr_uuid.h:69](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_uuid.h&lang=en#line-69) · [LMX adapter: random.lm2:230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Frandom.lm2&lang=en#line-230)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9754210f03d3130e"></a>
## `apr_xlate_close`

Close a codepage translation handle.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The codepage translation handle to close |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_close ( apr_xlate_t * convset )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_close`](../text.lm2#L9689):**

```lm2
text\unicode\apr_util\xlate_close(input_convset)
```

<details>
<summary>Details from the library documentation</summary>

Return APR_ENOTIMPL if charset transcoding is not available
in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).

</details>

**C implementation — source variants:** [xlate.c:420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-420) · [xlate.c:455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-455)

Source: [apr_xlate.h:149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-149) · [LMX adapter: text.lm2:9683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9683) · [apr_xlate.h:156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-156) · [LMX adapter: text.lm2:9683](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9683)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_da7b3914d672e787"></a>
## `apr_xlate_conv_buffer`

Convert a buffer of text from one codepage to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `inbuf` | `const: @char` | The address of the source buffer |
| `inbytes_left` | `@apr_size_t` | Input: the amount of input data to be translated Output: the amount of input data not yet translated |
| `outbuf` | `@char` | The address of the destination buffer |
| `outbytes_left` | `@apr_size_t` | Input: the size of the output buffer Output: the amount of the output buffer not yet used |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_conv_buffer ( apr_xlate_t * convset , const char * inbuf , apr_size_t * inbytes_left , char * outbuf , apr_size_t * outbytes_left )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_conv_buffer`](../text.lm2#L9635):**

```lm2
text\unicode\apr_util\xlate_conv_buffer(input_convset input_inbuf input_inbytes_left input_outbuf input_outbytes_left)
```

<details>
<summary>Details from the library documentation</summary>

Returns APR_ENOTIMPL if charset transcoding is not available
in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).
Returns APR_INCOMPLETE if the input buffer ends in an incomplete
multi-byte character.

To correctly terminate the output buffer for some multi-byte
character set encodings, a final call must be made to this function
after the complete input string has been converted, passing
the inbuf and inbytes_left parameters as NULL.  (Note that this
mode only works from version 1.1.0 onwards)

</details>

**C implementation — source variants:** [xlate.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-283) · [xlate.c:446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-446)

Source: [apr_xlate.h:95](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-95) · [LMX adapter: text.lm2:9619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9619) · [apr_xlate.h:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-117) · [LMX adapter: text.lm2:9619](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9619)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6b72ba506e5089df"></a>
## `apr_xlate_conv_byte`

Convert a single-byte character from one charset to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `inchar` | `uchar` | The single-byte character to convert. |

**LMX result type:** `apr_int32_t`.

```c
APU_DECLARE ( apr_int32_t ) apr_xlate_conv_byte ( apr_xlate_t * convset , unsigned char inchar )
```

**Native result:** `apr_int32_t`.

**Call shape [`apr_xlate_conv_byte`](../text.lm2#L9661):**

```lm2
text\unicode\apr_util\xlate_conv_byte(input_convset input_inchar)
```

<details>
<summary>Details from the library documentation</summary>

warning: This only works when converting between single-byte character sets.
-1 will be returned if the conversion can't be performed.

</details>

**C implementation — source variants:** [xlate.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-409) · [xlate.c:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-440)

Source: [apr_xlate.h:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-138) · [LMX adapter: text.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9653) · [apr_xlate.h:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-146) · [LMX adapter: text.lm2:9653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9653)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_9932eefd88a9c5ec"></a>
## `apr_xlate_conv_char`

The purpose of apr_xlate_conv_char is to translate one character at a time. This needs to be written carefully so that it works with double-byte character sets.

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

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_conv_char`](../text.lm2#L9614):**

```lm2
text\unicode\apr_util\xlate_conv_char(input_convset input_inchar input_outchar)
```

Source: [apr_xlate.h:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-125) · [LMX adapter: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9603) · [apr_xlate.h:134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-134) · [LMX adapter: text.lm2:9603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9603)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3adafe90012d66e6"></a>
## `apr_xlate_open`

Set up for converting text from one charset to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@@apr_xlate_t` | The handle to be filled in by this function |
| `topage` | `const: @char` | The name of the target charset |
| `frompage` | `const: @char` | The name of the source charset |
| `pool` | `@apr_pool_t` | The pool to use |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_open ( apr_xlate_t * * convset , const char * topage , const char * frompage , apr_pool_t * pool )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_open`](../text.lm2#L9678):**

```lm2
text\unicode\apr_util\xlate_open(input_convset input_topage input_frompage input_pool)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation — source variants:** [xlate.c:198](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-198) · [xlate.c:427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-427)

Source: [apr_xlate.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-41) · [LMX adapter: text.lm2:9666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9666) · [apr_xlate.h:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-66) · [LMX adapter: text.lm2:9666](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9666)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_26558b64b2b7c8b6"></a>
## `apr_xlate_sb_get`

Find out whether or not the specified conversion is single-byte-only.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `convset` | `@apr_xlate_t` | The handle allocated by apr_xlate_open, specifying the parameters of conversion |
| `onoff` | `@int` | Output: whether or not the conversion is single-byte-only |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xlate_sb_get ( apr_xlate_t * convset , int * onoff )
```

**Native result:** `apr_status_t`.

**Call shape [`apr_xlate_sb_get`](../text.lm2#L9648):**

```lm2
text\unicode\apr_util\xlate_sb_get(input_convset input_onoff)
```

<details>
<summary>Details from the library documentation</summary>

Return APR_ENOTIMPL if charset transcoding is not available
in this instance of apr-util (i.e., APR_HAS_XLATE is undefined).

</details>

**C implementation — source variants:** [xlate.c:277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-277) · [xlate.c:435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxlate%2Fxlate.c&lang=en#line-435)

Source: [apr_xlate.h:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-84) · [LMX adapter: text.lm2:9640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9640) · [apr_xlate.h:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xlate.h&lang=en#line-93) · [LMX adapter: text.lm2:9640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ftext.lm2&lang=en#line-9640)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e46d889bb6962659"></a>
## `apr_xml_empty_elem`

empty XML element

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `elem` | `const: @apr_xml_elem` | The XML element to empty |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_xml_empty_elem ( apr_pool_t * p , const apr_xml_elem * elem )
```

**Result:** the string that was stored in the XML element

**Call shape [`apr_xml_empty_elem`](../document.lm2#L107198):**

```lm2
document\xml\apr_util\xml_empty_elem(input_p input_elem)
```

**C implementation:** [apr_xml.c:976](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-976)

Source: [apr_xml.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-298) · [LMX adapter: document.lm2:107189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107189) · [apr_xml.h:304](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-304) · [LMX adapter: document.lm2:107189](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107189)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_6d7106be78076d98"></a>
## `apr_xml_insert_uri`

return the URI's (existing) index, or insert it and return a new index

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `uri_array` | `@apr_array_header_t` | array to insert into |
| `uri` | `const: @char` | The uri to insert |

**LMX result type:** `int`.

```c
APU_DECLARE ( int ) apr_xml_insert_uri ( apr_array_header_t * uri_array , const char * uri )
```

**Result:** int The uri's index

**Call shape [`apr_xml_insert_uri`](../document.lm2#L107126):**

```lm2
document\xml\apr_util\xml_insert_uri(input_uri_array input_uri)
```

**C implementation:** [apr_xml.c:991](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-991)

Source: [apr_xml.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-329) · [LMX adapter: document.lm2:107117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107117) · [apr_xml.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-335) · [LMX adapter: document.lm2:107117](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107117)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_36e7bcad6e0d9fe8"></a>
## `apr_xml_parse_file`

Parse a File, producing a xml_doc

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

**Result:** Any errors found during parsing.

**Call shape [`apr_xml_parse_file`](../document.lm2#L107243):**

```lm2
document\xml\apr_util\xml_parse_file(input_p input_parser input_ppdoc input_xmlfd input_buffer_length)
```

**C implementation:** [apr_xml.c:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-534)

Source: [apr_xml.h:217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-217) · [LMX adapter: document.lm2:107227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107227) · [apr_xml.h:227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-227) · [LMX adapter: document.lm2:107227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107227)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_b6e55c2f95b75803"></a>
## `apr_xml_parser_convert_doc`

Convert parsed tree in EBCDIC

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

**Result:** Any errors found during conversion.

**Call shape [`apr_xml_parser_convert_doc`](../document.lm2#L107172):**

```lm2
document\xml\apr_util\xml_parser_convert_doc(input_p input_pdoc input_convset)
```

**C implementation:** [apr_xml.c:1067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-1067)

Source: [apr_xml.h:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-342) · [LMX adapter: document.lm2:107161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107161) · [apr_xml.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-349) · [LMX adapter: document.lm2:107161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3692513054f2805c"></a>
## `apr_xml_parser_create`

Create an XML parser

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | The pool for allocating the parser and the parse results. |

**LMX result type:** `@apr_xml_parser`.

```c
APU_DECLARE ( apr_xml_parser * ) apr_xml_parser_create ( apr_pool_t * pool )
```

**Result:** The new parser.

**Call shape [`apr_xml_parser_create`](../document.lm2#L107302):**

```lm2
document\xml\apr_util\xml_parser_create(input_pool)
```

**C implementation:** [apr_xml.c:403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-403)

Source: [apr_xml.h:210](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-210) · [LMX adapter: document.lm2:107295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107295) · [apr_xml.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-215) · [LMX adapter: document.lm2:107295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107295)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_3281e187ff1818ce"></a>
## `apr_xml_parser_done`

Terminate the parsing and return the result Use apr_xml_parser_geterror() to get more error information.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@apr_xml_parser` | The XML parser for parsing this data. |
| `pdoc` | `@@apr_xml_doc` | The resulting parse information. May be NULL to simply terminate the parsing without fetching the info. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_done ( apr_xml_parser * parser , apr_xml_doc * * pdoc )
```

**Result:** Any errors found during the final stage of parsing.

**Call shape [`apr_xml_parser_done`](../document.lm2#L107290):**

```lm2
document\xml\apr_util\xml_parser_done(input_parser input_pdoc)
```

**C implementation:** [apr_xml.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-471)

Source: [apr_xml.h:246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-246) · [LMX adapter: document.lm2:107280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107280) · [apr_xml.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-254) · [LMX adapter: document.lm2:107280](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107280)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_df4075d3db8503a9"></a>
## `apr_xml_parser_feed`

Feed input into the parser Use apr_xml_parser_geterror() to get more error information.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `parser` | `@apr_xml_parser` | The XML parser for parsing this data. |
| `data` | `const: @char` | The data to parse. |
| `len` | `apr_size_t` | The length of the data. |

**LMX result type:** `apr_status_t`.

```c
APU_DECLARE ( apr_status_t ) apr_xml_parser_feed ( apr_xml_parser * parser , const char * data , apr_size_t len )
```

**Result:** Any errors found during parsing.

**Call shape [`apr_xml_parser_feed`](../document.lm2#L107259):**

```lm2
document\xml\apr_util\xml_parser_feed(input_parser input_data input_len)
```

**C implementation:** [apr_xml.c:464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-464)

Source: [apr_xml.h:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-234) · [LMX adapter: document.lm2:107248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107248) · [apr_xml.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-242) · [LMX adapter: document.lm2:107248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107248)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_d2bcfb720127f5a8"></a>
## `apr_xml_parser_geterror`

Fetch additional error information from the parser.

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

**Result:** The error buffer

**Call shape [`apr_xml_parser_geterror`](../document.lm2#L107275):**

```lm2
document\xml\apr_util\xml_parser_geterror(input_parser input_errbuf input_errbufsize)
```

**C implementation:** [apr_xml.c:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-487)

Source: [apr_xml.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-257) · [LMX adapter: document.lm2:107264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107264) · [apr_xml.h:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-264) · [LMX adapter: document.lm2:107264](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107264)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_c30dc69229a2cc40"></a>
## `apr_xml_quote_elem`

Quote an XML element

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `elem` | `@apr_xml_elem` | The element to quote |

```c
APU_DECLARE ( void ) apr_xml_quote_elem ( apr_pool_t * p , apr_xml_elem * elem )
```

**Native result:** `void`.

**Call shape [`apr_xml_quote_elem`](../document.lm2#L107184):**

```lm2
document\xml\apr_util\xml_quote_elem(input_p input_elem)
```

**C implementation:** [apr_xml.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-925)

Source: [apr_xml.h:320](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-320) · [LMX adapter: document.lm2:107177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107177) · [apr_xml.h:325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-325) · [LMX adapter: document.lm2:107177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107177)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_029c5d43f01e7863"></a>
## `apr_xml_quote_string`

quote an XML string Replace '\<', '\>', and '\&' with '\<', '\>', and '\&'.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `s` | `const: @char` | The string to quote |
| `quotes` | `int` | If quotes is true, then replace '"' with '\"'. |

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apr_xml_quote_string ( apr_pool_t * p , const char * s , int quotes )
```

**Result:** The quoted string

**Call shape [`apr_xml_quote_string`](../document.lm2#L107142):**

```lm2
document\xml\apr_util\xml_quote_string(input_p input_s input_quotes)
```

<details>
<summary>Details from the library documentation</summary>

note: If the string does not contain special characters, it is not
duplicated into the pool and the original string is returned.

</details>

**C implementation:** [apr_xml.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-606)

Source: [apr_xml.h:307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-307) · [LMX adapter: document.lm2:107131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107131) · [apr_xml.h:317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-317) · [LMX adapter: document.lm2:107131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107131)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_0c835d7d0cd1f2cf"></a>
## `apr_xml_to_text`

Converts an XML element tree to flat text

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `@apr_pool_t` | The pool to allocate out of |
| `elem` | `const: @apr_xml_elem` | The XML element to convert |
| `style` | `int` | How to covert the XML.  One of:  APR_XML_X2T_FULL                start tag, contents, end tag APR_XML_X2T_INNER               contents only APR_XML_X2T_LANG_INNER          xml:lang + inner contents APR_XML_X2T_FULL_NS_LANG        FULL + ns defns + xml:lang APR_XML_X2T_PARSED              original prefixes |
| `namespaces` | `@apr_array_header_t` | The namespace of the current XML element |
| `ns_map` | `@int` | Namespace mapping |
| `pbuf` | `const: @@char` | Buffer to put the converted text into |
| `psize` | `@apr_size_t` | Size of the converted text |

```c
APU_DECLARE ( void ) apr_xml_to_text ( apr_pool_t * p , const apr_xml_elem * elem , int style , apr_array_header_t * namespaces , int * ns_map , const char * * pbuf , apr_size_t * psize )
```

**Native result:** `void`.

**Call shape [`apr_xml_to_text`](../document.lm2#L107222):**

```lm2
document\xml\apr_util\xml_to_text(input_p input_elem input_style input_namespaces input_ns_map input_pbuf input_psize)
```

**C implementation:** [apr_xml.c:959](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fxml%2Fapr_xml.c&lang=en#line-959)

Source: [apr_xml.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-269) · [LMX adapter: document.lm2:107203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107203) · [apr_xml.h:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_xml.h&lang=en#line-286) · [LMX adapter: document.lm2:107203](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdocument.lm2&lang=en#line-107203)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: XML](https://en.wikipedia.org/wiki/XML) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_e32c57226c3109ba"></a>
## `apu_version`

Return APR-util's version information information in a numeric form.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pvsn` | `@apr_version_t` | Pointer to a version structure for returning the version information. |

```c
APU_DECLARE ( void ) apu_version ( apr_version_t * pvsn )
```

**Native result:** `void`.

**Call shape [`apu_version`](../os.lm2#L1976):**

```lm2
os\apr_util\apu_version(input_pvsn)
```

**C implementation:** [apu_version.c:22](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=en#line-22)

Source: [apu_version.h:121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-121) · [LMX adapter: os.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1971) · [apu_version.h:127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-127) · [LMX adapter: os.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1971)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_ba740464e3b6fd1d"></a>
## `apu_version_string`

Return APU's version information as a string.

### Arguments

No arguments.

**LMX result type:** `const: @char`.

```c
APU_DECLARE ( const char * ) apu_version_string ( void )
```

**Native result:** `const char *`.

**Call shape [`apu_version_string`](../os.lm2#L1952):**

```lm2
os\apr_util\apu_version_string()
```

**C implementation:** [apu_version.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fmisc%2Fapu_version.c&lang=en#line-34)

Source: [apu_version.h:129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-129) · [LMX adapter: os.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1946) · [apu_version.h:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapu_version.h&lang=en#line-130) · [LMX adapter: os.lm2:1946](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-1946)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4aaa1548f62a4f22"></a>
## `ldap_get_option`

Reads an LDAP session option into caller-provided storage.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | APR memory pool for this operation. |
| `ldap` | `@LDAP` | LDAP connection. |
| `option` | `int` | LDAP option number. |
| `outvalue` | `@` | Destination for the current option value. |
| `result_err` | `@@apr_ldap_err_t` | Receives the address of APR’s result details. |

**LMX result type:** `int`.

```c
apr_ldap_get_option(pool, ldap, option, outvalue, result_err);
```

**Call shape [`ldap_get_option`](../typed/os.lm2#L68):**

```lm2
os\apr_util\ldap_get_option(input_pool input_ldap input_option input_outvalue input_result_err)
```

<a id="worked-capi_4aaa1548f62a4f22"></a>
**LMX example · `ldap_get_option`**

Read the protocol version of an active OpenLDAP session. Option code 0x0011 denotes LDAP_OPT_PROTOCOL_VERSION.

```lm2
int: version := 0
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_get_option(pool ldap 0x0011, @version, @detail)
int: usesV3 := status = 0 && version = 3
```

A successful read on an LDAP version 3 session gives 1. On error inspect detail for diagnostics.

**C implementation** [apr_ldap_option.c:51 (apr_ldap_get_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=en#line-51)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4b413b6d75915493"></a>
## `ldap_info`

Reports the LDAP toolkit in the reason field of the returned record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | APR memory pool for this operation. |
| `result_err` | `@@apr_ldap_err_t` | Receives the address of APR’s result details. |

**LMX result type:** `int`.

```c
apr_ldap_info(pool, result_err);
```

**Call shape [`ldap_info`](../typed/os.lm2#L103):**

```lm2
os\apr_util\ldap_info(input_pool input_result_err)
```

<a id="worked-capi_4b413b6d75915493"></a>
**LMX example · `ldap_info`**

Find the LDAP toolkit used by this build. Supply an active APR memory pool and storage for the returned pointer.

```lm2
@os\apr_util\apr_ldap_err_t: info
int: status := os\apr_util\ldap_info(pool, @info)
int: ready := status = 0 && info != 0
```

On success the reason field names the toolkit. Read it before clearing the pool.

**C implementation** [apr_ldap_init.c:203 (apr_ldap_info)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-203)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_48c47bb17372a2ab"></a>
## `ldap_init`

Initializes an LDAP connection handle for the given host, port and security mode.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | APR memory pool for this operation. |
| `ldap` | `@@LDAP` | Receives the new connection handle. |
| `hostname` | `const: @char` | Directory server name. |
| `portno` | `int` | Server port number. |
| `secure` | `int` | Connection security mode, such as APR_LDAP_SSL. |
| `result_err` | `@@apr_ldap_err_t` | Receives the address of APR’s result details. |

**LMX result type:** `int`.

```c
apr_ldap_init(pool, ldap, hostname, portno, secure, result_err);
```

**Call shape [`ldap_init`](../typed/os.lm2#L56):**

```lm2
os\apr_util\ldap_init(input_pool input_ldap input_hostname input_portno input_secure input_result_err)
```

<a id="worked-capi_48c47bb17372a2ab"></a>
**LMX example · `ldap_init`**

Prepare a connection to the server named by the C string host. For LDAP over TLS select port 636 and mode APR_LDAP_SSL, code 1.

```lm2
@os\apr_util\LDAP: connection
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_init(pool, @connection, host 636 1, @detail)
```

Status 0 means the handle is ready. Authentication with the directory is a separate step.

**C implementation** [apr_ldap_init.c:147 (apr_ldap_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-147)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_4d00e96a31030c5e"></a>
## `ldap_rebind_init`

Initializes the lock that protects the table of credentials for following LDAP referrals.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | APR memory pool for this operation. |

**LMX result type:** `apr_status_t`.

```c
apr_ldap_rebind_init(pool);
```

**Call shape [`ldap_rebind_init`](../typed/os.lm2#L76):**

```lm2
os\apr_util\ldap_rebind_init(input_pool)
```

<a id="worked-capi_4d00e96a31030c5e"></a>
**LMX example · `ldap_rebind_init`**

A directory may refer a client to a different server. Prepare the reauthentication table before starting worker threads.

```lm2
os\apr_util\apr_status_t: status := os\apr_util\ldap_rebind_init(servicePool)
int: ready := status = 0
```

Zero means success. Keep servicePool alive for as long as workers use the table.

**C implementation** [apr_ldap_rebind.c:76 (apr_ldap_rebind_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_rebind.c&lang=en#line-76)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_2d6016c025484b8a"></a>
## `ldap_set_option`

Sets the selected LDAP session option.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | APR memory pool for this operation. |
| `ldap` | `@LDAP` | LDAP connection. |
| `option` | `int` | LDAP option number. |
| `invalue` | `const: @` | Address of a value of the type required by the option. |
| `result_err` | `@@apr_ldap_err_t` | Receives the address of APR’s result details. |

**LMX result type:** `int`.

```c
apr_ldap_set_option(pool, ldap, option, invalue, result_err);
```

**Call shape [`ldap_set_option`](../typed/os.lm2#L115):**

```lm2
os\apr_util\ldap_set_option(input_pool input_ldap input_option input_invalue input_result_err)
```

<a id="worked-capi_2d6016c025484b8a"></a>
**LMX example · `ldap_set_option`**

Select protocol version 3 for an existing OpenLDAP session. Pass the address of 3 for option LDAP_OPT_PROTOCOL_VERSION.

```lm2
int: version := 3
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_set_option(pool ldap 0x0011, @version, @detail)
```

Status 0 means the session accepted the selected version. On failure check the reason reported through detail.

**C implementation** [apr_ldap_option.c:89 (apr_ldap_set_option)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_option.c&lang=en#line-89)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_91fcfa5753909a00"></a>
## `ldap_ssl_deinit`

Releases resources allocated by the secure LDAP initializer.

### Arguments

No arguments.

**LMX result type:** `int`.

```c
apr_ldap_ssl_deinit();
```

**Call shape [`ldap_ssl_deinit`](../typed/os.lm2#L83):**

```lm2
os\apr_util\ldap_ssl_deinit()
```

<a id="worked-capi_91fcfa5753909a00"></a>
**LMX example · `ldap_ssl_deinit`**

Close all LDAP connections before restarting the service, then finish using its TLS subsystem.

```lm2
int: status := os\apr_util\ldap_ssl_deinit()
int: finished := status = 0
```

On success finished is 1. Platforms that need no separate cleanup also return status 0.

**C implementation** [apr_ldap_init.c:116 (apr_ldap_ssl_deinit)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-116)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)


<a id="method-capi_7a3cacdf1c29c9b0"></a>
## `ldap_ssl_init`

Initializes secure LDAP connections using the specified certificate settings.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pool` | `@apr_pool_t` | APR memory pool for this operation. |
| `cert_auth_file` | `const: @char` | Path to the trusted CA certificate file. |
| `cert_file_type` | `int` | Certificate file format. |
| `result_err` | `@@apr_ldap_err_t` | Receives the address of APR’s result details. |

**LMX result type:** `int`.

```c
apr_ldap_ssl_init(pool, cert_auth_file, cert_file_type, result_err);
```

**Call shape [`ldap_ssl_init`](../typed/os.lm2#L94):**

```lm2
os\apr_util\ldap_ssl_init(input_pool input_cert_auth_file input_cert_file_type input_result_err)
```

<a id="worked-capi_7a3cacdf1c29c9b0"></a>
**LMX example · `ldap_ssl_init`**

Initialize LDAP support for TLS without supplying a certificate file at this stage. File type 0 leaves the format unspecified.

```lm2
@os\apr_util\apr_ldap_err_t: detail
int: status := os\apr_util\ldap_ssl_init(pool 0 0, @detail)
int: initialized := status = 0
```

Status 0 confirms initialization. Server certificate verification also requires trusted certificate authorities.

**C implementation** [apr_ldap_init.c:59 (apr_ldap_ssl_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fldap%2Fapr_ldap_init.c&lang=en#line-59)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)
