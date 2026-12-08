# network_extra:cares — method reference

Pinned source version: `1.34.9`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_83856ee6421bfdc5"></a>
## `ares_cancel`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

```c
CARES_EXTERN void ares_cancel ( ares_channel_t * channel )
```

ares_cancel() cancels all ongoing requests/resolves that might be going on on the given channel. It does NOT kill the channel, use ares_destroy() for that.

**Native result:** `void`.

**Call shape [`ares_cancel`](../net.lm2#L7172):**

```lm2
net\dns\cares\ares_cancel(input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_cancel.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=en#line-34)

Source: [ares_cancel.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_cancel.c#L29) · [ares.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L513)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d3385e7b78e22336"></a>
## `ares_create_query`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | DNS name whose records or host addresses are requested. † |
| `dnsclass` | `int` | DNS question class, such as the Internet class IN. † |
| `type` | `int` | DNS resource-record type requested by the question. † |
| `id` | `ushort` | Transaction identifier written into the DNS query header. † |
| `rd` | `int` | Whether to set the DNS recursion-desired flag. † |
| `buf` | `@@uchar` | Receives the allocated encoded DNS query packet. † |
| `buflen` | `@int` | Length or extent of the data referenced by `buf`. † |
| `max_udp_size` | `int` | Maximum UDP DNS payload size advertised by the query. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_create_query ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen , int max_udp_size )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Call form `ares_create_query`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_create_query.c:66](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-66)

Source: [ares.h:965](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L965)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_792ff55d21c6ae27"></a>
## `ares_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

```c
CARES_EXTERN void ares_destroy ( ares_channel_t * channel )
```

**Native result:** `void`.

**Call shape [`ares_destroy`](../net.lm2#L7177):**

```lm2
net\dns\cares\ares_destroy(input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_destroy.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=en#line-32)

Source: [ares.h:511](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L511)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_091731932eef1916"></a>
## `ares_destroy_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `options` | `@struct_ares_options` | Resolver options containing timeouts, retries, server/search-domain settings and callback configuration. † |

```c
CARES_EXTERN void ares_destroy_options ( struct ares_options * options )
```

**Native result:** `void`.

**Call shape [`ares_destroy_options`](../net.lm2#L7362):**

```lm2
net\dns\cares\ares_destroy_options(input_options)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_options.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-37)

Source: [ares.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L505)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_95809b6660a7f8f9"></a>
## `ares_dns_addr_to_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `@const_struct_ares_addr` | [in] properly filled address structure |

**LMX result type:** `@char`.

```c
CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )
```

Convert an ip address into the PTR format for in-addr.arpa or in6.arpa

**Result:** String representing PTR, use ares_free_string() to free

**Call shape [`ares_dns_addr_to_ptr`](../net.lm2#L7334):**

```lm2
net\dns\cares\ares_dns_addr_to_ptr(input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1496)

Source: [ares_dns_record.h:500](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L500) · [ares_dns_record.h:505](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_61f2a9a5a248f604"></a>
## `ares_dns_class_fromstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qclass` | `@ares_dns_class_t` | [out] Pointer passed by reference to write class |
| `str` | `const_char_ptr` | [in] String to convert |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )
```

Convert DNS class name as string to ares_dns_class_t

**Result:** ARES_TRUE on success

**Call shape [`ares_dns_class_fromstr`](../net.lm2#L6444):**

```lm2
net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-678)

Source: [ares_dns_record.h:461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L461) · [ares_dns_record.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L467)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_879a54335204b2d6"></a>
## `ares_dns_class_tostr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qclass` | `ares_dns_class_t` | [in] DNS Class |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )
```

String representation of DNS Class

**Result:** string

**Call shape [`ares_dns_class_tostr`](../net.lm2#L5445):**

```lm2
net\dns\cares\ares_dns_class_tostr(input_qclass)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-251)

Source: [ares_dns_record.h:433](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L433) · [ares_dns_record.h:438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L438)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_98de33338fcca3e0"></a>
## `ares_dns_opcode_tostr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )
```

String representation of DNS OpCode

**Result:** string

**Call shape [`ares_dns_opcode_tostr`](../net.lm2#L5477):**

```lm2
net\dns\cares\ares_dns_opcode_tostr(input_opcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-268)

Source: [ares_dns_record.h:440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L440) · [ares_dns_record.h:445](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L445)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5e31b73e9347383e"></a>
## `ares_dns_opt_get_datatype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Key associated with options/parameters |
| `opt` | `ushort` | [in] Option Key/Parameter |

**LMX result type:** `ares_dns_opt_datatype_t`.

```c
CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )
```

The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.

**Result:** Datatype

**Call shape [`ares_dns_opt_get_datatype`](../net.lm2#L5965):**

```lm2
net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-830)

Source: [ares_dns_record.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L508) · [ares_dns_record.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L517)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_540c65abe4f2515c"></a>
## `ares_dns_opt_get_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Key associated with options/parameters |
| `opt` | `ushort` | [in] Option Key/Parameter |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )
```

The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.

**Result:** name, or NULL if not known.

**Call shape [`ares_dns_opt_get_name`](../net.lm2#L5979):**

```lm2
net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-903)

Source: [ares_dns_record.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L519) · [ares_dns_record.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L526)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9b15b418c478e2b5"></a>
## `ares_dns_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const_uchar_ptr` | [in] pointer to bytes to be parsed |
| `buf_len` | `size_t` | [in] Length of buf provided |
| `flags` | `uint` | [in] Flags dictating how the message should be parsed. |
| `dnsrec` | `@@ares_dns_record_t` | [out] Pointer passed by reference for a new DNS record object that must be ares_dns_record_destroy()'d by caller. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )
```

Parse a complete DNS message.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_parse`](../net.lm2#L6051):**

```lm2
net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_parse.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=en#line-1338)

Source: [ares_dns_record.h:1079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1079) · [ares_dns_record.h:1088](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1088)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_96d1bd314071e312"></a>
## `ares_dns_pton`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipaddr` | `const_char_ptr` | [in] ASCII string form of the ip address |
| `addr` | `@struct_ares_addr` | [in,out] Must set "family" member to one of AF_UNSPEC, AF_INET, AF_INET6 on input. |
| `out_len` | `@size_t` | [out] Length of binary form address |

**LMX result type:** `const_void_ptr`.

```c
CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )
```

Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).

**Result:** Pointer to start of binary address or NULL on error.

**Call shape [`ares_dns_pton`](../net.lm2#L5996):**

```lm2
net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_hosts_file.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=en#line-103)

Source: [ares_dns_record.h:487](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L487) · [ares_dns_record.h:497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L497)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1ad890c4da890955"></a>
## `ares_dns_rcode_tostr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rcode` | `ares_dns_rcode_t` | [in] Response code to convert |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )
```

Convert DNS response code as string to from ares_dns_rcode_t

**Result:** ARES_TRUE on success

**Call shape [`ares_dns_rcode_tostr`](../net.lm2#L5509):**

```lm2
net\dns\cares\ares_dns_rcode_tostr(input_rcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-917)

Source: [ares_dns_record.h:480](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L480) · [ares_dns_record.h:485](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L485)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b3d075c874774e31"></a>
## `ares_dns_rec_type_fromstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qtype` | `@ares_dns_rec_type_t` | [out] Pointer passed by reference to write record type |
| `str` | `const_char_ptr` | [in] String to convert |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )
```

Convert DNS record type as string to ares_dns_rec_type_t

**Result:** ARES_TRUE on success

**Call shape [`ares_dns_rec_type_fromstr`](../net.lm2#L6458):**

```lm2
net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-707)

Source: [ares_dns_record.h:470](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L470) · [ares_dns_record.h:476](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L476)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_49cb5484744d2db5"></a>
## `ares_dns_rec_type_tostr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] DNS Record Type |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )
```

String representation of DNS Record Type

**Result:** string

**Call shape [`ares_dns_rec_type_tostr`](../net.lm2#L5531):**

```lm2
net\dns\cares\ares_dns_rec_type_tostr(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-204)

Source: [ares_dns_record.h:426](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L426) · [ares_dns_record.h:431](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L431)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d7c7020a8feffb51"></a>
## `ares_dns_record_create`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@@ares_dns_record_t` | [out] Pointer passed by reference for a newly allocated record object.  Must be ares_dns_record_destroy()'d by caller. |
| `id` | `ushort` | [in] DNS Query ID.  If structuring a new query to be sent with ares_send(), this value should be zero. |
| `flags` | `ushort` | [in] DNS Flags from \ares_dns_flags_t |
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode (typically ARES_OPCODE_QUERY) |
| `rcode` | `ares_dns_rcode_t` | [in] DNS RCode |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_create ( ares_dns_record_t * * dnsrec , unsigned short id , unsigned short flags , ares_dns_opcode_t opcode , ares_dns_rcode_t rcode )
```

Create a new DNS record object

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_create`](../net.lm2#L7066):**

```lm2
net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-52)

Source: [ares_dns_record.h:575](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L575) · [ares_dns_record.h:587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L587)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a08efdb6d63d01c"></a>
## `ares_dns_record_destroy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |

```c
CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )
```

Destroy a DNS record object

**Native result:** `void`.

**Call shape [`ares_dns_record_destroy`](../net.lm2#L7192):**

```lm2
net\dns\cares\ares_dns_record_destroy(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-223)

Source: [ares_dns_record.h:593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L593) · [ares_dns_record.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L597)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e2c34a778b222905"></a>
## `ares_dns_record_duplicate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Pointer to initialized and filled DNS record object. |

**LMX result type:** `@ares_dns_record_t`.

```c
CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )
```

Duplicate a complete DNS message. This does not copy internal members (such as the ttl decrement capability).

**Result:** duplicated DNS record object, or NULL on out of memory.

**Call shape [`ares_dns_record_duplicate`](../net.lm2#L7248):**

```lm2
net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1695)

Source: [ares_dns_record.h:1104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1104) · [ares_dns_record.h:1111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1111)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d64466ec580d39c"></a>
## `ares_dns_record_get_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )
```

Get the DNS Record Flags

**Result:** One or more \ares_dns_flags_t

**Call shape [`ares_dns_record_get_flags`](../net.lm2#L7270):**

```lm2
net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-109)

Source: [ares_dns_record.h:616](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L616) · [ares_dns_record.h:622](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L622)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fbe2e96ca80ea351"></a>
## `ares_dns_record_get_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )
```

Get the DNS Query ID

**Result:** DNS query id

**Call shape [`ares_dns_record_get_id`](../net.lm2#L7277):**

```lm2
net\dns\cares\ares_dns_record_get_id(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-92)

Source: [ares_dns_record.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L599) · [ares_dns_record.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L605)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25afe6be428f43fe"></a>
## `ares_dns_record_get_opcode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ares_dns_opcode_t`.

```c
CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )
```

Get the DNS Record OpCode

**Result:** opcode

**Call shape [`ares_dns_record_get_opcode`](../net.lm2#L7226):**

```lm2
net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-117)

Source: [ares_dns_record.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L624) · [ares_dns_record.h:630](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L630)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11b9d00c9dbfb9d6"></a>
## `ares_dns_record_get_rcode`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ares_dns_rcode_t`.

```c
CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )
```

Get the DNS Record RCode

**Result:** rcode

**Call shape [`ares_dns_record_get_rcode`](../net.lm2#L7237):**

```lm2
net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-125)

Source: [ares_dns_record.h:632](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L632) · [ares_dns_record.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L638)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8f93739099bd771c"></a>
## `ares_dns_record_query_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `name` | `const_char_ptr` | [in] Name/Hostname of request |
| `qtype` | `ares_dns_rec_type_t` | [in] Type of query |
| `qclass` | `ares_dns_class_t` | [in] Class of query (typically ARES_CLASS_IN) |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )
```

Add a query to the DNS Record. Typically a record will have only 1 query. Most DNS servers will reject queries with more than 1 question.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_add`](../net.lm2#L6508):**

```lm2
net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-252)

Source: [ares_dns_record.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L640) · [ares_dns_record.h:649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L649)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4218afbeac84ae3a"></a>
## `ares_dns_record_query_cnt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )
```

Get the count of queries in the DNS Record

**Result:** count of queries

**Call shape [`ares_dns_record_query_cnt`](../net.lm2#L7259):**

```lm2
net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-244)

Source: [ares_dns_record.h:680](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L680) · [ares_dns_record.h:685](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L685)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_feb5df27859f4cd1"></a>
## `ares_dns_record_query_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |
| `idx` | `size_t` | [in] Index of query |
| `name` | `const_char_ptr_ptr` | [out] Optional.  Returns name, may pass NULL if not desired. This pointer will be invalided by any call to ares_dns_record_query_set_name(). |
| `qtype` | `@ares_dns_rec_type_t` | [out] Optional.  Returns record type, may pass NULL. |
| `qclass` | `@ares_dns_class_t` | [out] Optional.  Returns class, may pass NULL. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )
```

Get the data about the query at the provided index.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_get`](../net.lm2#L6835):**

```lm2
net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-323)

Source: [ares_dns_record.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L687) · [ares_dns_record.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L698)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7b3036322d12205c"></a>
## `ares_dns_record_query_set_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `idx` | `size_t` | [in] Index of question (typically 0) |
| `name` | `const_char_ptr` | [in] Name to use as replacement. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )
```

Replace the question name with a new name. This may be used when performing a search with aliases.

Note that this will invalidate the name pointer returned from
ares_dns_record_query_get().

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_set_name`](../net.lm2#L6541):**

```lm2
net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-283)

Source: [ares_dns_record.h:654](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L654) · [ares_dns_record.h:665](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L665)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e1adc67dd016803f"></a>
## `ares_dns_record_query_set_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `idx` | `size_t` | [in] Index of question (typically 0) |
| `qtype` | `ares_dns_rec_type_t` | [in] Record Type to use as replacement. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_type ( ares_dns_record_t * dnsrec , size_t idx , ares_dns_rec_type_t qtype )
```

Replace the question type with a different type. This may be used when needing to query more than one address class (e.g. A and AAAA)

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_set_type`](../net.lm2#L6525):**

```lm2
net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-306)

Source: [ares_dns_record.h:669](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L669) · [ares_dns_record.h:677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L677)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_78cd562107992c9e"></a>
## `ares_dns_record_rr_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr_out` | `@@ares_dns_rr_t` | [out] Pointer to created resource record.  This pointer is owned by the DNS record itself, this is just made available to facilitate adding RR-specific fields. |
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section to add resource record to |
| `name` | `const_char_ptr` | [in] Resource Record name/hostname |
| `type` | `ares_dns_rec_type_t` | [in] Record Type |
| `rclass` | `ares_dns_class_t` | [in] Class |
| `ttl` | `uint` | [in] TTL |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )
```

Add a Resource Record to the DNS Record.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_rr_add`](../net.lm2#L7091):**

```lm2
net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-396)

Source: [ares_dns_record.h:712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L712) · [ares_dns_record.h:725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L725)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93fa1976bf4969f0"></a>
## `ares_dns_record_rr_cnt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section.  ARES_SECTION_ANSWER is most used. |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )
```

Get the count of Resource Records in the provided section

**Result:** count of resource records.

**Call shape [`ares_dns_record_rr_cnt`](../net.lm2#L6781):**

```lm2
net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-349)

Source: [ares_dns_record.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L702) · [ares_dns_record.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L708)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_358a6f7ab279bd96"></a>
## `ares_dns_record_rr_del`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section for resource record |
| `idx` | `size_t` | [in] Index of resource record in section |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_del ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Remove the resource record based on the section and index

**Result:** ARES_SUCCESS on success, otherwise an error code.

**Call shape [`ares_dns_record_rr_del`](../net.lm2#L6474):**

```lm2
net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-450)

Source: [ares_dns_record.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L753) · [ares_dns_record.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L760)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7945c9ae1a81faf1"></a>
## `ares_dns_record_rr_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section for resource record |
| `idx` | `size_t` | [in] Index of resource record in section |

**LMX result type:** `@ares_dns_rr_t`.

```c
CARES_EXTERN ares_dns_rr_t * ares_dns_record_rr_get ( ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Fetch a writable resource record based on the section and index.

**Result:** NULL on misuse, otherwise a writable pointer to the resource record

**Call shape [`ares_dns_record_rr_get`](../net.lm2#L6489):**

```lm2
net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-474)

Source: [ares_dns_record.h:730](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L730) · [ares_dns_record.h:737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L737)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c2cd2732de18ff7f"></a>
## `ares_dns_record_rr_get_const`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section for resource record |
| `idx` | `size_t` | [in] Index of resource record in section |

**LMX result type:** `@const_ares_dns_rr_t`.

```c
CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

Fetch a non-writeable resource record based on the section and index.

**Result:** NULL on misuse, otherwise a const pointer to the resource record

**Call shape [`ares_dns_record_rr_get_const`](../net.lm2#L6797):**

```lm2
net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-499)

Source: [ares_dns_record.h:741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L741) · [ares_dns_record.h:749](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L749)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_94a9d522015c7d62"></a>
## `ares_dns_record_set_id`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `id` | `ushort` | [in] DNS query id |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )
```

Overwrite the DNS query id

**Result:** ARES_TRUE on success, ARES_FALSE on usage error

**Call shape [`ares_dns_record_set_id`](../net.lm2#L6555):**

```lm2
net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-100)

Source: [ares_dns_record.h:607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L607) · [ares_dns_record.h:613](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L613)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6da5cbfe3dd8e37a"></a>
## `ares_dns_rr_add_abin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `const_uchar_ptr` | [in] Pointer to binary data. |
| `len` | `size_t` | [in] Length of binary data |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Add binary array value (ABINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value will Be added as the last element in the array.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_add_abin`](../net.lm2#L6591):**

```lm2
net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-925)

Source: [ares_dns_record.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L879) · [ares_dns_record.h:889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L889)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4e765215250b1c0"></a>
## `ares_dns_rr_del_abin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `idx` | `size_t` | [in] Index to delete |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx )
```

Delete binary array value (ABINP) data for specified resource record and key by specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value at the index will be deleted.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_del_abin`](../net.lm2#L6653):**

```lm2
net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-908)

Source: [ares_dns_record.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L894) · [ares_dns_record.h:903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L903)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_777c43a0f5fc5d04"></a>
## `ares_dns_rr_del_opt_byid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `opt` | `ushort` | [in] Option record key id. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_del_opt_byid ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt )
```

Delete the option for the RR by id

**Result:** ARES_SUCCESS if removed, ARES_ENOTFOUND if not found

**Call shape [`ares_dns_rr_del_opt_byid`](../net.lm2#L6703):**

```lm2
net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1459)

Source: [ares_dns_record.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L922) · [ares_dns_record.h:929](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L929)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8fbd989b9fbc671a"></a>
## `ares_dns_rr_get_abin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `idx` | `size_t` | [in] Index of value to retrieve |
| `len` | `@size_t` | [out] Length of binary data returned |

**LMX result type:** `const_uchar_ptr`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )
```

Retrieve a pointer to the binary array data from the specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. If ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length. If want all array membersconcatenated, may use ares_dns_rr_get_bin() instead.

**Result:** pointer binary data or NULL on error

**Call shape [`ares_dns_rr_get_abin`](../net.lm2#L6996):**

```lm2
net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-890)

Source: [ares_dns_record.h:1017](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1017) · [ares_dns_record.h:1030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1030)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8a052f9607f2f9ec"></a>
## `ares_dns_rr_get_abin_cnt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve the count of the array of stored binary values. Can only be used on keys with datatype ARES_DATATYPE_ABINP.

**Result:** count of values

**Call shape [`ares_dns_rr_get_abin_cnt`](../net.lm2#L6890):**

```lm2
net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-873)

Source: [ares_dns_record.h:1007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1007) · [ares_dns_record.h:1014](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1014)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2204be01d024ac10"></a>
## `ares_dns_rr_get_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `@const_struct_in_addr`.

```c
CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve a pointer to the ipv4 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR.

**Result:** pointer to ipv4 address or NULL on error

**Call shape [`ares_dns_rr_get_addr`](../net.lm2#L6876):**

```lm2
net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-748)

Source: [ares_dns_record.h:933](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L933) · [ares_dns_record.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L941)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d0a7c50d45265781"></a>
## `ares_dns_rr_get_addr6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `@const_struct_ares_in6_addr`.

```c
CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve a pointer to the ipv6 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR6.

**Result:** pointer to ipv6 address or NULL on error

**Call shape [`ares_dns_rr_get_addr6`](../net.lm2#L6863):**

```lm2
net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-765)

Source: [ares_dns_record.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L943) · [ares_dns_record.h:951](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L951)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c8514c8a7bc40dc7"></a>
## `ares_dns_rr_get_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `len` | `@size_t` | [out] Length of binary data returned |

**LMX result type:** `const_uchar_ptr`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )
```

Retrieve a pointer to the binary data. Can only be used on keys with datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP, or ARES_DATATYPE_ABINP. If BINP or ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length.

**Result:** pointer binary data or NULL on error

**Call shape [`ares_dns_rr_get_bin`](../net.lm2#L6955):**

```lm2
net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-833)

Source: [ares_dns_record.h:993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L993) · [ares_dns_record.h:1004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1004)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1a51fa52f61f403b"></a>
## `ares_dns_rr_get_class`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `ares_dns_class_t`.

```c
CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )
```

Retrieve the resource record class

**Result:** class

**Call shape [`ares_dns_rr_get_class`](../net.lm2#L7289):**

```lm2
net\dns\cares\ares_dns_rr_get_class(input_rr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-521)

Source: [ares_dns_record.h:779](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L779) · [ares_dns_record.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L784)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_85f538d133a7931c"></a>
## `ares_dns_rr_get_keys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] Record Type |
| `cnt` | `@size_t` | [out] Number of keys returned |

**LMX result type:** `@const_ares_dns_rr_key_t`.

```c
CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )
```

Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.

**Result:** array of keys associated with Resource Record

**Call shape [`ares_dns_rr_get_keys`](../net.lm2#L5950):**

```lm2
net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-603)

Source: [ares_dns_record.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L530) · [ares_dns_record.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L538)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4868370ad7e232c1"></a>
## `ares_dns_rr_get_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )
```

Retrieve the resource record Name/Hostname

**Result:** Name

**Call shape [`ares_dns_rr_get_name`](../net.lm2#L7311):**

```lm2
net\dns\cares\ares_dns_rr_get_name(input_rr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-505)

Source: [ares_dns_record.h:765](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L765) · [ares_dns_record.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L770)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f9aed0058419a873"></a>
## `ares_dns_rr_get_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `idx` | `size_t` | [in] Index of option record |
| `val` | `const_uchar_ptr_ptr` | [out] Optional. Pointer passed by reference to hold value. Options may not have values.  Value if returned is guaranteed to be NULL terminated, however in most cases it is not printable. |
| `val_len` | `@size_t` | [out] Optional. Pointer passed by reference to hold value length. |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )
```

Retrieve the option for the RR by index.

**Result:** option key/id on success, 65535 on misuse.

**Call shape [`ares_dns_rr_get_opt`](../net.lm2#L6976):**

```lm2
net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1018)

Source: [ares_dns_record.h:1043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1043) · [ares_dns_record.h:1057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1057)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68caaf0ae8f9f305"></a>
## `ares_dns_rr_get_opt_byid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `opt` | `ushort` | [in] Option record key id (this is not the index). |
| `val` | `const_uchar_ptr_ptr` | [out] Optional. Pointer passed by reference to hold value. Options may not have values. Value if returned is guaranteed to be NULL terminated, however in most cases it is not printable. |
| `val_len` | `@size_t` | [out] Optional. Pointer passed by reference to hold value length. |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )
```

Retrieve the option for the RR by the option key/id.

**Result:** ARES_TRUE on success, ARES_FALSE on misuse.

**Call shape [`ares_dns_rr_get_opt_byid`](../net.lm2#L7017):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1056)

Source: [ares_dns_record.h:1060](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1060) · [ares_dns_record.h:1073](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1073)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_70f991f790b56231"></a>
## `ares_dns_rr_get_opt_cnt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve the number of options stored for the RR.

**Result:** count, or 0 if none.

**Call shape [`ares_dns_rr_get_opt_cnt`](../net.lm2#L6898):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1001)

Source: [ares_dns_record.h:1034](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1034) · [ares_dns_record.h:1040](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1040)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4adb4b74aeb9a31"></a>
## `ares_dns_rr_get_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve a pointer to the string. Can only be used on keys with datatype ARES_DATATYPE_STR and ARES_DATATYPE_NAME.

**Result:** pointer string or NULL on error

**Call shape [`ares_dns_rr_get_str`](../net.lm2#L6850):**

```lm2
net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-983)

Source: [ares_dns_record.h:953](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L953) · [ares_dns_record.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L960)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4226932c0c050588"></a>
## `ares_dns_rr_get_ttl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )
```

Retrieve the resource record TTL

**Result:** TTL

**Call shape [`ares_dns_rr_get_ttl`](../net.lm2#L7322):**

```lm2
net\dns\cares\ares_dns_rr_get_ttl(input_rr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-529)

Source: [ares_dns_record.h:786](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L786) · [ares_dns_record.h:791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L791)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f70f85b99395bb80"></a>
## `ares_dns_rr_get_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )
```

Retrieve the resource record type

**Result:** type

**Call shape [`ares_dns_rr_get_type`](../net.lm2#L7300):**

```lm2
net\dns\cares\ares_dns_rr_get_type(input_rr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-513)

Source: [ares_dns_record.h:772](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L772) · [ares_dns_record.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L777)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68cb4a1d8764fbf1"></a>
## `ares_dns_rr_get_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve an 16bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U16.

**Result:** 16bit unsigned integer

**Call shape [`ares_dns_rr_get_u16`](../net.lm2#L6937):**

```lm2
net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-799)

Source: [ares_dns_record.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L973) · [ares_dns_record.h:980](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L980)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93ce5fc85bf98ea8"></a>
## `ares_dns_rr_get_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve an 32bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U32.

**Result:** 32bit unsigned integer

**Call shape [`ares_dns_rr_get_u32`](../net.lm2#L6924):**

```lm2
net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-816)

Source: [ares_dns_record.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L983) · [ares_dns_record.h:990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L990)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4fdc58ba6fd48bd9"></a>
## `ares_dns_rr_get_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@const_ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `uchar`.

```c
CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

Retrieve an 8bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U8.

**Result:** 8bit unsigned integer

**Call shape [`ares_dns_rr_get_u8`](../net.lm2#L6911):**

```lm2
net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-782)

Source: [ares_dns_record.h:963](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L963) · [ares_dns_record.h:970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L970)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f99422192939846c"></a>
## `ares_dns_rr_key_datatype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Resource Record Key |

**LMX result type:** `ares_dns_datatype_t`.

```c
CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )
```

Retrieve the datatype associated with a Resource Record key.

**Result:** datatype

**Call shape [`ares_dns_rr_key_datatype`](../net.lm2#L5563):**

```lm2
net\dns\cares\ares_dns_rr_key_datatype(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-466)

Source: [ares_dns_record.h:540](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L540) · [ares_dns_record.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L546)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e0cb70d9a0b6cc87"></a>
## `ares_dns_rr_key_to_rec_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Resource Record Key |

**LMX result type:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )
```

Retrieve the DNS Resource Record type associated with a Resource Record key.

**Result:** DNS Resource Record Type

**Call shape [`ares_dns_rr_key_to_rec_type`](../net.lm2#L5574):**

```lm2
net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-191)

Source: [ares_dns_record.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L548) · [ares_dns_record.h:554](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L554)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c128aed7d890fa57"></a>
## `ares_dns_rr_key_tostr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record parameter |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )
```

String representation of DNS Resource Record Parameter

**Result:** string

**Call shape [`ares_dns_rr_key_tostr`](../net.lm2#L5585):**

```lm2
net\dns\cares\ares_dns_rr_key_tostr(input_key)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-285)

Source: [ares_dns_record.h:447](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L447) · [ares_dns_record.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L452)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ea14c86843b97f38"></a>
## `ares_dns_rr_set_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `addr` | `@const_struct_in_addr` | [in] Pointer to ipv4 address to use. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )
```

Set ipv4 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_addr`](../net.lm2#L6636):**

```lm2
net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1105)

Source: [ares_dns_record.h:793](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L793) · [ares_dns_record.h:801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L801)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8a43ab044c688a9"></a>
## `ares_dns_rr_set_addr6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `addr` | `@const_struct_ares_in6_addr` | [in] Pointer to ipv6 address to use. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )
```

Set ipv6 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR6

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_addr6`](../net.lm2#L6619):**

```lm2
net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1123)

Source: [ares_dns_record.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L805) · [ares_dns_record.h:814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L814)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6ff1a0624ffafe35"></a>
## `ares_dns_rr_set_bin`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `const_uchar_ptr` | [in] Pointer to binary data. |
| `len` | `size_t` | [in] Length of binary data |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

Set binary (BIN or BINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_BIN or ARES_DATATYPE_BINP.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_bin`](../net.lm2#L6602):**

```lm2
net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1242)

Source: [ares_dns_record.h:865](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L865) · [ares_dns_record.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L874)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2f32d2f215d6b02f"></a>
## `ares_dns_rr_set_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `opt` | `ushort` | [in] Option record key id. |
| `val` | `const_uchar_ptr` | [out] Optional. Value to associate with option. |
| `val_len` | `size_t` | [out] Length of value passed. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )
```

Set the option for the RR

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_opt`](../net.lm2#L6739):**

```lm2
net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1424)

Source: [ares_dns_record.h:907](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L907) · [ares_dns_record.h:916](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L916)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8c8b5e2d0478c77e"></a>
## `ares_dns_rr_set_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `const_char_ptr` | [in] Pointer to string to set. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )
```

Set string data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_STR or ARES_DATATYPE_NAME.

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_str`](../net.lm2#L6572):**

```lm2
net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1314)

Source: [ares_dns_record.h:817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L817) · [ares_dns_record.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L825)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f1f3015036ab5d79"></a>
## `ares_dns_rr_set_u16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `ushort` | [in] 16bit unsigned integer |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u16 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short val )
```

Set 16bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U16

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_u16`](../net.lm2#L6719):**

```lm2
net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1160)

Source: [ares_dns_record.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L841) · [ares_dns_record.h:849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L849)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1d710394ee00f7a6"></a>
## `ares_dns_rr_set_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `uint` | [in] 32bit unsigned integer |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u32 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned int val )
```

Set 32bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U32

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_u32`](../net.lm2#L6687):**

```lm2
net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1178)

Source: [ares_dns_record.h:853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L853) · [ares_dns_record.h:861](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L861)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_394d3770ab292d20"></a>
## `ares_dns_rr_set_u8`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `uchar` | [in] 8bit unsigned integer |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_u8 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned char val )
```

Set 8bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U8

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_u8`](../net.lm2#L6670):**

```lm2
net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_record.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1142)

Source: [ares_dns_record.h:829](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L829) · [ares_dns_record.h:837](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L837)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a83a786e726ddfe5"></a>
## `ares_dns_section_tostr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `section` | `ares_dns_section_t` | [in] Section |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )
```

String representation of DNS Resource Record section

**Result:** string

**Call shape [`ares_dns_section_tostr`](../net.lm2#L5617):**

```lm2
net\dns\cares\ares_dns_section_tostr(input_section)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_mapping.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-752)

Source: [ares_dns_record.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L454) · [ares_dns_record.h:459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L459)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9ee4bebf729fdf66"></a>
## `ares_dns_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@const_ares_dns_record_t` | [in] Pointer to initialized and filled DNS record object. |
| `buf` | `@@uchar` | [out] Pointer passed by reference to be filled in with with DNS message.  Must be ares_free_string()'d by caller. |
| `buf_len` | `@size_t` | [out] Length of returned buffer containing DNS message. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )
```

Write a complete DNS message

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_write`](../net.lm2#L6814):**

```lm2
net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_dns_write.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=en#line-1201)

Source: [ares_dns_record.h:1092](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1092) · [ares_dns_record.h:1100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares_dns_record.h#L1100)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15b5ce8c9d6d8513"></a>
## `ares_dup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `src` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )
```

ares_dup() duplicates a channel handle with all its options and returns a new channel handle

**Native result:** `int`.

**Call shape [`ares_dup`](../net.lm2#L7030):**

```lm2
net\dns\cares\ares_dup(input_dest input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-473)

Source: [ares_init.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L471) · [ares.h:507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L507)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_cdc4f4f22f9795a8"></a>
## `ares_expand_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `const_uchar_ptr` | Start of the DNS-encoded name or string inside the source packet. † |
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `s` | `@@char` | Receives the allocated decoded DNS name or string. † |
| `enclen` | `@long` | Receives the number of source-packet bytes consumed by the encoded name/string. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )
```

**Native result:** `int`.

**Call shape [`ares_expand_name`](../net.lm2#L6014):**

```lm2
net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_expand_name.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=en#line-84)

Source: [ares.h:973](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L973)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c486dcf8191f6586"></a>
## `ares_expand_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `const_uchar_ptr` | Start of the DNS-encoded name or string inside the source packet. † |
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `s` | `@@uchar` | Receives the allocated decoded DNS name or string. † |
| `enclen` | `@long` | Receives the number of source-packet bytes consumed by the encoded name/string. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )
```

**Native result:** `int`.

**Call shape [`ares_expand_string`](../net.lm2#L6032):**

```lm2
net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_expand_string.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=en#line-93)

Source: [ares.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L977)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a0a0c8239d43796e"></a>
## `ares_fds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `read_fds` | `@fd_set` | Receives the resolver sockets to monitor for the selected read/write readiness. † |
| `write_fds` | `@fd_set` | Receives the resolver sockets to monitor for the selected read/write readiness. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Call form `ares_fds`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_fds.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=en#line-30)

Source: [ares.h:906](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L906)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1064b31d55f5f3a"></a>
## `ares_free_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dataptr` | `@` | c-ares result data being released. † |

```c
CARES_EXTERN void ares_free_data ( void * dataptr )
```

* ares_free_data() - c-ares external API function. * * This function must be used by the application to free data memory that * has been internally allocated by some c-ares function and for which a * pointer has already been returned to the calling application. The list * of c-ares functions returning pointers that must be free'ed using this * function is: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

**Native result:** `void`.

**Call shape [`ares_free_data`](../net.lm2#L7135):**

```lm2
net\dns\cares\ares_free_data(input_dataptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_data.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=en#line-46)

Source: [ares_data.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_data.c#L32) · [ares.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1149)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68fdf2dc52c98222"></a>
## `ares_free_hostent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `host` | `@struct_hostent` | Host-address result structure being released. † |

```c
CARES_EXTERN void ares_free_hostent ( struct hostent * host )
```

**Native result:** `void`.

**Call shape [`ares_free_hostent`](../net.lm2#L7371):**

```lm2
net\dns\cares\ares_free_hostent(input_host)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_free_hostent.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=en#line-33)

Source: [ares.h:1147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1147)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c49114d93684ea26"></a>
## `ares_free_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `@` | String allocated by c-ares and now being released. † |

```c
CARES_EXTERN void ares_free_string ( void * str )
```

**Native result:** `void`.

**Call shape [`ares_free_string`](../net.lm2#L7143):**

```lm2
net\dns\cares\ares_free_string(input_str)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_free_string.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=en#line-30)

Source: [ares.h:1145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1145)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5f018e78b7c0d450"></a>
## `ares_freeaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ai` | `@struct_ares_addrinfo` | Resolved address-information list being released. † |

```c
CARES_EXTERN void ares_freeaddrinfo ( struct ares_addrinfo * ai )
```

**Native result:** `void`.

**Call shape [`ares_freeaddrinfo`](../net.lm2#L7353):**

```lm2
net\dns\cares\ares_freeaddrinfo(input_ai)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_freeaddrinfo.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=en#line-57)

Source: [ares.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L556)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a76d772a579a006"></a>
## `ares_get_servers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `@@struct_ares_addr_node` | Receives the configured DNS server-address list, including ports where requested. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Call form `ares_get_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1153)

Source: [ares.h:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1191)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d9e2d1f368565667"></a>
## `ares_get_servers_csv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

**LMX result type:** `@char`.

```c
CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )
```

**Native result:** `char *`.

**Call shape [`ares_get_servers_csv`](../net.lm2#L7202):**

```lm2
net\dns\cares\ares_get_servers_csv(input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_update_servers.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1358)

Source: [ares.h:1189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1189)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_de6cfc047109d74b"></a>
## `ares_get_servers_ports`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `@@struct_ares_addr_port_node` | Receives the configured DNS server-address list, including ports where requested. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Call form `ares_get_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1208)

Source: [ares.h:1196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1196)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15f3c8db47e42d04"></a>
## `ares_getaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `node` | `const_char_ptr` | Host name or address text to resolve. † |
| `service` | `const_char_ptr` | Service name or numeric port text used with the resolved address. † |
| `hints` | `@const_struct_ares_addrinfo_hints` | Constraints on address resolution, including address family, socket type and protocol. † |
| `callback` | `ares_addrinfo_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Call shape [`ares_getaddrinfo`](../net.lm2#L6254):**

```lm2
net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_getaddrinfo.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=en#line-756)

Source: [ares.h:551](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L551)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_89577fdb87e71175"></a>
## `ares_gethostbyaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `addr` | `const_void_ptr` | Binary IP address whose reverse DNS/host information is requested. † |
| `addrlen` | `int` | Length or extent of the data referenced by `addr`. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `callback` | `ares_host_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )
```

**Native result:** `void`.

**Call shape [`ares_gethostbyaddr`](../net.lm2#L6301):**

```lm2
net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_gethostbyaddr.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=en#line-108)

Source: [ares.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L895)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8b4dcaf574db13d7"></a>
## `ares_gethostbyname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const_char_ptr` | DNS name whose records or host addresses are requested. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `callback` | `ares_host_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void`.

**Call form `ares_gethostbyname`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_gethostbyname.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-99)

Source: [ares.h:887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L887)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_029ba1da4ebb3bdf"></a>
## `ares_gethostbyname_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const_char_ptr` | DNS name whose records or host addresses are requested. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `host` | `@@struct_hostent` | Receives host/address information resolved from the local hosts file. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )
```

**Native result:** `int`.

**Call shape [`ares_gethostbyname_file`](../net.lm2#L6270):**

```lm2
net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_gethostbyname.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-329)

Source: [ares.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L891)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e9c711fad2fb8f29"></a>
## `ares_getnameinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `sa` | `@const_struct_sockaddr` | Socket address whose host and service names are requested. † |
| `salen` | `ares_socklen_t` | Length or extent of the data referenced by `sa`. † |
| `flags` | `int` | Name-information lookup flags controlling numeric names and required host/service resolution. † |
| `callback` | `ares_nameinfo_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Call shape [`ares_getnameinfo`](../net.lm2#L6417):**

```lm2
net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_getnameinfo.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=en#line-188)

Source: [ares.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L899)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_288ca4cd988aecea"></a>
## `ares_getsock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `socks` | `@ares_socket_t` | Array receiving the resolver sockets currently involved in pending queries. † |
| `numsocks` | `int` | Number of entries in `socks`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Call form `ares_getsock`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_getsock.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=en#line-29)

Source: [ares.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L911)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2a1d5121729b5dcd"></a>
## `ares_inet_ntop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `src` | `const_void_ptr` | Binary network address to format as text. † |
| `dst` | `@char` | Destination buffer for the textual network address. † |
| `size` | `ares_socklen_t` | Capacity of the destination address-text buffer in bytes. † |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )
```

char * inet_ntop(af, src, dst, size) convert a network format address to presentation format.

**Result:** pointer to presentation format address (`dst'), or NULL (see errno).
author:
Paul Vixie, 1996.

**Call shape [`ares_inet_ntop`](../net.lm2#L6104):**

```lm2
net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inet_ntop.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=en#line-64)

Source: [inet_ntop.c:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_ntop.c#L56) · [ares.h:1199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1199)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fff5ee4c01044ed1"></a>
## `ares_inet_pton`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `src` | `const_char_ptr` | Textual IPv4/IPv6 address to parse. † |
| `dst` | `@` | Destination for the parsed binary IP address. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )
```

int inet_pton(af, src, dst) convert an address (not a network) from presentation to network format, like POSIX inet_pton(). A "/bits" prefix length denotes a prefix, not an address (RFC 4291 Section 2.3 vs. the address text forms of Section 2.2), and is rejected; dst is always fully written on success (4 bytes for AF_INET, 16 bytes for AF_INET6). For a network with a prefix length, use ares_inet_net_pton().

**Result:** 1 on success, 0 if src is not a valid address for af (as POSIX
inet_pton() does for any unparsable input), or -1 with errno set to
EAFNOSUPPORT if af is not supported.

**Call shape [`ares_inet_pton`](../net.lm2#L6086):**

```lm2
net\dns\cares\ares_inet_pton(input_af input_src input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [inet_net_pton.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=en#line-443)

Source: [inet_net_pton.c:429](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/inet_net_pton.c#L429) · [ares.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1202)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_59e2ba490163eff2"></a>
## `ares_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )
```

From the Bionic sources

**Native result:** `CARES_DEPRECATED_FOR ( ares_init_options ) int`.

**Call form `ares_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_init.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-67)

Source: [ares_init.c:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L51) · [ares.h:495](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L495)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_991c18a082ed5e40"></a>
## `ares_init_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `options` | `@const_struct_ares_options` | Resolver options containing timeouts, retries, server/search-domain settings and callback configuration. † |
| `optmask` | `int` | Mask identifying which fields of the supplied resolver options are valid. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )
```

**Native result:** `int`.

**Call shape [`ares_init_options`](../net.lm2#L7044):**

```lm2
net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-256)

Source: [ares.h:498](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L498)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8addecd50cc7713"></a>
## `ares_library_android_initialized`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_library_android_initialized ( void )
```

**Native result:** `int`.

**Call shape [`ares_library_android_initialized`](../net.lm2#L7110):**

```lm2
net\dns\cares\ares_library_android_initialized()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [ares_android.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-234)

Source: [ares.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L483)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d80d92fb038d9e2e"></a>
## `ares_library_cleanup`

### Arguments

No arguments.

```c
CARES_EXTERN void ares_library_cleanup ( void )
```

**Native result:** `void`.

**Call shape [`ares_library_cleanup`](../net.lm2#L7122):**

```lm2
net\dns\cares\ares_library_cleanup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [ares_library_init.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-158)

Source: [ares.h:491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L491)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a55036aae11e3df"></a>
## `ares_library_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `int` | Library-initialization flags selecting platform networking setup. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_library_init ( int flags )
```

**Native result:** `int`.

**Call shape [`ares_library_init`](../net.lm2#L5916):**

```lm2
net\dns\cares\ares_library_init(input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_library_init.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-128)

Source: [ares.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L473)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6baf33201308c6cb"></a>
## `ares_library_init_android`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `connectivity_manager` | `jobject` | Android ConnectivityManager object used to obtain DNS/network configuration. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_library_init_android ( jobject connectivity_manager )
```

**Native result:** `int`.

**Call shape [`ares_library_init_android`](../net.lm2#L5936):**

```lm2
net\dns\cares\ares_library_init_android(input_connectivity_manager)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_android.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-107)

Source: [ares.h:482](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L482)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_698a5eec775b2fb5"></a>
## `ares_library_init_jvm`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `jvm` | `@JavaVM` | Java VM through which Android/JNI DNS configuration is accessed. † |

```c
CARES_EXTERN void ares_library_init_jvm ( JavaVM * jvm )
```

**Native result:** `void`.

**Call shape [`ares_library_init_jvm`](../net.lm2#L7152):**

```lm2
net\dns\cares\ares_library_init_jvm(input_jvm)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_android.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-102)

Source: [ares.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L481)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fc92568cc42f1100"></a>
## `ares_library_init_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `int` | Library-initialization flags selecting platform networking setup. † |
| `amalloc` | `ares_library_init_mem_amalloc_callback` | Allocator callback used for c-ares-owned memory blocks. † |
| `afree` | `ares_library_init_mem_afree_callback` | Callback used to release c-ares memory blocks. † |
| `arealloc` | `ares_library_init_mem_arealloc_callback` | Callback used to resize c-ares memory blocks. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_library_init_mem ( int flags , void * ( * amalloc ) ( size_t size ) , void ( * afree ) ( void * ptr ) , void * ( * arealloc ) ( void * ptr , size_t size ) )
```

**Native result:** `int`.

**Call shape [`ares_library_init_mem`](../net.lm2#L6067):**

```lm2
net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_library_init.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-142)

Source: [ares.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L475)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_cd8b686efdaccac9"></a>
## `ares_library_initialized`

### Arguments

No arguments.

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_library_initialized ( void )
```

**Native result:** `int`.

**Call shape [`ares_library_initialized`](../net.lm2#L7115):**

```lm2
net\dns\cares\ares_library_initialized()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation:** [ares_library_init.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-179)

Source: [ares.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L489)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_34f55336748dadb8"></a>
## `ares_mkquery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const_char_ptr` | DNS name whose records or host addresses are requested. † |
| `dnsclass` | `int` | DNS question class, such as the Internet class IN. † |
| `type` | `int` | DNS resource-record type requested by the question. † |
| `id` | `ushort` | Transaction identifier written into the DNS query header. † |
| `rd` | `int` | Whether to set the DNS recursion-desired flag. † |
| `buf` | `@@uchar` | Receives the allocated encoded DNS query packet. † |
| `buflen` | `@int` | Length or extent of the data referenced by `buf`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_record_create ) int ares_mkquery ( const char * name , int dnsclass , int type , unsigned short id , int rd , unsigned char * * buf , int * buflen )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_record_create ) int`.

**Call form `ares_mkquery`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_create_query.c:74](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-74)

Source: [ares.h:969](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L969)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_444979bf6982a56c"></a>
## `ares_parse_a_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |
| `addrttls` | `@struct_ares_addrttl` | Array receiving resolved IP addresses with their DNS time-to-live values. † |
| `naddrttls` | `@int` | Number of entries in `addrttls`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )
```

* Parse the buffer, starting at *abuf and of length alen bytes, previously * obtained from an ares_search call. Put the results in *host, if nonnull. * Also, if addrttls is nonnull, put up to *naddrttls IPv4 addresses along with * their TTLs in that array, and set *naddrttls to the number of addresses * so written.

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_a_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_a_reply.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=en#line-48)

Source: [ares.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1098) · [ares.h:1106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1106)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ff85b05e2a514ba7"></a>
## `ares_parse_aaaa_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |
| `addrttls` | `@struct_ares_addr6ttl` | Array receiving resolved IP addresses with their DNS time-to-live values. † |
| `naddrttls` | `@int` | Number of entries in `addrttls`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_aaaa_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addr6ttl * addrttls , int * naddrttls )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_aaaa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_aaaa_reply.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_aaaa_reply.c&lang=en#line-51)

Source: [ares.h:1110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1110)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4e93763143f1ac53"></a>
## `ares_parse_caa_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `caa_out` | `@@struct_ares_caa_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_caa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_caa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=en#line-30)

Source: [ares.h:1114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1114)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d2e1fe3150272c1"></a>
## `ares_parse_mx_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `mx_out` | `@@struct_ares_mx_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_mx_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_mx_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=en#line-30)

Source: [ares.h:1127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1127)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_865b1ce5110a50f5"></a>
## `ares_parse_naptr_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `naptr_out` | `@@struct_ares_naptr_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_naptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_naptr_reply.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=en#line-29)

Source: [ares.h:1136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1136)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d8c54d3ac76afb16"></a>
## `ares_parse_ns_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_ns_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_ns_reply.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=en#line-39)

Source: [ares.h:1121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1121)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b7ade3b482baad48"></a>
## `ares_parse_ptr_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `addr` | `const_void_ptr` | Binary IP address whose reverse DNS/host information is requested. † |
| `addrlen` | `int` | Length or extent of the data referenced by `addr`. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_ptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_ptr_reply.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=en#line-186)

Source: [ares.h:1117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1117)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fc4340bd09fcf4f5"></a>
## `ares_parse_soa_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `soa_out` | `@@struct_ares_soa_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_soa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_soa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=en#line-30)

Source: [ares.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1139)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_944c47b59f462df1"></a>
## `ares_parse_srv_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `srv_out` | `@@struct_ares_srv_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_srv_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_srv_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=en#line-30)

Source: [ares.h:1124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1124)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_905a01a7abffc3f0"></a>
## `ares_parse_txt_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `txt_out` | `@@struct_ares_txt_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_txt_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_txt_reply.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-126)

Source: [ares.h:1130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1130)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5731d24b8dfd6562"></a>
## `ares_parse_txt_reply_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `txt_out` | `@@struct_ares_txt_ext` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_txt_reply_ext`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_txt_reply.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-136)

Source: [ares.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1133)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c9145241c3e6e291"></a>
## `ares_parse_uri_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const_uchar_ptr` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `uri_out` | `@@struct_ares_uri_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_uri_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_uri_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=en#line-30)

Source: [ares.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1142)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_86dbe5150ff40109"></a>
## `ares_process`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `read_fds` | `@fd_set` | Socket readiness set returned by the event loop for pending DNS work. † |
| `write_fds` | `@fd_set` | Socket readiness set returned by the event loop for pending DNS work. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

Something interesting happened on the wire, or there was a timeout. See what's up and respond accordingly.

**Native result:** `CARES_DEPRECATED_FOR ( ares_process_fds ) void`.

**Call form `ares_process`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_process.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-409)

Source: [ares_process.c:406](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_process.c#L406) · [ares.h:918](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L918)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a37d80311d6830f"></a>
## `ares_process_fd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `read_fd` | `ares_socket_t` | Resolver socket reported ready for reading. † |
| `write_fd` | `ares_socket_t` | Resolver socket reported ready for writing. † |

```c
CARES_EXTERN void ares_process_fd ( ares_channel_t * channel , ares_socket_t read_fd , ares_socket_t write_fd )
```

**Native result:** `void`.

**Call shape [`ares_process_fd`](../net.lm2#L6169):**

```lm2
net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_process.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-342)

Source: [ares.h:961](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L961)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b34497ee63110d14"></a>
## `ares_process_fds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Initialized ares channel |
| `events` | `@const_ares_fd_events_t` | [in] Array of file descriptors with events.  May be NULL if no events, but may have timeouts to process. |
| `nevents` | `size_t` | [in] Number of elements in the events array.  May be 0 if no events, but may have timeouts to process. |
| `flags` | `uint` | [in] Flags to alter behavior of the process command. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )
```

Process events on multiple file descriptors based on the event mask associated with each file descriptor. Recommended over calling ares_process_fd() multiple times since it would trigger additional logic such as timeout processing on each call.

**Result:** ARES_ENOMEM on out of memory, ARES_EFORMERR on misuse,
otherwise ARES_SUCCESS

**Call shape [`ares_process_fds`](../net.lm2#L6379):**

```lm2
net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_process.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-326)

Source: [ares.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L943) · [ares.h:957](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L957)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_43e22a64386cf964"></a>
## `ares_process_pending_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

```c
CARES_EXTERN void ares_process_pending_write ( ares_channel_t * channel )
```

**Native result:** `void`.

**Call shape [`ares_process_pending_write`](../net.lm2#L7182):**

```lm2
net\dns\cares\ares_process_pending_write(input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_process.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-483)

Source: [ares.h:546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L546)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_53cf74c128c6a1db"></a>
## `ares_query`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const_char_ptr` | DNS name whose records or host addresses are requested. † |
| `dnsclass` | `int` | DNS question class, such as the Internet class IN. † |
| `type` | `int` | DNS resource-record type requested by the question. † |
| `callback` | `ares_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void ares_query ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_query_dnsrec ) void`.

**Call form `ares_query`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_query.c:138](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-138)

Source: [ares.h:844](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L844)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11409c9d5a38c999"></a>
## `ares_query_dnsrec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Pointer to channel on which queries will be sent. |
| `name` | `const_char_ptr` | [in] Query name |
| `dnsclass` | `ares_dns_class_t` | [in] DNS Class |
| `type` | `ares_dns_rec_type_t` | [in] DNS Record Type |
| `callback` | `ares_callback_dnsrec` | [in] Callback function invoked on completion or failure of the query sequence. |
| `arg` | `@` | [in] Additional argument passed to the callback function. |
| `qid` | `@ushort` | [out] Query ID |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Perform a DNS query with a callback containing the parsed DNS record.

**Result:** One of the c-ares status codes.

**Call shape [`ares_query_dnsrec`](../net.lm2#L6235):**

```lm2
net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_query.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-115)

Source: [ares.h:848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L848) · [ares.h:860](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L860)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_699c3c3096d1aba2"></a>
## `ares_queue_active_queries`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | [in] Initialized ares channel |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )
```

Retrieve the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as ares_getaddrinfo() when using AF_UNSPEC, which will be reflected in this number.

**Result:** Number of active queries to servers

**Call shape [`ares_queue_active_queries`](../net.lm2#L7214):**

```lm2
net\dns\cares\ares_queue_active_queries(input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_send.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-356)

Source: [ares.h:1224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1224) · [ares.h:1231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1231)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_71af72266a23225e"></a>
## `ares_queue_wait_empty`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Initialized ares channel |
| `timeout_ms` | `int` | [in] Number of milliseconds to wait for the queue to be empty. -1 for Infinite. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )
```

Block until notified that there are no longer any queries in queue, or the specified timeout has expired.

Must not be holding a channel lock already, public function only

**Result:** ARES_ENOTIMP if not built with threading support, ARES_ETIMEOUT
if requested timeout expires, ARES_SUCCESS when queue is empty.

**Call shape [`ares_queue_wait_empty`](../net.lm2#L6316):**

```lm2
net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_threads.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-551)

Source: [ares_threads.c:550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/util/ares_threads.c#L550) · [ares.h:1211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1211) · [ares.h:1220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1220)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_741974da32c24070"></a>
## `ares_reinit`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_reinit ( ares_channel_t * channel )
```

**Native result:** `ares_status_t`.

**Call shape [`ares_reinit`](../net.lm2#L7162):**

```lm2
net\dns\cares\ares_reinit(input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-425)

Source: [ares.h:509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L509)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7ebe9fafc20a6270"></a>
## `ares_save_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `options` | `@struct_ares_options` | Resolver options containing timeouts, retries, server/search-domain settings and callback configuration. † |
| `optmask` | `@int` | Receives the mask of option fields populated by the resolver. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )
```

**Native result:** `int`.

**Call shape [`ares_save_options`](../net.lm2#L6753):**

```lm2
net\dns\cares\ares_save_options(input_channel input_options input_optmask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_options.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-249)

Source: [ares.h:502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L502)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1e5f90fa5f6dcce2"></a>
## `ares_search`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const_char_ptr` | DNS name whose records or host addresses are requested. † |
| `dnsclass` | `int` | DNS question class, such as the Internet class IN. † |
| `type` | `int` | DNS resource-record type requested by the question. † |
| `callback` | `ares_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

Search for a DNS name with given class and type. Wrapper around ares_search_int() where the DNS record to search is first constructed.

**Native result:** `CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void`.

**Call form `ares_search`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_search.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-431)

Source: [ares_search.c:428](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L428) · [ares.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L867)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_02347021975fa015"></a>
## `ares_search_dnsrec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Pointer to channel on which queries will be sent. |
| `dnsrec` | `@const_ares_dns_record_t` | [in] Pointer to initialized and filled DNS record object. |
| `callback` | `ares_callback_dnsrec` | [in] Callback function invoked on completion or failure of the query sequence. |
| `arg` | `@` | [in] Additional argument passed to the callback function. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )
```

Search for a complete DNS message.

Search for a DNS record. Wrapper around ares_search_int().

**Result:** One of the c-ares status codes.  In all cases, except
ARES_EFORMERR due to misuse, this error code will also be sent
to the provided callback.

**Call shape [`ares_search_dnsrec`](../net.lm2#L6357):**

```lm2
net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_search.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-478)

Source: [ares_search.c:477](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_search.c#L477) · [ares.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L871) · [ares.h:882](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L882)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_46361b7488313b91"></a>
## `ares_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `qbuf` | `const_uchar_ptr` | Encoded DNS query packet to transmit. † |
| `qlen` | `int` | Length of the encoded DNS query packet in bytes. † |
| `callback` | `ares_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void`.

**Call form `ares_send`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_send.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-318)

Source: [ares.h:824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L824)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fe47db7a87993a61"></a>
## `ares_send_dnsrec`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Pointer to channel on which queries will be sent. |
| `dnsrec` | `@const_ares_dns_record_t` | [in] DNS Record to send |
| `callback` | `ares_callback_dnsrec` | [in] Callback function invoked on completion or failure of the query sequence. |
| `arg` | `@` | [in] Additional argument passed to the callback function. |
| `qid` | `@ushort` | [out] Query ID |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

**Result:** One of the c-ares status codes.

**Call shape [`ares_send_dnsrec`](../net.lm2#L6337):**

```lm2
net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_send.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-293)

Source: [ares.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L828) · [ares.h:839](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L839)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_14f8ddbc0fe0c1be"></a>
## `ares_set_local_dev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `local_dev_name` | `const_char_ptr` | Local network-device name to bind outgoing DNS queries to. † |

```c
CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )
```

local_dev_name should be null terminated.

**Native result:** `void`.

**Call shape [`ares_set_local_dev`](../net.lm2#L6181):**

```lm2
net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-596)

Source: [ares_init.c:595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L595) · [ares.h:526](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L526) · [ares.h:527](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L527)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c5996966a624fd1e"></a>
## `ares_set_local_ip4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `local_ip` | `uint` | Local IPv4 address used as the source of DNS queries. † |

```c
CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )
```

These next 3 configure local binding for the out-going socket connection. Use these to specify source IP and/or network device on multi-homed systems.

**Native result:** `void`.

**Call shape [`ares_set_local_ip4`](../net.lm2#L6430):**

```lm2
net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-574)

Source: [ares.h:515](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L515) · [ares.h:519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L519)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5a81d39361521666"></a>
## `ares_set_local_ip6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `local_ip6` | `const_uchar_ptr` | Local IPv6 address bytes used as the source of DNS queries. † |

```c
CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )
```

local_ip6 should be 16 bytes in length

**Native result:** `void`.

**Call shape [`ares_set_local_ip6`](../net.lm2#L6282):**

```lm2
net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-585)

Source: [ares_init.c:584](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_init.c#L584) · [ares.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L522) · [ares.h:523](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L523)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_95ed920f8fd47384"></a>
## `ares_set_pending_write_cb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `callback` | `ares_pending_write_cb` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
CARES_EXTERN void ares_set_pending_write_cb ( ares_channel_t * channel , ares_pending_write_cb callback , void * user_data )
```

**Native result:** `void`.

**Call shape [`ares_set_pending_write_cb`](../net.lm2#L6117):**

```lm2
net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_socket.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-445)

Source: [ares.h:542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L542)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b75362b8fd7ff0dd"></a>
## `ares_set_server_state_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `callback` | `ares_server_state_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
CARES_EXTERN void ares_set_server_state_callback ( ares_channel_t * channel , ares_server_state_callback callback , void * user_data )
```

**Native result:** `void`.

**Call shape [`ares_set_server_state_callback`](../net.lm2#L6130):**

```lm2
net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_update_servers.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1398)

Source: [ares.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L538)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1ad1ac624ed6bd5"></a>
## `ares_set_servers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `@const_struct_ares_addr_node` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int`.

**Call form `ares_set_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1265)

Source: [ares.h:1176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1176)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_715108815d0e7412"></a>
## `ares_set_servers_csv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `const_char_ptr` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )
```

Incoming string format: host[:port][,host[:port]]...

We'll go ahead and honor ports anyhow

**Native result:** `int`.

**Call shape [`ares_set_servers_csv`](../net.lm2#L6193):**

```lm2
net\dns\cares\ares_set_servers_csv(input_channel input_servers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_update_servers.c:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1348)

Source: [ares_update_servers.c:1347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/src/lib/ares_update_servers.c#L1347) · [ares.h:1184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1184) · [ares.h:1185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1185)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9e7d233b6a4276af"></a>
## `ares_set_servers_ports`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `@const_struct_ares_addr_port_node` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int`.

**Call form `ares_set_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1289)

Source: [ares.h:1181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1181)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25b6328d8178cc30"></a>
## `ares_set_servers_ports_csv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `const_char_ptr` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )
```

**Native result:** `int`.

**Call shape [`ares_set_servers_ports_csv`](../net.lm2#L6199):**

```lm2
net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_update_servers.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1353)

Source: [ares.h:1187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1187)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8fdfc5ebc0e98255"></a>
## `ares_set_socket_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `callback` | `ares_sock_create_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
CARES_EXTERN void ares_set_socket_callback ( ares_channel_t * channel , ares_sock_create_callback callback , void * user_data )
```

**Native result:** `void`.

**Call shape [`ares_set_socket_callback`](../net.lm2#L6156):**

```lm2
net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_socket.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-424)

Source: [ares.h:530](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L530)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8f5e9ed10e6718d"></a>
## `ares_set_socket_configure_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `callback` | `ares_sock_config_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
CARES_EXTERN void ares_set_socket_configure_callback ( ares_channel_t * channel , ares_sock_config_callback callback , void * user_data )
```

**Native result:** `void`.

**Call shape [`ares_set_socket_configure_callback`](../net.lm2#L6143):**

```lm2
net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_socket.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-434)

Source: [ares.h:534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L534)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6d43c933f0fe6dc6"></a>
## `ares_set_socket_functions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `funcs` | `@const_struct_ares_socket_functions` | Custom socket-operation table used for DNS network I/O. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void`.

**Call form `ares_set_socket_functions`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_set_socket_functions.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-579)

Source: [ares.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L579)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8ed3763acd42b9f5"></a>
## `ares_set_socket_functions_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] An initialized c-ares channel. |
| `funcs` | `@const_struct_ares_socket_functions_ex` | [in] Structure registering the implementations for the various functions.  See the structure definition. This will be duplicated and does not need to exist past the life of this call. |
| `user_data` | `@` | [in] User data thunk which will be passed to each call of the registered callbacks. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )
```

Override the native socket functions for the OS with the provided set. An optional user data thunk may be specified which will be passed to each registered callback. Replaces ares_set_socket_functions().

**Result:** ARES_SUCCESS on success, or another error code such as ARES_EFORMERR
on misuse.

**Call shape [`ares_set_socket_functions_ex`](../net.lm2#L6398):**

```lm2
net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_set_socket_functions.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-89)

Source: [ares.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L805) · [ares.h:819](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L819)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d16246768afc03b"></a>
## `ares_set_sortlist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `sortstr` | `const_char_ptr` | Address sort-list specification controlling the ordering of returned addresses. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )
```

**Native result:** `int`.

**Call shape [`ares_set_sortlist`](../net.lm2#L6210):**

```lm2
net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_init.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-609)

Source: [ares.h:548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L548)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_62a605ecb60b1bde"></a>
## `ares_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `int` | c-ares error/status code whose description is requested. † |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_strerror ( int code )
```

**Native result:** `const char *`.

**Call shape [`ares_strerror`](../net.lm2#L5907):**

```lm2
net\dns\cares\ares_strerror(input_code)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_strerror.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=en#line-30)

Source: [ares.h:1151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1151)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a168d376a044b0de"></a>
## `ares_threadsafety`

### Arguments

No arguments.

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_threadsafety ( void )
```

Whether or not the c-ares library was built with threadsafety

**Result:** ARES_TRUE if built with threadsafety, ARES_FALSE if not

**Call shape [`ares_threadsafety`](../net.lm2#L7102):**

```lm2
net\dns\cares\ares_threadsafety()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**C implementation — source variants:** [ares_threads.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-415) · [ares_threads.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-497)

Source: [ares.h:1204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1204) · [ares.h:1208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L1208)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_aba9e7c6d99a1a4c"></a>
## `ares_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@const_ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `maxtv` | `@struct_timeval` | Caller-imposed maximum wait interval used to cap the next resolver timeout. † |
| `tv` | `@struct_timeval` | Destination timeval for the computed next resolver wait interval. † |

**LMX result type:** `@struct_timeval`.

```c
CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )
```

**Native result:** `struct timeval *`.

**Call shape [`ares_timeout`](../net.lm2#L6767):**

```lm2
net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_timeout.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=en#line-146)

Source: [ares.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L914)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c3ac82fe01cec1dd"></a>
## `ares_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `version` | `@int` | Receives the numeric c-ares version identifier. † |

**LMX result type:** `const_char_ptr`.

```c
CARES_EXTERN const char * ares_version ( int * version )
```

**Native result:** `const char *`.

**Call shape [`ares_version`](../net.lm2#L7344):**

```lm2
net\dns\cares\ares_version(input_version)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation:** [ares_version.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=en#line-29)

Source: [ares.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cares/include/ares.h#L493)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)
