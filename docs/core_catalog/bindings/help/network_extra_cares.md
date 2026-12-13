# network_extra:cares — method reference

Pinned source version: `1.34.9`. License: MIT.

<a id="example"></a>
## LMX example · `ares_inet_pton`

Take the platform’s `AF_INET` value for IPv4. Supply C string `127.0.0.1` and four writable bytes.

```lm2
ParseLoopback:
    int: family
    const: @char: address
    @: bytes
    return: int
    run:
        return: net\dns\cares\ares_inet_pton(family address bytes)
```

A return value of 1 leaves bytes `[127, 0, 0, 1]` in network order.

[`ares_inet_pton`](#method-capi_fff5ee4c01044ed1)

## Practical examples

- [Serialize and parse a DNS question offline](#scenario-more_systems_cares_dns_packet)

## Function examples

[`ares_create_query`](#worked-capi_d3385e7b78e22336) · [`ares_destroy`](#worked-capi_792ff55d21c6ae27) · [`ares_dns_class_tostr`](#worked-capi_879a54335204b2d6) · [`ares_dns_record_create`](#worked-capi_d7c7020a8feffb51)

[`ares_dns_record_destroy`](#worked-capi_3a08efdb6d63d01c) · [`ares_dns_record_query_cnt`](#worked-capi_4218afbeac84ae3a) · [`ares_dns_record_query_set_name`](#worked-capi_7b3036322d12205c) · [`ares_dns_record_query_set_type`](#worked-capi_e1adc67dd016803f)

[`ares_dns_record_set_id`](#worked-capi_94a9d522015c7d62) · [`ares_dns_rr_get_ttl`](#worked-capi_4226932c0c050588) · [`ares_inet_ntop`](#worked-capi_2a1d5121729b5dcd) · [`ares_library_init`](#worked-capi_3a55036aae11e3df)

[`ares_set_servers_csv`](#worked-capi_715108815d0e7412) · [`ares_threadsafety`](#worked-capi_a168d376a044b0de) · [`ares_version`](#worked-capi_c3ac82fe01cec1dd)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_83856ee6421bfdc5"></a>
## `ares_cancel`

ares_cancel() cancels all ongoing requests/resolves that might be going on on the given channel. It does NOT kill the channel, use ares_destroy() for that.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

```c
CARES_EXTERN void ares_cancel ( ares_channel_t * channel )
```

**Native result:** `void`.

**Call shape [`ares_cancel`](../net.lm2#L7119):**

```lm2
net\dns\cares\ares_cancel(input_channel)
```

**C implementation:** [ares_cancel.c:34](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=en#line-34)

Source: [ares_cancel.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_cancel.c&lang=en#line-29) · [ares.h:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-513) · [LMX adapter: net.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7113)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d3385e7b78e22336"></a>
## `ares_create_query`

Encodes a DNS query for the given name and record type, returning the packet buffer and its length in bytes.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | Domain name such as example.com. |
| `dnsclass` | `int` | Record class. Use 1 for Internet. |
| `recordType` | `int` | Record type. Use 1 for IPv4 and 28 for IPv6. |
| `id` | `ushort` | Query identifier for matching a reply. |
| `rd` | `int` | Set to 1 to request recursion. |
| `buf` | `@@uchar` | Receives the packet address. Release it with ares_free_string. |
| `buflen` | `@int` | Receives the packet length in bytes. |
| `max_udp_size` | `int` | Advertised UDP payload size in bytes. Zero omits EDNS. |

**LMX result type:** `int`.

```c
ares_create_query(name, dnsclass, recordType, id, rd, buf, buflen, max_udp_size);
```

**Call shape [`ares_create_query`](../typed/net.lm2#L19):**

```lm2
net\dns\cares\ares_create_query(input_name input_dnsclass input_recordType input_id input_rd input_buf input_buflen input_max_udp_size)
```

<a id="worked-capi_d3385e7b78e22336"></a>
**LMX example · `ares_create_query`**

Prepare an IPv4 address query for the C string name containing example.com. Class Internet and record type A both have code 1. Use identifier 42 to match the reply.

```lm2
int: dnsClass := 1
int: recordType := 1
ushort: queryId := 42
@uchar: packet
int: length := 0
int: status := net\dns\cares\ares_create_query(name dnsClass recordType queryId 1, @packet, @length, 0)
```

Status 0 yields a 29-byte packet. The final zero omits extension fields. Release the packet with ares_free_string when done.

**C implementation** [ares_create_query.c:66 (ares_create_query)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_create_query.c&lang=en#line-66)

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

**Call shape [`ares_destroy`](../net.lm2#L7124):**

```lm2
net\dns\cares\ares_destroy(input_channel)
```

<a id="worked-capi_792ff55d21c6ae27"></a>
**LMX example · `ares_destroy`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    net\dns\cares\ares_destroy(channel)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ares_destroy`.

**C implementation:** [ares_destroy.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_destroy.c&lang=en#line-32)

Source: [ares.h:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-511) · [LMX adapter: net.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7113)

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

**Call shape [`ares_destroy_options`](../net.lm2#L7310):**

```lm2
net\dns\cares\ares_destroy_options(input_options)
```

**C implementation:** [ares_options.c:37](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-37)

Source: [ares.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-505) · [LMX adapter: net.lm2:7305](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7305)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_95809b6660a7f8f9"></a>
## `ares_dns_addr_to_ptr`

Convert an ip address into the PTR format for in-addr.arpa or in6.arpa

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `const: @struct_ares_addr` | [in] properly filled address structure |

**LMX result type:** `@char`.

```c
CARES_EXTERN char * ares_dns_addr_to_ptr ( const struct ares_addr * addr )
```

**Result:** String representing PTR, use ares_free_string() to free

**Call shape [`ares_dns_addr_to_ptr`](../net.lm2#L7281):**

```lm2
net\dns\cares\ares_dns_addr_to_ptr(input_addr)
```

**C implementation:** [ares_dns_record.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1496)

Source: [ares_dns_record.h:500](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-500) · [LMX adapter: net.lm2:7274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7274) · [ares_dns_record.h:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-505) · [LMX adapter: net.lm2:7274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7274)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_61f2a9a5a248f604"></a>
## `ares_dns_class_fromstr`

Convert DNS class name as string to ares_dns_class_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qclass` | `@ares_dns_class_t` | [out] Pointer passed by reference to write class |
| `str` | `const: @char` | [in] String to convert |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_class_fromstr ( ares_dns_class_t * qclass , const char * str )
```

**Result:** ARES_TRUE on success

**Call shape [`ares_dns_class_fromstr`](../net.lm2#L6389):**

```lm2
net\dns\cares\ares_dns_class_fromstr(input_qclass input_str)
```

**C implementation:** [ares_dns_mapping.c:678](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-678)

Source: [ares_dns_record.h:461](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-461) · [LMX adapter: net.lm2:6380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6380) · [ares_dns_record.h:467](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-467) · [LMX adapter: net.lm2:6380](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6380)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_879a54335204b2d6"></a>
## `ares_dns_class_tostr`

String representation of DNS Class

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qclass` | `ares_dns_class_t` | [in] DNS Class |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_class_tostr ( ares_dns_class_t qclass )
```

**Result:** string

**Call shape [`ares_dns_class_tostr`](../net.lm2#L5520):**

```lm2
net\dns\cares\ares_dns_class_tostr(input_qclass)
```

<a id="worked-capi_879a54335204b2d6"></a>
**LMX example · `ares_dns_class_tostr`**

Save the address returned by `ares_dns_class_tostr` and check it before accessing the data.

```lm2
const: @char: address := net\dns\cares\ares_dns_class_tostr(qclass)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [ares_dns_mapping.c:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-251)

Source: [ares_dns_record.h:433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-433) · [LMX adapter: net.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5513) · [ares_dns_record.h:438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-438) · [LMX adapter: net.lm2:5513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5513)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_98de33338fcca3e0"></a>
## `ares_dns_opcode_tostr`

String representation of DNS OpCode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `opcode` | `ares_dns_opcode_t` | [in] DNS OpCode |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_opcode_tostr ( ares_dns_opcode_t opcode )
```

**Result:** string

**Call shape [`ares_dns_opcode_tostr`](../net.lm2#L5552):**

```lm2
net\dns\cares\ares_dns_opcode_tostr(input_opcode)
```

**C implementation:** [ares_dns_mapping.c:268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-268)

Source: [ares_dns_record.h:440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-440) · [LMX adapter: net.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5545) · [ares_dns_record.h:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-445) · [LMX adapter: net.lm2:5545](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5545)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5e31b73e9347383e"></a>
## `ares_dns_opt_get_datatype`

The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Key associated with options/parameters |
| `opt` | `ushort` | [in] Option Key/Parameter |

**LMX result type:** `ares_dns_opt_datatype_t`.

```c
CARES_EXTERN ares_dns_opt_datatype_t ares_dns_opt_get_datatype ( ares_dns_rr_key_t key , unsigned short opt )
```

**Result:** Datatype

**Call shape [`ares_dns_opt_get_datatype`](../net.lm2#L5900):**

```lm2
net\dns\cares\ares_dns_opt_get_datatype(input_key input_opt)
```

**C implementation:** [ares_dns_mapping.c:830](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-830)

Source: [ares_dns_record.h:508](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-508) · [LMX adapter: net.lm2:5890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5890) · [ares_dns_record.h:517](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-517) · [LMX adapter: net.lm2:5890](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5890)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_540c65abe4f2515c"></a>
## `ares_dns_opt_get_name`

The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Key associated with options/parameters |
| `opt` | `ushort` | [in] Option Key/Parameter |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_opt_get_name ( ares_dns_rr_key_t key , unsigned short opt )
```

**Result:** name, or NULL if not known.

**Call shape [`ares_dns_opt_get_name`](../net.lm2#L5914):**

```lm2
net\dns\cares\ares_dns_opt_get_name(input_key input_opt)
```

**C implementation:** [ares_dns_mapping.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-903)

Source: [ares_dns_record.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-519) · [LMX adapter: net.lm2:5904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5904) · [ares_dns_record.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-526) · [LMX adapter: net.lm2:5904](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5904)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9b15b418c478e2b5"></a>
## `ares_dns_parse`

Parse a complete DNS message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `const: @uchar` | [in] pointer to bytes to be parsed |
| `buf_len` | `size_t` | [in] Length of buf provided |
| `flags` | `uint` | [in] Flags dictating how the message should be parsed. |
| `dnsrec` | `@@ares_dns_record_t` | [out] Pointer passed by reference for a new DNS record object that must be ares_dns_record_destroy()'d by caller. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_parse ( const unsigned char * buf , size_t buf_len , unsigned int flags , ares_dns_record_t * * dnsrec )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_parse`](../net.lm2#L5988):**

```lm2
net\dns\cares\ares_dns_parse(input_buf input_buf_len input_flags input_dnsrec)
```

**C implementation:** [ares_dns_parse.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_parse.c&lang=en#line-1338)

Source: [ares_dns_record.h:1079](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1079) · [LMX adapter: net.lm2:5974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5974) · [ares_dns_record.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1088) · [LMX adapter: net.lm2:5974](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5974)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_96d1bd314071e312"></a>
## `ares_dns_pton`

Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipaddr` | `const: @char` | [in] ASCII string form of the ip address |
| `addr` | `@struct_ares_addr` | [in,out] Must set "family" member to one of AF_UNSPEC, AF_INET, AF_INET6 on input. |
| `out_len` | `@size_t` | [out] Length of binary form address |

**LMX result type:** `const: @`.

```c
CARES_EXTERN const void * ares_dns_pton ( const char * ipaddr , struct ares_addr * addr , size_t * out_len )
```

**Result:** Pointer to start of binary address or NULL on error.

**Call shape [`ares_dns_pton`](../net.lm2#L5931):**

```lm2
net\dns\cares\ares_dns_pton(input_ipaddr input_addr input_out_len)
```

**C implementation:** [ares_hosts_file.c:103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_hosts_file.c&lang=en#line-103)

Source: [ares_dns_record.h:487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-487) · [LMX adapter: net.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5919) · [ares_dns_record.h:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-497) · [LMX adapter: net.lm2:5919](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5919)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1ad890c4da890955"></a>
## `ares_dns_rcode_tostr`

Convert DNS response code as string to from ares_dns_rcode_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rcode` | `ares_dns_rcode_t` | [in] Response code to convert |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rcode_tostr ( ares_dns_rcode_t rcode )
```

**Result:** ARES_TRUE on success

**Call shape [`ares_dns_rcode_tostr`](../net.lm2#L5584):**

```lm2
net\dns\cares\ares_dns_rcode_tostr(input_rcode)
```

**C implementation:** [ares_dns_mapping.c:917](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-917)

Source: [ares_dns_record.h:480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-480) · [LMX adapter: net.lm2:5577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5577) · [ares_dns_record.h:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-485) · [LMX adapter: net.lm2:5577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5577)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b3d075c874774e31"></a>
## `ares_dns_rec_type_fromstr`

Convert DNS record type as string to ares_dns_rec_type_t

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `qtype` | `@ares_dns_rec_type_t` | [out] Pointer passed by reference to write record type |
| `str` | `const: @char` | [in] String to convert |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rec_type_fromstr ( ares_dns_rec_type_t * qtype , const char * str )
```

**Result:** ARES_TRUE on success

**Call shape [`ares_dns_rec_type_fromstr`](../net.lm2#L6403):**

```lm2
net\dns\cares\ares_dns_rec_type_fromstr(input_qtype input_str)
```

**C implementation:** [ares_dns_mapping.c:707](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-707)

Source: [ares_dns_record.h:470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-470) · [LMX adapter: net.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6394) · [ares_dns_record.h:476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-476) · [LMX adapter: net.lm2:6394](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6394)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_49cb5484744d2db5"></a>
## `ares_dns_rec_type_tostr`

String representation of DNS Record Type

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] DNS Record Type |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rec_type_tostr ( ares_dns_rec_type_t type )
```

**Result:** string

**Call shape [`ares_dns_rec_type_tostr`](../net.lm2#L5606):**

```lm2
net\dns\cares\ares_dns_rec_type_tostr(input_type)
```

**C implementation:** [ares_dns_mapping.c:204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-204)

Source: [ares_dns_record.h:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-426) · [LMX adapter: net.lm2:5599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5599) · [ares_dns_record.h:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-431) · [LMX adapter: net.lm2:5599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5599)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d7c7020a8feffb51"></a>
## `ares_dns_record_create`

Create a new DNS record object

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

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_create`](../net.lm2#L7013):**

```lm2
net\dns\cares\ares_dns_record_create(input_dnsrec input_id input_flags input_opcode input_rcode)
```

<a id="worked-capi_d7c7020a8feffb51"></a>
**LMX example · `ares_dns_record_create`**

Call `ares_dns_record_create` once and compare the status with the one expected for this case.

```lm2
net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_create(dnsrec id flags opcode rcode)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [ares_dns_record.c:52](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-52)

Source: [ares_dns_record.h:575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-575) · [LMX adapter: net.lm2:6996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6996) · [ares_dns_record.h:587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-587) · [LMX adapter: net.lm2:6996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6996)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a08efdb6d63d01c"></a>
## `ares_dns_record_destroy`

Destroy a DNS record object

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |

```c
CARES_EXTERN void ares_dns_record_destroy ( ares_dns_record_t * dnsrec )
```

**Native result:** `void`.

**Call shape [`ares_dns_record_destroy`](../net.lm2#L7139):**

```lm2
net\dns\cares\ares_dns_record_destroy(input_dnsrec)
```

<a id="worked-capi_3a08efdb6d63d01c"></a>
**LMX example · `ares_dns_record_destroy`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    net\dns\cares\ares_dns_record_destroy(dnsrec)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `ares_dns_record_destroy`.

**C implementation:** [ares_dns_record.c:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-223)

Source: [ares_dns_record.h:593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-593) · [LMX adapter: net.lm2:7134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7134) · [ares_dns_record.h:597](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-597) · [LMX adapter: net.lm2:7134](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7134)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e2c34a778b222905"></a>
## `ares_dns_record_duplicate`

Duplicate a complete DNS message. This does not copy internal members (such as the ttl decrement capability).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Pointer to initialized and filled DNS record object. |

**LMX result type:** `@ares_dns_record_t`.

```c
CARES_EXTERN ares_dns_record_t * ares_dns_record_duplicate ( const ares_dns_record_t * dnsrec )
```

**Result:** duplicated DNS record object, or NULL on out of memory.

**Call shape [`ares_dns_record_duplicate`](../net.lm2#L7195):**

```lm2
net\dns\cares\ares_dns_record_duplicate(input_dnsrec)
```

**C implementation:** [ares_dns_record.c:1695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1695)

Source: [ares_dns_record.h:1104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1104) · [LMX adapter: net.lm2:7188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7188) · [ares_dns_record.h:1111](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1111) · [LMX adapter: net.lm2:7188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d64466ec580d39c"></a>
## `ares_dns_record_get_flags`

Get the DNS Record Flags

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_flags ( const ares_dns_record_t * dnsrec )
```

**Result:** One or more \ares_dns_flags_t

**Call shape [`ares_dns_record_get_flags`](../net.lm2#L7217):**

```lm2
net\dns\cares\ares_dns_record_get_flags(input_dnsrec)
```

**C implementation:** [ares_dns_record.c:109](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-109)

Source: [ares_dns_record.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-616) · [LMX adapter: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210) · [ares_dns_record.h:622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-622) · [LMX adapter: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fbe2e96ca80ea351"></a>
## `ares_dns_record_get_id`

Get the DNS Query ID

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_record_get_id ( const ares_dns_record_t * dnsrec )
```

**Result:** DNS query id

**Call shape [`ares_dns_record_get_id`](../net.lm2#L7224):**

```lm2
net\dns\cares\ares_dns_record_get_id(input_dnsrec)
```

**C implementation:** [ares_dns_record.c:92](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-92)

Source: [ares_dns_record.h:599](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-599) · [LMX adapter: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210) · [ares_dns_record.h:605](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-605) · [LMX adapter: net.lm2:7210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7210)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25afe6be428f43fe"></a>
## `ares_dns_record_get_opcode`

Get the DNS Record OpCode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ares_dns_opcode_t`.

```c
CARES_EXTERN ares_dns_opcode_t ares_dns_record_get_opcode ( const ares_dns_record_t * dnsrec )
```

**Result:** opcode

**Call shape [`ares_dns_record_get_opcode`](../net.lm2#L7173):**

```lm2
net\dns\cares\ares_dns_record_get_opcode(input_dnsrec)
```

**C implementation:** [ares_dns_record.c:117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-117)

Source: [ares_dns_record.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-624) · [LMX adapter: net.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7166) · [ares_dns_record.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-630) · [LMX adapter: net.lm2:7166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7166)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11b9d00c9dbfb9d6"></a>
## `ares_dns_record_get_rcode`

Get the DNS Record RCode

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `ares_dns_rcode_t`.

```c
CARES_EXTERN ares_dns_rcode_t ares_dns_record_get_rcode ( const ares_dns_record_t * dnsrec )
```

**Result:** rcode

**Call shape [`ares_dns_record_get_rcode`](../net.lm2#L7184):**

```lm2
net\dns\cares\ares_dns_record_get_rcode(input_dnsrec)
```

**C implementation:** [ares_dns_record.c:125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-125)

Source: [ares_dns_record.h:632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-632) · [LMX adapter: net.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7177) · [ares_dns_record.h:638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-638) · [LMX adapter: net.lm2:7177](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8f93739099bd771c"></a>
## `ares_dns_record_query_add`

Add a query to the DNS Record. Typically a record will have only 1 query. Most DNS servers will reject queries with more than 1 question.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `name` | `const: @char` | [in] Name/Hostname of request |
| `qtype` | `ares_dns_rec_type_t` | [in] Type of query |
| `qclass` | `ares_dns_class_t` | [in] Class of query (typically ARES_CLASS_IN) |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_add ( ares_dns_record_t * dnsrec , const char * name , ares_dns_rec_type_t qtype , ares_dns_class_t qclass )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_add`](../net.lm2#L6453):**

```lm2
net\dns\cares\ares_dns_record_query_add(input_dnsrec input_name input_qtype input_qclass)
```

**C implementation:** [ares_dns_record.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-252)

Source: [ares_dns_record.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-640) · [LMX adapter: net.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6439) · [ares_dns_record.h:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-649) · [LMX adapter: net.lm2:6439](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6439)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4218afbeac84ae3a"></a>
## `ares_dns_record_query_cnt`

Get the count of queries in the DNS Record

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_query_cnt ( const ares_dns_record_t * dnsrec )
```

**Result:** count of queries

**Call shape [`ares_dns_record_query_cnt`](../net.lm2#L7206):**

```lm2
net\dns\cares\ares_dns_record_query_cnt(input_dnsrec)
```

<a id="worked-capi_4218afbeac84ae3a"></a>
**LMX example · `ares_dns_record_query_cnt`**

Compare the result of `ares_dns_record_query_cnt` with a reference value `expected` of the same type.

```lm2
size_t: observed := net\dns\cares\ares_dns_record_query_cnt(dnsrec)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [ares_dns_record.c:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-244)

Source: [ares_dns_record.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-680) · [LMX adapter: net.lm2:7199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7199) · [ares_dns_record.h:685](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-685) · [LMX adapter: net.lm2:7199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7199)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_feb5df27859f4cd1"></a>
## `ares_dns_record_query_get`

Get the data about the query at the provided index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |
| `idx` | `size_t` | [in] Index of query |
| `name` | `const: @@char` | [out] Optional.  Returns name, may pass NULL if not desired. This pointer will be invalided by any call to ares_dns_record_query_set_name(). |
| `qtype` | `@ares_dns_rec_type_t` | [out] Optional.  Returns record type, may pass NULL. |
| `qclass` | `@ares_dns_class_t` | [out] Optional.  Returns class, may pass NULL. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_get ( const ares_dns_record_t * dnsrec , size_t idx , const char * * name , ares_dns_rec_type_t * qtype , ares_dns_class_t * qclass )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_get`](../net.lm2#L6781):**

```lm2
net\dns\cares\ares_dns_record_query_get(input_dnsrec input_idx input_name input_qtype input_qclass)
```

**C implementation:** [ares_dns_record.c:323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-323)

Source: [ares_dns_record.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-687) · [LMX adapter: net.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6765) · [ares_dns_record.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-698) · [LMX adapter: net.lm2:6765](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6765)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7b3036322d12205c"></a>
## `ares_dns_record_query_set_name`

Replace the question name with a new name. This may be used when performing a search with aliases.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `idx` | `size_t` | [in] Index of question (typically 0) |
| `name` | `const: @char` | [in] Name to use as replacement. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_query_set_name ( ares_dns_record_t * dnsrec , size_t idx , const char * name )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_set_name`](../net.lm2#L6486):**

```lm2
net\dns\cares\ares_dns_record_query_set_name(input_dnsrec input_idx input_name)
```

<a id="worked-capi_7b3036322d12205c"></a>
**LMX example · `ares_dns_record_query_set_name`**

Call `ares_dns_record_query_set_name` once and compare the status with the one expected for this case.

```lm2
net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_query_set_name(dnsrec idx name)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

<details>
<summary>Details from the library documentation</summary>

Note that this will invalidate the name pointer returned from
ares_dns_record_query_get().

</details>

**C implementation:** [ares_dns_record.c:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-283)

Source: [ares_dns_record.h:654](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-654) · [LMX adapter: net.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6475) · [ares_dns_record.h:665](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-665) · [LMX adapter: net.lm2:6475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6475)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e1adc67dd016803f"></a>
## `ares_dns_record_query_set_type`

Replace the question type with a different type. This may be used when needing to query more than one address class (e.g. A and AAAA)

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

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_query_set_type`](../net.lm2#L6470):**

```lm2
net\dns\cares\ares_dns_record_query_set_type(input_dnsrec input_idx input_qtype)
```

<a id="worked-capi_e1adc67dd016803f"></a>
**LMX example · `ares_dns_record_query_set_type`**

Call `ares_dns_record_query_set_type` once and compare the status with the one expected for this case.

```lm2
net\dns\cares\ares_status_t: observed := net\dns\cares\ares_dns_record_query_set_type(dnsrec idx qtype)
int: matched := observed = expectedStatus
```

Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

**C implementation:** [ares_dns_record.c:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-306)

Source: [ares_dns_record.h:669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-669) · [LMX adapter: net.lm2:6458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6458) · [ares_dns_record.h:677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-677) · [LMX adapter: net.lm2:6458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6458)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_78cd562107992c9e"></a>
## `ares_dns_record_rr_add`

Add a Resource Record to the DNS Record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr_out` | `@@ares_dns_rr_t` | [out] Pointer to created resource record.  This pointer is owned by the DNS record itself, this is just made available to facilitate adding RR-specific fields. |
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section to add resource record to |
| `name` | `const: @char` | [in] Resource Record name/hostname |
| `type` | `ares_dns_rec_type_t` | [in] Record Type |
| `rclass` | `ares_dns_class_t` | [in] Class |
| `ttl` | `uint` | [in] TTL |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_record_rr_add ( ares_dns_rr_t * * rr_out , ares_dns_record_t * dnsrec , ares_dns_section_t sect , const char * name , ares_dns_rec_type_t type , ares_dns_class_t rclass , unsigned int ttl )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_record_rr_add`](../net.lm2#L7038):**

```lm2
net\dns\cares\ares_dns_record_rr_add(input_rr_out input_dnsrec input_sect input_name input_type input_rclass input_ttl)
```

**C implementation:** [ares_dns_record.c:396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-396)

Source: [ares_dns_record.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-712) · [LMX adapter: net.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7018) · [ares_dns_record.h:725](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-725) · [LMX adapter: net.lm2:7018](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7018)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93fa1976bf4969f0"></a>
## `ares_dns_record_rr_cnt`

Get the count of Resource Records in the provided section

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section.  ARES_SECTION_ANSWER is most used. |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_record_rr_cnt ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect )
```

**Result:** count of resource records.

**Call shape [`ares_dns_record_rr_cnt`](../net.lm2#L6727):**

```lm2
net\dns\cares\ares_dns_record_rr_cnt(input_dnsrec input_sect)
```

**C implementation:** [ares_dns_record.c:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-349)

Source: [ares_dns_record.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-702) · [LMX adapter: net.lm2:6718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6718) · [ares_dns_record.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-708) · [LMX adapter: net.lm2:6718](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6718)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_358a6f7ab279bd96"></a>
## `ares_dns_record_rr_del`

Remove the resource record based on the section and index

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

**Result:** ARES_SUCCESS on success, otherwise an error code.

**Call shape [`ares_dns_record_rr_del`](../net.lm2#L6419):**

```lm2
net\dns\cares\ares_dns_record_rr_del(input_dnsrec input_sect input_idx)
```

**C implementation:** [ares_dns_record.c:450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-450)

Source: [ares_dns_record.h:753](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-753) · [LMX adapter: net.lm2:6408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6408) · [ares_dns_record.h:760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-760) · [LMX adapter: net.lm2:6408](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6408)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7945c9ae1a81faf1"></a>
## `ares_dns_record_rr_get`

Fetch a writable resource record based on the section and index.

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

**Result:** NULL on misuse, otherwise a writable pointer to the resource record

**Call shape [`ares_dns_record_rr_get`](../net.lm2#L6434):**

```lm2
net\dns\cares\ares_dns_record_rr_get(input_dnsrec input_sect input_idx)
```

**C implementation:** [ares_dns_record.c:474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-474)

Source: [ares_dns_record.h:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-730) · [LMX adapter: net.lm2:6423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6423) · [ares_dns_record.h:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-737) · [LMX adapter: net.lm2:6423](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6423)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c2cd2732de18ff7f"></a>
## `ares_dns_record_rr_get_const`

Fetch a non-writeable resource record based on the section and index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Initialized record object |
| `sect` | `ares_dns_section_t` | [in] Section for resource record |
| `idx` | `size_t` | [in] Index of resource record in section |

**LMX result type:** `const: @ares_dns_rr_t`.

```c
CARES_EXTERN const ares_dns_rr_t * ares_dns_record_rr_get_const ( const ares_dns_record_t * dnsrec , ares_dns_section_t sect , size_t idx )
```

**Result:** NULL on misuse, otherwise a const pointer to the resource record

**Call shape [`ares_dns_record_rr_get_const`](../net.lm2#L6743):**

```lm2
net\dns\cares\ares_dns_record_rr_get_const(input_dnsrec input_sect input_idx)
```

**C implementation:** [ares_dns_record.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-499)

Source: [ares_dns_record.h:741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-741) · [LMX adapter: net.lm2:6732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6732) · [ares_dns_record.h:749](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-749) · [LMX adapter: net.lm2:6732](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6732)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_94a9d522015c7d62"></a>
## `ares_dns_record_set_id`

Overwrite the DNS query id

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `@ares_dns_record_t` | [in] Initialized record object |
| `id` | `ushort` | [in] DNS query id |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_record_set_id ( ares_dns_record_t * dnsrec , unsigned short id )
```

**Result:** ARES_TRUE on success, ARES_FALSE on usage error

**Call shape [`ares_dns_record_set_id`](../net.lm2#L6500):**

```lm2
net\dns\cares\ares_dns_record_set_id(input_dnsrec input_id)
```

<a id="worked-capi_94a9d522015c7d62"></a>
**LMX example · `ares_dns_record_set_id`**

Collect the inputs of `ares_dns_record_set_id` in one method description.

```lm2
ReadAresDnsRecordSetId:
    @net\dns\cares\ares_dns_record_t: dnsrec
    ushort: id
    return: net\dns\cares\ares_bool_t
    run:
        return: net\dns\cares\ares_dns_record_set_id(dnsrec id)
```

Calling `run` yields a `ares_bool_t` value that another method of the same input type can receive.

**C implementation:** [ares_dns_record.c:100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-100)

Source: [ares_dns_record.h:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-607) · [LMX adapter: net.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6491) · [ares_dns_record.h:613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-613) · [LMX adapter: net.lm2:6491](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6491)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6da5cbfe3dd8e37a"></a>
## `ares_dns_rr_add_abin`

Add binary array value (ABINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value will Be added as the last element in the array.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `const: @uchar` | [in] Pointer to binary data. |
| `len` | `size_t` | [in] Length of binary data |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_add_abin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_add_abin`](../net.lm2#L6536):**

```lm2
net\dns\cares\ares_dns_rr_add_abin(input_dns_rr input_key input_val input_len)
```

**C implementation:** [ares_dns_record.c:925](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-925)

Source: [ares_dns_record.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-879) · [LMX adapter: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522) · [ares_dns_record.h:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-889) · [LMX adapter: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4e765215250b1c0"></a>
## `ares_dns_rr_del_abin`

Delete binary array value (ABINP) data for specified resource record and key by specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. The value at the index will be deleted.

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

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_del_abin`](../net.lm2#L6598):**

```lm2
net\dns\cares\ares_dns_rr_del_abin(input_dns_rr input_key input_idx)
```

**C implementation:** [ares_dns_record.c:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-908)

Source: [ares_dns_record.h:894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-894) · [LMX adapter: net.lm2:6586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6586) · [ares_dns_record.h:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-903) · [LMX adapter: net.lm2:6586](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6586)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_777c43a0f5fc5d04"></a>
## `ares_dns_rr_del_opt_byid`

Delete the option for the RR by id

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

**Result:** ARES_SUCCESS if removed, ARES_ENOTFOUND if not found

**Call shape [`ares_dns_rr_del_opt_byid`](../net.lm2#L6648):**

```lm2
net\dns\cares\ares_dns_rr_del_opt_byid(input_dns_rr input_key input_opt)
```

**C implementation:** [ares_dns_record.c:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1459)

Source: [ares_dns_record.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-922) · [LMX adapter: net.lm2:6637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6637) · [ares_dns_record.h:929](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-929) · [LMX adapter: net.lm2:6637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6637)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8fbd989b9fbc671a"></a>
## `ares_dns_rr_get_abin`

Retrieve a pointer to the binary array data from the specified index. Can only be used on keys with datatype ARES_DATATYPE_ABINP. If ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length. If want all array membersconcatenated, may use ares_dns_rr_get_bin() instead.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `idx` | `size_t` | [in] Index of value to retrieve |
| `len` | `@size_t` | [out] Length of binary data returned |

**LMX result type:** `const: @uchar`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_abin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , size_t * len )
```

**Result:** pointer binary data or NULL on error

**Call shape [`ares_dns_rr_get_abin`](../net.lm2#L6942):**

```lm2
net\dns\cares\ares_dns_rr_get_abin(input_dns_rr input_key input_idx input_len)
```

**C implementation:** [ares_dns_record.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-890)

Source: [ares_dns_record.h:1017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1017) · [LMX adapter: net.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6927) · [ares_dns_record.h:1030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1030) · [LMX adapter: net.lm2:6927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6927)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8a052f9607f2f9ec"></a>
## `ares_dns_rr_get_abin_cnt`

Retrieve the count of the array of stored binary values. Can only be used on keys with datatype ARES_DATATYPE_ABINP.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_abin_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** count of values

**Call shape [`ares_dns_rr_get_abin_cnt`](../net.lm2#L6836):**

```lm2
net\dns\cares\ares_dns_rr_get_abin_cnt(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:873](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-873)

Source: [ares_dns_record.h:1007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1007) · [LMX adapter: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826) · [ares_dns_record.h:1014](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1014) · [LMX adapter: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2204be01d024ac10"></a>
## `ares_dns_rr_get_addr`

Retrieve a pointer to the ipv4 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `const: @struct_in_addr`.

```c
CARES_EXTERN const struct in_addr * ares_dns_rr_get_addr ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** pointer to ipv4 address or NULL on error

**Call shape [`ares_dns_rr_get_addr`](../net.lm2#L6822):**

```lm2
net\dns\cares\ares_dns_rr_get_addr(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:748](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-748)

Source: [ares_dns_record.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-933) · [LMX adapter: net.lm2:6813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6813) · [ares_dns_record.h:941](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-941) · [LMX adapter: net.lm2:6813](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6813)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d0a7c50d45265781"></a>
## `ares_dns_rr_get_addr6`

Retrieve a pointer to the ipv6 address. Can only be used on keys with datatype ARES_DATATYPE_INADDR6.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `const: @struct_ares_in6_addr`.

```c
CARES_EXTERN const struct ares_in6_addr * ares_dns_rr_get_addr6 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** pointer to ipv6 address or NULL on error

**Call shape [`ares_dns_rr_get_addr6`](../net.lm2#L6809):**

```lm2
net\dns\cares\ares_dns_rr_get_addr6(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-765)

Source: [ares_dns_record.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-943) · [LMX adapter: net.lm2:6800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6800) · [ares_dns_record.h:951](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-951) · [LMX adapter: net.lm2:6800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6800)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c8514c8a7bc40dc7"></a>
## `ares_dns_rr_get_bin`

Retrieve a pointer to the binary data. Can only be used on keys with datatype ARES_DATATYPE_BIN, ARES_DATATYPE_BINP, or ARES_DATATYPE_ABINP. If BINP or ABINP, the data is guaranteed to have a NULL terminator which is NOT included in the length.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `len` | `@size_t` | [out] Length of binary data returned |

**LMX result type:** `const: @uchar`.

```c
CARES_EXTERN const unsigned char * ares_dns_rr_get_bin ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t * len )
```

**Result:** pointer binary data or NULL on error

**Call shape [`ares_dns_rr_get_bin`](../net.lm2#L6901):**

```lm2
net\dns\cares\ares_dns_rr_get_bin(input_dns_rr input_key input_len)
```

**C implementation:** [ares_dns_record.c:833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-833)

Source: [ares_dns_record.h:993](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-993) · [LMX adapter: net.lm2:6888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6888) · [ares_dns_record.h:1004](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1004) · [LMX adapter: net.lm2:6888](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6888)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1a51fa52f61f403b"></a>
## `ares_dns_rr_get_class`

Retrieve the resource record class

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `ares_dns_class_t`.

```c
CARES_EXTERN ares_dns_class_t ares_dns_rr_get_class ( const ares_dns_rr_t * rr )
```

**Result:** class

**Call shape [`ares_dns_rr_get_class`](../net.lm2#L7236):**

```lm2
net\dns\cares\ares_dns_rr_get_class(input_rr)
```

**C implementation:** [ares_dns_record.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-521)

Source: [ares_dns_record.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-779) · [LMX adapter: net.lm2:7229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7229) · [ares_dns_record.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-784) · [LMX adapter: net.lm2:7229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7229)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_85f538d133a7931c"></a>
## `ares_dns_rr_get_keys`

Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `ares_dns_rec_type_t` | [in] Record Type |
| `cnt` | `@size_t` | [out] Number of keys returned |

**LMX result type:** `const: @ares_dns_rr_key_t`.

```c
CARES_EXTERN const ares_dns_rr_key_t * ares_dns_rr_get_keys ( ares_dns_rec_type_t type , size_t * cnt )
```

**Result:** array of keys associated with Resource Record

**Call shape [`ares_dns_rr_get_keys`](../net.lm2#L5885):**

```lm2
net\dns\cares\ares_dns_rr_get_keys(input_type input_cnt)
```

**C implementation:** [ares_dns_mapping.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-603)

Source: [ares_dns_record.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-530) · [LMX adapter: net.lm2:5876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5876) · [ares_dns_record.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-538) · [LMX adapter: net.lm2:5876](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5876)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4868370ad7e232c1"></a>
## `ares_dns_rr_get_name`

Retrieve the resource record Name/Hostname

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rr_get_name ( const ares_dns_rr_t * rr )
```

**Result:** Name

**Call shape [`ares_dns_rr_get_name`](../net.lm2#L7258):**

```lm2
net\dns\cares\ares_dns_rr_get_name(input_rr)
```

**C implementation:** [ares_dns_record.c:505](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-505)

Source: [ares_dns_record.h:765](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-765) · [LMX adapter: net.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7251) · [ares_dns_record.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-770) · [LMX adapter: net.lm2:7251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7251)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f9aed0058419a873"></a>
## `ares_dns_rr_get_opt`

Retrieve the option for the RR by index.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `idx` | `size_t` | [in] Index of option record |
| `val` | `const: @@uchar` | [out] Optional. Pointer passed by reference to hold value. Options may not have values.  Value if returned is guaranteed to be NULL terminated, however in most cases it is not printable. |
| `val_len` | `@size_t` | [out] Optional. Pointer passed by reference to hold value length. |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_opt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , size_t idx , const unsigned char * * val , size_t * val_len )
```

**Result:** option key/id on success, 65535 on misuse.

**Call shape [`ares_dns_rr_get_opt`](../net.lm2#L6922):**

```lm2
net\dns\cares\ares_dns_rr_get_opt(input_dns_rr input_key input_idx input_val input_val_len)
```

**C implementation:** [ares_dns_record.c:1018](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1018)

Source: [ares_dns_record.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1043) · [LMX adapter: net.lm2:6906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6906) · [ares_dns_record.h:1057](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1057) · [LMX adapter: net.lm2:6906](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6906)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68caaf0ae8f9f305"></a>
## `ares_dns_rr_get_opt_byid`

Retrieve the option for the RR by the option key/id.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `opt` | `ushort` | [in] Option record key id (this is not the index). |
| `val` | `const: @@uchar` | [out] Optional. Pointer passed by reference to hold value. Options may not have values. Value if returned is guaranteed to be NULL terminated, however in most cases it is not printable. |
| `val_len` | `@size_t` | [out] Optional. Pointer passed by reference to hold value length. |

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_dns_rr_get_opt_byid ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * * val , size_t * val_len )
```

**Result:** ARES_TRUE on success, ARES_FALSE on misuse.

**Call shape [`ares_dns_rr_get_opt_byid`](../net.lm2#L6963):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_byid(input_dns_rr input_key input_opt input_val input_val_len)
```

**C implementation:** [ares_dns_record.c:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1056)

Source: [ares_dns_record.h:1060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1060) · [LMX adapter: net.lm2:6947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6947) · [ares_dns_record.h:1073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1073) · [LMX adapter: net.lm2:6947](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6947)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_70f991f790b56231"></a>
## `ares_dns_rr_get_opt_cnt`

Retrieve the number of options stored for the RR.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_dns_rr_get_opt_cnt ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** count, or 0 if none.

**Call shape [`ares_dns_rr_get_opt_cnt`](../net.lm2#L6844):**

```lm2
net\dns\cares\ares_dns_rr_get_opt_cnt(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1001)

Source: [ares_dns_record.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1034) · [LMX adapter: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826) · [ares_dns_record.h:1040](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1040) · [LMX adapter: net.lm2:6826](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6826)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a4adb4b74aeb9a31"></a>
## `ares_dns_rr_get_str`

Retrieve a pointer to the string. Can only be used on keys with datatype ARES_DATATYPE_STR and ARES_DATATYPE_NAME.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rr_get_str ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** pointer string or NULL on error

**Call shape [`ares_dns_rr_get_str`](../net.lm2#L6796):**

```lm2
net\dns\cares\ares_dns_rr_get_str(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-983)

Source: [ares_dns_record.h:953](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-953) · [LMX adapter: net.lm2:6786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6786) · [ares_dns_record.h:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-960) · [LMX adapter: net.lm2:6786](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6786)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4226932c0c050588"></a>
## `ares_dns_rr_get_ttl`

Retrieve the resource record TTL

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_ttl ( const ares_dns_rr_t * rr )
```

**Result:** TTL

**Call shape [`ares_dns_rr_get_ttl`](../net.lm2#L7269):**

```lm2
net\dns\cares\ares_dns_rr_get_ttl(input_rr)
```

<a id="worked-capi_4226932c0c050588"></a>
**LMX example · `ares_dns_rr_get_ttl`**

Compare the result of `ares_dns_rr_get_ttl` with a reference value `expected` of the same type.

```lm2
uint: observed := net\dns\cares\ares_dns_rr_get_ttl(rr)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [ares_dns_record.c:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-529)

Source: [ares_dns_record.h:786](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-786) · [LMX adapter: net.lm2:7262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7262) · [ares_dns_record.h:791](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-791) · [LMX adapter: net.lm2:7262](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7262)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f70f85b99395bb80"></a>
## `ares_dns_rr_get_type`

Retrieve the resource record type

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |

**LMX result type:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_get_type ( const ares_dns_rr_t * rr )
```

**Result:** type

**Call shape [`ares_dns_rr_get_type`](../net.lm2#L7247):**

```lm2
net\dns\cares\ares_dns_rr_get_type(input_rr)
```

**C implementation:** [ares_dns_record.c:513](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-513)

Source: [ares_dns_record.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-772) · [LMX adapter: net.lm2:7240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7240) · [ares_dns_record.h:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-777) · [LMX adapter: net.lm2:7240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7240)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_68cb4a1d8764fbf1"></a>
## `ares_dns_rr_get_u16`

Retrieve an 16bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U16.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `ushort`.

```c
CARES_EXTERN unsigned short ares_dns_rr_get_u16 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** 16bit unsigned integer

**Call shape [`ares_dns_rr_get_u16`](../net.lm2#L6883):**

```lm2
net\dns\cares\ares_dns_rr_get_u16(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:799](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-799)

Source: [ares_dns_record.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-973) · [LMX adapter: net.lm2:6874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6874) · [ares_dns_record.h:980](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-980) · [LMX adapter: net.lm2:6874](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6874)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_93ce5fc85bf98ea8"></a>
## `ares_dns_rr_get_u32`

Retrieve an 32bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U32.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `uint`.

```c
CARES_EXTERN unsigned int ares_dns_rr_get_u32 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** 32bit unsigned integer

**Call shape [`ares_dns_rr_get_u32`](../net.lm2#L6870):**

```lm2
net\dns\cares\ares_dns_rr_get_u32(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-816)

Source: [ares_dns_record.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-983) · [LMX adapter: net.lm2:6861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6861) · [ares_dns_record.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-990) · [LMX adapter: net.lm2:6861](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6861)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4fdc58ba6fd48bd9"></a>
## `ares_dns_rr_get_u8`

Retrieve an 8bit unsigned integer. Can only be used on keys with datatype ARES_DATATYPE_U8.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `const: @ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |

**LMX result type:** `uchar`.

```c
CARES_EXTERN unsigned char ares_dns_rr_get_u8 ( const ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key )
```

**Result:** 8bit unsigned integer

**Call shape [`ares_dns_rr_get_u8`](../net.lm2#L6857):**

```lm2
net\dns\cares\ares_dns_rr_get_u8(input_dns_rr input_key)
```

**C implementation:** [ares_dns_record.c:782](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-782)

Source: [ares_dns_record.h:963](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-963) · [LMX adapter: net.lm2:6848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6848) · [ares_dns_record.h:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-970) · [LMX adapter: net.lm2:6848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6848)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f99422192939846c"></a>
## `ares_dns_rr_key_datatype`

Retrieve the datatype associated with a Resource Record key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Resource Record Key |

**LMX result type:** `ares_dns_datatype_t`.

```c
CARES_EXTERN ares_dns_datatype_t ares_dns_rr_key_datatype ( ares_dns_rr_key_t key )
```

**Result:** datatype

**Call shape [`ares_dns_rr_key_datatype`](../net.lm2#L5638):**

```lm2
net\dns\cares\ares_dns_rr_key_datatype(input_key)
```

**C implementation:** [ares_dns_mapping.c:466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-466)

Source: [ares_dns_record.h:540](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-540) · [LMX adapter: net.lm2:5631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5631) · [ares_dns_record.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-546) · [LMX adapter: net.lm2:5631](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5631)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e0cb70d9a0b6cc87"></a>
## `ares_dns_rr_key_to_rec_type`

Retrieve the DNS Resource Record type associated with a Resource Record key.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] Resource Record Key |

**LMX result type:** `ares_dns_rec_type_t`.

```c
CARES_EXTERN ares_dns_rec_type_t ares_dns_rr_key_to_rec_type ( ares_dns_rr_key_t key )
```

**Result:** DNS Resource Record Type

**Call shape [`ares_dns_rr_key_to_rec_type`](../net.lm2#L5649):**

```lm2
net\dns\cares\ares_dns_rr_key_to_rec_type(input_key)
```

**C implementation:** [ares_dns_mapping.c:191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-191)

Source: [ares_dns_record.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-548) · [LMX adapter: net.lm2:5642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5642) · [ares_dns_record.h:554](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-554) · [LMX adapter: net.lm2:5642](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5642)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c128aed7d890fa57"></a>
## `ares_dns_rr_key_tostr`

String representation of DNS Resource Record Parameter

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record parameter |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_rr_key_tostr ( ares_dns_rr_key_t key )
```

**Result:** string

**Call shape [`ares_dns_rr_key_tostr`](../net.lm2#L5660):**

```lm2
net\dns\cares\ares_dns_rr_key_tostr(input_key)
```

**C implementation:** [ares_dns_mapping.c:285](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-285)

Source: [ares_dns_record.h:447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-447) · [LMX adapter: net.lm2:5653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5653) · [ares_dns_record.h:452](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-452) · [LMX adapter: net.lm2:5653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5653)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ea14c86843b97f38"></a>
## `ares_dns_rr_set_addr`

Set ipv4 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `addr` | `const: @struct_in_addr` | [in] Pointer to ipv4 address to use. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct in_addr * addr )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_addr`](../net.lm2#L6581):**

```lm2
net\dns\cares\ares_dns_rr_set_addr(input_dns_rr input_key input_addr)
```

**C implementation:** [ares_dns_record.c:1105](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1105)

Source: [ares_dns_record.h:793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-793) · [LMX adapter: net.lm2:6569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6569) · [ares_dns_record.h:801](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-801) · [LMX adapter: net.lm2:6569](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6569)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e8a43ab044c688a9"></a>
## `ares_dns_rr_set_addr6`

Set ipv6 address data type for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_INADDR6

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `addr` | `const: @struct_ares_in6_addr` | [in] Pointer to ipv6 address to use. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_addr6 ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const struct ares_in6_addr * addr )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_addr6`](../net.lm2#L6564):**

```lm2
net\dns\cares\ares_dns_rr_set_addr6(input_dns_rr input_key input_addr)
```

**C implementation:** [ares_dns_record.c:1123](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1123)

Source: [ares_dns_record.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-805) · [LMX adapter: net.lm2:6552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6552) · [ares_dns_record.h:814](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-814) · [LMX adapter: net.lm2:6552](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6552)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6ff1a0624ffafe35"></a>
## `ares_dns_rr_set_bin`

Set binary (BIN or BINP) data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_BIN or ARES_DATATYPE_BINP.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `const: @uchar` | [in] Pointer to binary data. |
| `len` | `size_t` | [in] Length of binary data |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_bin ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const unsigned char * val , size_t len )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_bin`](../net.lm2#L6547):**

```lm2
net\dns\cares\ares_dns_rr_set_bin(input_dns_rr input_key input_val input_len)
```

**C implementation:** [ares_dns_record.c:1242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1242)

Source: [ares_dns_record.h:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-865) · [LMX adapter: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522) · [ares_dns_record.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-874) · [LMX adapter: net.lm2:6522](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6522)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2f32d2f215d6b02f"></a>
## `ares_dns_rr_set_opt`

Set the option for the RR

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `opt` | `ushort` | [in] Option record key id. |
| `val` | `const: @uchar` | [out] Optional. Value to associate with option. |
| `val_len` | `size_t` | [out] Length of value passed. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_opt ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , unsigned short opt , const unsigned char * val , size_t val_len )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_opt`](../net.lm2#L6684):**

```lm2
net\dns\cares\ares_dns_rr_set_opt(input_dns_rr input_key input_opt input_val input_val_len)
```

**C implementation:** [ares_dns_record.c:1424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1424)

Source: [ares_dns_record.h:907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-907) · [LMX adapter: net.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6669) · [ares_dns_record.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-916) · [LMX adapter: net.lm2:6669](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6669)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8c8b5e2d0478c77e"></a>
## `ares_dns_rr_set_str`

Set string data for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_STR or ARES_DATATYPE_NAME.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dns_rr` | `@ares_dns_rr_t` | [in] Pointer to resource record |
| `key` | `ares_dns_rr_key_t` | [in] DNS Resource Record Key |
| `val` | `const: @char` | [in] Pointer to string to set. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_rr_set_str ( ares_dns_rr_t * dns_rr , ares_dns_rr_key_t key , const char * val )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_str`](../net.lm2#L6517):**

```lm2
net\dns\cares\ares_dns_rr_set_str(input_dns_rr input_key input_val)
```

**C implementation:** [ares_dns_record.c:1314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1314)

Source: [ares_dns_record.h:817](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-817) · [LMX adapter: net.lm2:6505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6505) · [ares_dns_record.h:825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-825) · [LMX adapter: net.lm2:6505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_f1f3015036ab5d79"></a>
## `ares_dns_rr_set_u16`

Set 16bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U16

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

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_u16`](../net.lm2#L6664):**

```lm2
net\dns\cares\ares_dns_rr_set_u16(input_dns_rr input_key input_val)
```

**C implementation:** [ares_dns_record.c:1160](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1160)

Source: [ares_dns_record.h:841](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-841) · [LMX adapter: net.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6652) · [ares_dns_record.h:849](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-849) · [LMX adapter: net.lm2:6652](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6652)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1d710394ee00f7a6"></a>
## `ares_dns_rr_set_u32`

Set 32bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U32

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

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_u32`](../net.lm2#L6632):**

```lm2
net\dns\cares\ares_dns_rr_set_u32(input_dns_rr input_key input_val)
```

**C implementation:** [ares_dns_record.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1178)

Source: [ares_dns_record.h:853](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-853) · [LMX adapter: net.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6620) · [ares_dns_record.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-861) · [LMX adapter: net.lm2:6620](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6620)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_394d3770ab292d20"></a>
## `ares_dns_rr_set_u8`

Set 8bit unsigned integer for specified resource record and key. Can only be used on keys with datatype ARES_DATATYPE_U8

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

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_rr_set_u8`](../net.lm2#L6615):**

```lm2
net\dns\cares\ares_dns_rr_set_u8(input_dns_rr input_key input_val)
```

**C implementation:** [ares_dns_record.c:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_record.c&lang=en#line-1142)

Source: [ares_dns_record.h:829](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-829) · [LMX adapter: net.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6603) · [ares_dns_record.h:837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-837) · [LMX adapter: net.lm2:6603](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6603)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a83a786e726ddfe5"></a>
## `ares_dns_section_tostr`

String representation of DNS Resource Record section

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `section` | `ares_dns_section_t` | [in] Section |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_dns_section_tostr ( ares_dns_section_t section )
```

**Result:** string

**Call shape [`ares_dns_section_tostr`](../net.lm2#L5692):**

```lm2
net\dns\cares\ares_dns_section_tostr(input_section)
```

**C implementation:** [ares_dns_mapping.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_mapping.c&lang=en#line-752)

Source: [ares_dns_record.h:454](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-454) · [LMX adapter: net.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5685) · [ares_dns_record.h:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-459) · [LMX adapter: net.lm2:5685](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5685)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9ee4bebf729fdf66"></a>
## `ares_dns_write`

Write a complete DNS message

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dnsrec` | `const: @ares_dns_record_t` | [in] Pointer to initialized and filled DNS record object. |
| `buf` | `@@uchar` | [out] Pointer passed by reference to be filled in with with DNS message.  Must be ares_free_string()'d by caller. |
| `buf_len` | `@size_t` | [out] Length of returned buffer containing DNS message. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_dns_write ( const ares_dns_record_t * dnsrec , unsigned char * * buf , size_t * buf_len )
```

**Result:** ARES_SUCCESS on success

**Call shape [`ares_dns_write`](../net.lm2#L6760):**

```lm2
net\dns\cares\ares_dns_write(input_dnsrec input_buf input_buf_len)
```

**C implementation:** [ares_dns_write.c:1201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Frecord%2Fares_dns_write.c&lang=en#line-1201)

Source: [ares_dns_record.h:1092](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1092) · [LMX adapter: net.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6748) · [ares_dns_record.h:1100](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares_dns_record.h&lang=en#line-1100) · [LMX adapter: net.lm2:6748](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6748)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15b5ce8c9d6d8513"></a>
## `ares_dup`

ares_dup() duplicates a channel handle with all its options and returns a new channel handle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `@@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `src` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_dup ( ares_channel_t * * dest , const ares_channel_t * src )
```

**Native result:** `int`.

**Call shape [`ares_dup`](../net.lm2#L6976):**

```lm2
net\dns\cares\ares_dup(input_dest input_src)
```

**C implementation:** [ares_init.c:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-473)

Source: [ares_init.c:471](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-471) · [ares.h:507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-507) · [LMX adapter: net.lm2:6968](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6968)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_cdc4f4f22f9795a8"></a>
## `ares_expand_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `const: @uchar` | Start of the DNS-encoded name or string inside the source packet. † |
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `s` | `@@char` | Receives the allocated decoded DNS name or string. † |
| `enclen` | `@long` | Receives the number of source-packet bytes consumed by the encoded name/string. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_expand_name ( const unsigned char * encoded , const unsigned char * abuf , int alen , char * * s , long * enclen )
```

**Native result:** `int`.

**Call shape [`ares_expand_name`](../net.lm2#L5950):**

```lm2
net\dns\cares\ares_expand_name(input_encoded input_abuf input_alen input_s input_enclen)
```

**C implementation:** [ares_expand_name.c:84](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_name.c&lang=en#line-84)

Source: [ares.h:973](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-973) · [LMX adapter: net.lm2:5936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5936)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c486dcf8191f6586"></a>
## `ares_expand_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `encoded` | `const: @uchar` | Start of the DNS-encoded name or string inside the source packet. † |
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `s` | `@@uchar` | Receives the allocated decoded DNS name or string. † |
| `enclen` | `@long` | Receives the number of source-packet bytes consumed by the encoded name/string. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_expand_string ( const unsigned char * encoded , const unsigned char * abuf , int alen , unsigned char * * s , long * enclen )
```

**Native result:** `int`.

**Call shape [`ares_expand_string`](../net.lm2#L5969):**

```lm2
net\dns\cares\ares_expand_string(input_encoded input_abuf input_alen input_s input_enclen)
```

**C implementation:** [ares_expand_string.c:93](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_expand_string.c&lang=en#line-93)

Source: [ares.h:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-977) · [LMX adapter: net.lm2:5955](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5955)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a0a0c8239d43796e"></a>
## `ares_fds`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `read_fds` | `@fd_set` | Receives the resolver sockets to monitor for the selected read/write readiness. † |
| `write_fds` | `@fd_set` | Receives the resolver sockets to monitor for the selected read/write readiness. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_fds ( const ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Call form `ares_fds`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_fds.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_fds.c&lang=en#line-30)

Source: [ares.h:906](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-906) · [LMX description: network_extra_cares.lmx:188](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-188)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1064b31d55f5f3a"></a>
## `ares_free_data`

* ares_free_data() - c-ares external API function. * * This function must be used by the application to free data memory that * has been internally allocated by some c-ares function and for which a * pointer has already been returned to the calling application. The list * of c-ares functions returning pointers that must be free'ed using this * function is: * * ares_get_servers() * ares_parse_srv_reply() * ares_parse_txt_reply()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dataptr` | `@` | c-ares result data being released. † |

```c
CARES_EXTERN void ares_free_data ( void * dataptr )
```

**Native result:** `void`.

**Call shape [`ares_free_data`](../net.lm2#L7082):**

```lm2
net\dns\cares\ares_free_data(input_dataptr)
```

**C implementation:** [ares_data.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=en#line-46)

Source: [ares_data.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_data.c&lang=en#line-32) · [ares.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1149) · [LMX adapter: net.lm2:7074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7074)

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

**Call shape [`ares_free_hostent`](../net.lm2#L7319):**

```lm2
net\dns\cares\ares_free_hostent(input_host)
```

**C implementation:** [ares_free_hostent.c:33](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_hostent.c&lang=en#line-33)

Source: [ares.h:1147](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1147) · [LMX adapter: net.lm2:7315](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7315)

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

**Call shape [`ares_free_string`](../net.lm2#L7090):**

```lm2
net\dns\cares\ares_free_string(input_str)
```

**C implementation:** [ares_free_string.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_free_string.c&lang=en#line-30)

Source: [ares.h:1145](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1145) · [LMX adapter: net.lm2:7086](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7086)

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

**Call shape [`ares_freeaddrinfo`](../net.lm2#L7300):**

```lm2
net\dns\cares\ares_freeaddrinfo(input_ai)
```

**C implementation:** [ares_freeaddrinfo.c:57](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_freeaddrinfo.c&lang=en#line-57)

Source: [ares.h:556](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-556) · [LMX adapter: net.lm2:7296](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7296)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_3a76d772a579a006"></a>
## `ares_get_servers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `@@struct_ares_addr_node` | Receives the configured DNS server-address list, including ports where requested. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers ( const ares_channel_t * channel , struct ares_addr_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Call form `ares_get_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1153)

Source: [ares.h:1191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1191) · [LMX description: network_extra_cares.lmx:193](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-193)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d9e2d1f368565667"></a>
## `ares_get_servers_csv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

**LMX result type:** `@char`.

```c
CARES_EXTERN char * ares_get_servers_csv ( const ares_channel_t * channel )
```

**Native result:** `char *`.

**Call shape [`ares_get_servers_csv`](../net.lm2#L7149):**

```lm2
net\dns\cares\ares_get_servers_csv(input_channel)
```

**C implementation:** [ares_update_servers.c:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1358)

Source: [ares.h:1189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1189) · [LMX adapter: net.lm2:7144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7144)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_de6cfc047109d74b"></a>
## `ares_get_servers_ports`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `@@struct_ares_addr_port_node` | Receives the configured DNS server-address list, including ports where requested. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int ares_get_servers_ports ( const ares_channel_t * channel , struct ares_addr_port_node * * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_get_servers_csv ) int`.

**Call form `ares_get_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1208)

Source: [ares.h:1196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1196) · [LMX description: network_extra_cares.lmx:195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_15f3c8db47e42d04"></a>
## `ares_getaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `node` | `const: @char` | Host name or address text to resolve. † |
| `service` | `const: @char` | Service name or numeric port text used with the resolved address. † |
| `hints` | `const: @struct_ares_addrinfo_hints` | Constraints on address resolution, including address family, socket type and protocol. † |
| `callback` | `ares_addrinfo_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN void ares_getaddrinfo ( ares_channel_t * channel , const char * node , const char * service , const struct ares_addrinfo_hints * hints , ares_addrinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Call shape [`ares_getaddrinfo`](../net.lm2#L6197):**

```lm2
net\dns\cares\ares_getaddrinfo(input_channel input_node input_service input_hints input_callback input_arg)
```

**C implementation:** [ares_getaddrinfo.c:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getaddrinfo.c&lang=en#line-756)

Source: [ares.h:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-551) · [LMX adapter: net.lm2:6181](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6181)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_89577fdb87e71175"></a>
## `ares_gethostbyaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `addr` | `const: @` | Binary IP address whose reverse DNS/host information is requested. † |
| `addrlen` | `int` | Length or extent of the data referenced by `addr`. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `callback` | `ares_host_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN void ares_gethostbyaddr ( ares_channel_t * channel , const void * addr , int addrlen , int family , ares_host_callback callback , void * arg )
```

**Native result:** `void`.

**Call shape [`ares_gethostbyaddr`](../net.lm2#L6245):**

```lm2
net\dns\cares\ares_gethostbyaddr(input_channel input_addr input_addrlen input_family input_callback input_arg)
```

**C implementation:** [ares_gethostbyaddr.c:108](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyaddr.c&lang=en#line-108)

Source: [ares.h:895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-895) · [LMX adapter: net.lm2:6230](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6230)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8b4dcaf574db13d7"></a>
## `ares_gethostbyname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const: @char` | DNS name whose records or host addresses are requested. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `callback` | `ares_host_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void ares_gethostbyname ( ares_channel_t * channel , const char * name , int family , ares_host_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_getaddrinfo ) void`.

**Call form `ares_gethostbyname`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_gethostbyname.c:99](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-99)

Source: [ares.h:887](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-887) · [LMX description: network_extra_cares.lmx:198](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-198)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_029ba1da4ebb3bdf"></a>
## `ares_gethostbyname_file`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const: @char` | DNS name whose records or host addresses are requested. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `host` | `@@struct_hostent` | Receives host/address information resolved from the local hosts file. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_gethostbyname_file ( ares_channel_t * channel , const char * name , int family , struct hostent * * host )
```

**Native result:** `int`.

**Call shape [`ares_gethostbyname_file`](../net.lm2#L6213):**

```lm2
net\dns\cares\ares_gethostbyname_file(input_channel input_name input_family input_host)
```

**C implementation:** [ares_gethostbyname.c:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_gethostbyname.c&lang=en#line-329)

Source: [ares.h:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-891) · [LMX adapter: net.lm2:6202](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6202)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_e9c711fad2fb8f29"></a>
## `ares_getnameinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `sa` | `const: @struct_sockaddr` | Socket address whose host and service names are requested. † |
| `salen` | `ares_socklen_t` | Length or extent of the data referenced by `sa`. † |
| `flags` | `int` | Name-information lookup flags controlling numeric names and required host/service resolution. † |
| `callback` | `ares_nameinfo_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN void ares_getnameinfo ( ares_channel_t * channel , const struct sockaddr * sa , ares_socklen_t salen , int flags , ares_nameinfo_callback callback , void * arg )
```

**Native result:** `void`.

**Call shape [`ares_getnameinfo`](../net.lm2#L6362):**

```lm2
net\dns\cares\ares_getnameinfo(input_channel input_sa input_salen input_flags input_callback input_arg)
```

**C implementation:** [ares_getnameinfo.c:188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_getnameinfo.c&lang=en#line-188)

Source: [ares.h:899](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-899) · [LMX adapter: net.lm2:6347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6347)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_288ca4cd988aecea"></a>
## `ares_getsock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `socks` | `@ares_socket_t` | Array receiving the resolver sockets currently involved in pending queries. † |
| `numsocks` | `int` | Number of entries in `socks`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int ares_getsock ( const ares_channel_t * channel , ares_socket_t * socks , int numsocks )
```

**Native result:** `CARES_DEPRECATED_FOR ( ARES_OPT_EVENT_THREAD or ARES_OPT_SOCK_STATE_CB ) int`.

**Call form `ares_getsock`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_getsock.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_getsock.c&lang=en#line-29)

Source: [ares.h:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-911) · [LMX description: network_extra_cares.lmx:201](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-201)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2a1d5121729b5dcd"></a>
## `ares_inet_ntop`

char * inet_ntop(af, src, dst, size) convert a network format address to presentation format.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `src` | `const: @` | Binary network address to format as text. † |
| `dst` | `@char` | Destination buffer for the textual network address. † |
| `size` | `ares_socklen_t` | Capacity of the destination address-text buffer in bytes. † |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_inet_ntop ( int af , const void * src , char * dst , ares_socklen_t size )
```

**Result:** pointer to presentation format address (`dst'), or NULL (see errno).
author:
Paul Vixie, 1996.

**Call shape [`ares_inet_ntop`](../net.lm2#L6041):**

```lm2
net\dns\cares\ares_inet_ntop(input_af input_src input_dst input_size)
```

<a id="worked-capi_2a1d5121729b5dcd"></a>
**LMX example · `ares_inet_ntop`**

Save the address returned by `ares_inet_ntop` and check it before accessing the data.

```lm2
const: @char: address := net\dns\cares\ares_inet_ntop(af src dst size)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [inet_ntop.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=en#line-64)

Source: [inet_ntop.c:56](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_ntop.c&lang=en#line-56) · [ares.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1199) · [LMX adapter: net.lm2:6028](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6028)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fff5ee4c01044ed1"></a>
## `ares_inet_pton`

int inet_pton(af, src, dst) convert an address (not a network) from presentation to network format, like POSIX inet_pton(). A "/bits" prefix length denotes a prefix, not an address (RFC 4291 Section 2.3 vs. the address text forms of Section 2.2), and is rejected; dst is always fully written on success (4 bytes for AF_INET, 16 bytes for AF_INET6). For a network with a prefix length, use ares_inet_net_pton().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `src` | `const: @char` | Textual IPv4/IPv6 address to parse. † |
| `dst` | `@` | Destination for the parsed binary IP address. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_inet_pton ( int af , const char * src , void * dst )
```

**Result:** 1 on success, 0 if src is not a valid address for af (as POSIX
inet_pton() does for any unparsable input), or -1 with errno set to
EAFNOSUPPORT if af is not supported.

**Call shape [`ares_inet_pton`](../net.lm2#L6023):**

```lm2
net\dns\cares\ares_inet_pton(input_af input_src input_dst)
```

**C implementation:** [inet_net_pton.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=en#line-443)

Source: [inet_net_pton.c:429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Finet_net_pton.c&lang=en#line-429) · [ares.h:1202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1202) · [LMX adapter: net.lm2:6009](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6009)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_59e2ba490163eff2"></a>
## `ares_init`

From the Bionic sources

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_init_options ) int ares_init ( ares_channel_t * * channelptr )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_init_options ) int`.

**Call form `ares_init`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_init.c:67](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-67)

Source: [ares_init.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-51) · [ares.h:495](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-495) · [LMX description: network_extra_cares.lmx:205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-205)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_991c18a082ed5e40"></a>
## `ares_init_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channelptr` | `@@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `options` | `const: @struct_ares_options` | Resolver options containing timeouts, retries, server/search-domain settings and callback configuration. † |
| `optmask` | `int` | Mask identifying which fields of the supplied resolver options are valid. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_init_options ( ares_channel_t * * channelptr , const struct ares_options * options , int optmask )
```

**Native result:** `int`.

**Call shape [`ares_init_options`](../net.lm2#L6991):**

```lm2
net\dns\cares\ares_init_options(input_channelptr input_options input_optmask)
```

**C implementation:** [ares_init.c:256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-256)

Source: [ares.h:498](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-498) · [LMX adapter: net.lm2:6981](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6981)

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

**Call shape [`ares_library_android_initialized`](../net.lm2#L7057):**

```lm2
net\dns\cares\ares_library_android_initialized()
```

**C implementation:** [ares_android.c:234](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-234)

Source: [ares.h:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-483) · [LMX adapter: net.lm2:7052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7052)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d80d92fb038d9e2e"></a>
## `ares_library_cleanup`

### Arguments

No arguments.

```c
CARES_EXTERN void ares_library_cleanup ( void )
```

**Native result:** `void`.

**Call shape [`ares_library_cleanup`](../net.lm2#L7069):**

```lm2
net\dns\cares\ares_library_cleanup()
```

**C implementation:** [ares_library_init.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-158)

Source: [ares.h:491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-491) · [LMX adapter: net.lm2:7065](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7065)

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

**Call shape [`ares_library_init`](../net.lm2#L5851):**

```lm2
net\dns\cares\ares_library_init(input_flags)
```

<a id="worked-capi_3a55036aae11e3df"></a>
**LMX example · `ares_library_init`**

Compare the result of `ares_library_init` with a reference value `expected` of the same type.

```lm2
int: observed := net\dns\cares\ares_library_init(flags)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [ares_library_init.c:128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-128)

Source: [ares.h:473](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-473) · [LMX adapter: net.lm2:5846](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5846)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)

<a id="scenario-more_systems_cares_dns_packet"></a>
**Serialize and parse a DNS question offline**

Create a DNS question of type A for sensor.local with ID 0x1234. Type A asks for an IPv4 address; serializing does not send the packet.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/network_extra_cares.lm2"

MoreSystemsCaresDnsPacket:
    return: int
    run:
        Standard\assert(net\dns\cares\ares_library_init(CaresNative\ARES_LIB_INIT_ALL()) = CaresNative\ARES_SUCCESS())
        @net\dns\cares\ares_dns_record_t: query := 0
        @net\dns\cares\ares_dns_record_t: parsed := 0
        Standard\assert(net\dns\cares\ares_dns_record_create(@query 0x1234 CaresNative\ARES_FLAG_RD() CaresNative\ARES_OPCODE_QUERY() CaresNative\ARES_RCODE_NOERROR()) = CaresNative\ARES_SUCCESS())
        Standard\assert(net\dns\cares\ares_dns_record_query_add(query "sensor.local" CaresNative\ARES_REC_TYPE_A() CaresNative\ARES_CLASS_IN()) = CaresNative\ARES_SUCCESS())
        @uchar: wire := 0
        size_t: size := 0
        Standard\assert(net\dns\cares\ares_dns_write(query @wire @size) = CaresNative\ARES_SUCCESS() && size > 12)
        Standard\assert(net\dns\cares\ares_dns_parse(wire size 0 @parsed) = CaresNative\ARES_SUCCESS())
        Standard\assert(net\dns\cares\ares_dns_record_get_id(parsed) = 0x1234 && net\dns\cares\ares_dns_record_query_cnt(parsed) = 1)
        @char: name := 0
        net\dns\cares\ares_dns_rec_type_t: type
        net\dns\cares\ares_dns_class_t: category
        Standard\assert(net\dns\cares\ares_dns_record_query_get(parsed 0 @name @type @category) = CaresNative\ARES_SUCCESS())
        Standard\assert(Standard\strcmp(name "sensor.local") = 0 && type = CaresNative\ARES_REC_TYPE_A() && category = CaresNative\ARES_CLASS_IN())
        net\dns\cares\ares_dns_record_destroy(parsed)
        net\dns\cares\ares_free_string(wire)
        net\dns\cares\ares_dns_record_destroy(query)
        net\dns\cares\ares_library_cleanup()
        Standard\puts("DNS: sensor.local A IN, ID = 0x1234")
        return: 0
```

Parsing preserves the ID, name, type and IN class. Release both message objects and the allocated wire buffer separately.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_cares_dns_packet.lm3&lang=en&ref=main#line-1)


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

**Call shape [`ares_library_init_android`](../net.lm2#L5871):**

```lm2
net\dns\cares\ares_library_init_android(input_connectivity_manager)
```

**C implementation:** [ares_android.c:107](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-107)

Source: [ares.h:482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-482) · [LMX adapter: net.lm2:5866](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5866)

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

**Call shape [`ares_library_init_jvm`](../net.lm2#L7099):**

```lm2
net\dns\cares\ares_library_init_jvm(input_jvm)
```

**C implementation:** [ares_android.c:102](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_android.c&lang=en#line-102)

Source: [ares.h:481](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-481) · [LMX adapter: net.lm2:7095](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7095)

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

**Call shape [`ares_library_init_mem`](../net.lm2#L6004):**

```lm2
net\dns\cares\ares_library_init_mem(input_flags input_amalloc input_afree input_arealloc)
```

**C implementation:** [ares_library_init.c:142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-142)

Source: [ares.h:475](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-475) · [LMX adapter: net.lm2:5993](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5993)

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

**Call shape [`ares_library_initialized`](../net.lm2#L7062):**

```lm2
net\dns\cares\ares_library_initialized()
```

**C implementation:** [ares_library_init.c:179](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_library_init.c&lang=en#line-179)

Source: [ares.h:489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-489) · [LMX adapter: net.lm2:7052](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7052)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_34f55336748dadb8"></a>
## `ares_mkquery`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `const: @char` | DNS name whose records or host addresses are requested. † |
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

Source: [ares.h:969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-969) · [LMX description: network_extra_cares.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-214)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_444979bf6982a56c"></a>
## `ares_parse_a_reply`

* Parse the buffer, starting at *abuf and of length alen bytes, previously * obtained from an ares_search call. Put the results in *host, if nonnull. * Also, if addrttls is nonnull, put up to *naddrttls IPv4 addresses along with * their TTLs in that array, and set *naddrttls to the number of addresses * so written.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |
| `addrttls` | `@struct_ares_addrttl` | Array receiving resolved IP addresses with their DNS time-to-live values. † |
| `naddrttls` | `@int` | Number of entries in `addrttls`. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_a_reply ( const unsigned char * abuf , int alen , struct hostent * * host , struct ares_addrttl * addrttls , int * naddrttls )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_a_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_a_reply.c:48](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_a_reply.c&lang=en#line-48)

Source: [ares.h:1098](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1098) · [LMX description: network_extra_cares.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-216) · [ares.h:1106](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1106) · [LMX description: network_extra_cares.lmx:216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-216)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_ff85b05e2a514ba7"></a>
## `ares_parse_aaaa_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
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

Source: [ares.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1110) · [LMX description: network_extra_cares.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-217)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_4e93763143f1ac53"></a>
## `ares_parse_caa_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `caa_out` | `@@struct_ares_caa_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_caa_reply ( const unsigned char * abuf , int alen , struct ares_caa_reply * * caa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_caa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_caa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_caa_reply.c&lang=en#line-30)

Source: [ares.h:1114](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1114) · [LMX description: network_extra_cares.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-218)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d2e1fe3150272c1"></a>
## `ares_parse_mx_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `mx_out` | `@@struct_ares_mx_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_mx_reply ( const unsigned char * abuf , int alen , struct ares_mx_reply * * mx_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_mx_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_mx_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_mx_reply.c&lang=en#line-30)

Source: [ares.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1127) · [LMX description: network_extra_cares.lmx:219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-219)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_865b1ce5110a50f5"></a>
## `ares_parse_naptr_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `naptr_out` | `@@struct_ares_naptr_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_naptr_reply ( const unsigned char * abuf , int alen , struct ares_naptr_reply * * naptr_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_naptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_naptr_reply.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_naptr_reply.c&lang=en#line-29)

Source: [ares.h:1136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1136) · [LMX description: network_extra_cares.lmx:220](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-220)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_d8c54d3ac76afb16"></a>
## `ares_parse_ns_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ns_reply ( const unsigned char * abuf , int alen , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_ns_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_ns_reply.c:39](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ns_reply.c&lang=en#line-39)

Source: [ares.h:1121](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1121) · [LMX description: network_extra_cares.lmx:221](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-221)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b7ade3b482baad48"></a>
## `ares_parse_ptr_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `addr` | `const: @` | Binary IP address whose reverse DNS/host information is requested. † |
| `addrlen` | `int` | Length or extent of the data referenced by `addr`. † |
| `family` | `int` | Address family selecting IPv4 or IPv6 interpretation. † |
| `host` | `@@struct_hostent` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_ptr_reply ( const unsigned char * abuf , int alen , const void * addr , int addrlen , int family , struct hostent * * host )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_ptr_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_ptr_reply.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_ptr_reply.c&lang=en#line-186)

Source: [ares.h:1117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1117) · [LMX description: network_extra_cares.lmx:222](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-222)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fc4340bd09fcf4f5"></a>
## `ares_parse_soa_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `soa_out` | `@@struct_ares_soa_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_soa_reply ( const unsigned char * abuf , int alen , struct ares_soa_reply * * soa_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_soa_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_soa_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_soa_reply.c&lang=en#line-30)

Source: [ares.h:1139](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1139) · [LMX description: network_extra_cares.lmx:223](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-223)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_944c47b59f462df1"></a>
## `ares_parse_srv_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `srv_out` | `@@struct_ares_srv_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_srv_reply ( const unsigned char * abuf , int alen , struct ares_srv_reply * * srv_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_srv_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_srv_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_srv_reply.c&lang=en#line-30)

Source: [ares.h:1124](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1124) · [LMX description: network_extra_cares.lmx:224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-224)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_905a01a7abffc3f0"></a>
## `ares_parse_txt_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `txt_out` | `@@struct_ares_txt_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply ( const unsigned char * abuf , int alen , struct ares_txt_reply * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_txt_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_txt_reply.c:126](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-126)

Source: [ares.h:1130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1130) · [LMX description: network_extra_cares.lmx:225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-225)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5731d24b8dfd6562"></a>
## `ares_parse_txt_reply_ext`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `txt_out` | `@@struct_ares_txt_ext` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_txt_reply_ext ( const unsigned char * abuf , int alen , struct ares_txt_ext * * txt_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_txt_reply_ext`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_txt_reply.c:136](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_txt_reply.c&lang=en#line-136)

Source: [ares.h:1133](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1133) · [LMX description: network_extra_cares.lmx:226](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-226)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c9145241c3e6e291"></a>
## `ares_parse_uri_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `abuf` | `const: @uchar` | Complete encoded DNS reply packet used to resolve labels and compression references. † |
| `alen` | `int` | Length of the encoded DNS reply packet in bytes. † |
| `uri_out` | `@@struct_ares_uri_reply` | Receives the parsed DNS record list or host-address result of this reply type. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_dns_parse ) int ares_parse_uri_reply ( const unsigned char * abuf , int alen , struct ares_uri_reply * * uri_out )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_dns_parse ) int`.

**Call form `ares_parse_uri_reply`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_parse_uri_reply.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Flegacy%2Fares_parse_uri_reply.c&lang=en#line-30)

Source: [ares.h:1142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1142) · [LMX description: network_extra_cares.lmx:227](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-227)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_86dbe5150ff40109"></a>
## `ares_process`

Something interesting happened on the wire, or there was a timeout. See what's up and respond accordingly.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `read_fds` | `@fd_set` | Socket readiness set returned by the event loop for pending DNS work. † |
| `write_fds` | `@fd_set` | Socket readiness set returned by the event loop for pending DNS work. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_process_fds ) void ares_process ( ares_channel_t * channel , fd_set * read_fds , fd_set * write_fds )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_process_fds ) void`.

**Call form `ares_process`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_process.c:409](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-409)

Source: [ares_process.c:406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-406) · [ares.h:918](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-918) · [LMX description: network_extra_cares.lmx:229](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-229)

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

**Call shape [`ares_process_fd`](../net.lm2#L6110):**

```lm2
net\dns\cares\ares_process_fd(input_channel input_read_fd input_write_fd)
```

**C implementation:** [ares_process.c:342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-342)

Source: [ares.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-961) · [LMX adapter: net.lm2:6102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6102)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b34497ee63110d14"></a>
## `ares_process_fds`

Process events on multiple file descriptors based on the event mask associated with each file descriptor. Recommended over calling ares_process_fd() multiple times since it would trigger additional logic such as timeout processing on each call.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Initialized ares channel |
| `events` | `const: @ares_fd_events_t` | [in] Array of file descriptors with events.  May be NULL if no events, but may have timeouts to process. |
| `nevents` | `size_t` | [in] Number of elements in the events array.  May be 0 if no events, but may have timeouts to process. |
| `flags` | `uint` | [in] Flags to alter behavior of the process command. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_process_fds ( ares_channel_t * channel , const ares_fd_events_t * events , size_t nevents , unsigned int flags )
```

**Result:** ARES_ENOMEM on out of memory, ARES_EFORMERR on misuse,
otherwise ARES_SUCCESS

**Call shape [`ares_process_fds`](../net.lm2#L6323):**

```lm2
net\dns\cares\ares_process_fds(input_channel input_events input_nevents input_flags)
```

**C implementation:** [ares_process.c:326](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-326)

Source: [ares.h:943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-943) · [LMX adapter: net.lm2:6306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6306) · [ares.h:957](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-957) · [LMX adapter: net.lm2:6306](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6306)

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

**Call shape [`ares_process_pending_write`](../net.lm2#L7129):**

```lm2
net\dns\cares\ares_process_pending_write(input_channel)
```

**C implementation:** [ares_process.c:483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_process.c&lang=en#line-483)

Source: [ares.h:546](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-546) · [LMX adapter: net.lm2:7113](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7113)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_53cf74c128c6a1db"></a>
## `ares_query`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const: @char` | DNS name whose records or host addresses are requested. † |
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

Source: [ares.h:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-844) · [LMX description: network_extra_cares.lmx:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-233)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_11409c9d5a38c999"></a>
## `ares_query_dnsrec`

Perform a DNS query with a callback containing the parsed DNS record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Pointer to channel on which queries will be sent. |
| `name` | `const: @char` | [in] Query name |
| `dnsclass` | `ares_dns_class_t` | [in] DNS Class |
| `type` | `ares_dns_rec_type_t` | [in] DNS Record Type |
| `callback` | `ares_callback_dnsrec` | [in] Callback function invoked on completion or failure of the query sequence. |
| `arg` | `@` | [in] Additional argument passed to the callback function. |
| `qid` | `@ushort` | [out] Query ID |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_query_dnsrec ( ares_channel_t * channel , const char * name , ares_dns_class_t dnsclass , ares_dns_rec_type_t type , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

**Result:** One of the c-ares status codes.

**Call shape [`ares_query_dnsrec`](../net.lm2#L6176):**

```lm2
net\dns\cares\ares_query_dnsrec(input_channel input_name input_dnsclass input_type input_callback input_arg input_qid)
```

**C implementation:** [ares_query.c:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_query.c&lang=en#line-115)

Source: [ares.h:848](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-848) · [LMX adapter: net.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6156) · [ares.h:860](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-860) · [LMX adapter: net.lm2:6156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6156)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_699c3c3096d1aba2"></a>
## `ares_queue_active_queries`

Retrieve the total number of active queries pending answers from servers. Some c-ares requests may spawn multiple queries, such as ares_getaddrinfo() when using AF_UNSPEC, which will be reflected in this number.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | [in] Initialized ares channel |

**LMX result type:** `size_t`.

```c
CARES_EXTERN size_t ares_queue_active_queries ( const ares_channel_t * channel )
```

**Result:** Number of active queries to servers

**Call shape [`ares_queue_active_queries`](../net.lm2#L7161):**

```lm2
net\dns\cares\ares_queue_active_queries(input_channel)
```

**C implementation:** [ares_send.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-356)

Source: [ares.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1224) · [LMX adapter: net.lm2:7153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7153) · [ares.h:1231](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1231) · [LMX adapter: net.lm2:7153](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7153)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_71af72266a23225e"></a>
## `ares_queue_wait_empty`

Block until notified that there are no longer any queries in queue, or the specified timeout has expired.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Initialized ares channel |
| `timeout_ms` | `int` | [in] Number of milliseconds to wait for the queue to be empty. -1 for Infinite. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_queue_wait_empty ( ares_channel_t * channel , int timeout_ms )
```

**Result:** ARES_ENOTIMP if not built with threading support, ARES_ETIMEOUT
if requested timeout expires, ARES_SUCCESS when queue is empty.

**Call shape [`ares_queue_wait_empty`](../net.lm2#L6260):**

```lm2
net\dns\cares\ares_queue_wait_empty(input_channel input_timeout_ms)
```

<details>
<summary>Details from the library documentation</summary>

Must not be holding a channel lock already, public function only

</details>

**C implementation:** [ares_threads.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-551)

Source: [ares_threads.c:550](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-550) · [ares.h:1211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1211) · [LMX adapter: net.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6250) · [ares.h:1220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1220) · [LMX adapter: net.lm2:6250](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6250)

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

**Call shape [`ares_reinit`](../net.lm2#L7109):**

```lm2
net\dns\cares\ares_reinit(input_channel)
```

**C implementation:** [ares_init.c:425](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-425)

Source: [ares.h:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-509) · [LMX adapter: net.lm2:7104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7104)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_7ebe9fafc20a6270"></a>
## `ares_save_options`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `options` | `@struct_ares_options` | Resolver options containing timeouts, retries, server/search-domain settings and callback configuration. † |
| `optmask` | `@int` | Receives the mask of option fields populated by the resolver. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_save_options ( const ares_channel_t * channel , struct ares_options * options , int * optmask )
```

**Native result:** `int`.

**Call shape [`ares_save_options`](../net.lm2#L6699):**

```lm2
net\dns\cares\ares_save_options(input_channel input_options input_optmask)
```

**C implementation:** [ares_options.c:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_options.c&lang=en#line-249)

Source: [ares.h:502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-502) · [LMX adapter: net.lm2:6689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6689)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_1e5f90fa5f6dcce2"></a>
## `ares_search`

Search for a DNS name with given class and type. Wrapper around ares_search_int() where the DNS record to search is first constructed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `name` | `const: @char` | DNS name whose records or host addresses are requested. † |
| `dnsclass` | `int` | DNS question class, such as the Internet class IN. † |
| `type` | `int` | DNS resource-record type requested by the question. † |
| `callback` | `ares_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void ares_search ( ares_channel_t * channel , const char * name , int dnsclass , int type , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_search_dnsrec ) void`.

**Call form `ares_search`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_search.c:431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-431)

Source: [ares_search.c:428](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-428) · [ares.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-867) · [LMX description: network_extra_cares.lmx:239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-239)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_02347021975fa015"></a>
## `ares_search_dnsrec`

Search for a complete DNS message.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Pointer to channel on which queries will be sent. |
| `dnsrec` | `const: @ares_dns_record_t` | [in] Pointer to initialized and filled DNS record object. |
| `callback` | `ares_callback_dnsrec` | [in] Callback function invoked on completion or failure of the query sequence. |
| `arg` | `@` | [in] Additional argument passed to the callback function. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_search_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg )
```

**Result:** One of the c-ares status codes.  In all cases, except
ARES_EFORMERR due to misuse, this error code will also be sent
to the provided callback.

**Call shape [`ares_search_dnsrec`](../net.lm2#L6301):**

```lm2
net\dns\cares\ares_search_dnsrec(input_channel input_dnsrec input_callback input_arg)
```

<details>
<summary>Details from the library documentation</summary>

Search for a DNS record. Wrapper around ares_search_int().

</details>

**C implementation:** [ares_search.c:478](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-478)

Source: [ares_search.c:477](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_search.c&lang=en#line-477) · [ares.h:871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-871) · [LMX adapter: net.lm2:6286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6286) · [ares.h:882](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-882) · [LMX adapter: net.lm2:6286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6286)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_46361b7488313b91"></a>
## `ares_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `qbuf` | `const: @uchar` | Encoded DNS query packet to transmit. † |
| `qlen` | `int` | Length of the encoded DNS query packet in bytes. † |
| `callback` | `ares_callback` | Resolver callback invoked when the requested asynchronous operation completes or changes state. † |
| `arg` | `@` | Application context passed to the corresponding resolver callback. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void ares_send ( ares_channel_t * channel , const unsigned char * qbuf , int qlen , ares_callback callback , void * arg )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_send_dnsrec ) void`.

**Call form `ares_send`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_send.c:318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-318)

Source: [ares.h:824](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-824) · [LMX description: network_extra_cares.lmx:241](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-241)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_fe47db7a87993a61"></a>
## `ares_send_dnsrec`

Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] Pointer to channel on which queries will be sent. |
| `dnsrec` | `const: @ares_dns_record_t` | [in] DNS Record to send |
| `callback` | `ares_callback_dnsrec` | [in] Callback function invoked on completion or failure of the query sequence. |
| `arg` | `@` | [in] Additional argument passed to the callback function. |
| `qid` | `@ushort` | [out] Query ID |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_send_dnsrec ( ares_channel_t * channel , const ares_dns_record_t * dnsrec , ares_callback_dnsrec callback , void * arg , unsigned short * qid )
```

**Result:** One of the c-ares status codes.

**Call shape [`ares_send_dnsrec`](../net.lm2#L6281):**

```lm2
net\dns\cares\ares_send_dnsrec(input_channel input_dnsrec input_callback input_arg input_qid)
```

**C implementation:** [ares_send.c:293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_send.c&lang=en#line-293)

Source: [ares.h:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-828) · [LMX adapter: net.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6265) · [ares.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-839) · [LMX adapter: net.lm2:6265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6265)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_14f8ddbc0fe0c1be"></a>
## `ares_set_local_dev`

local_dev_name should be null terminated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `local_dev_name` | `const: @char` | Local network-device name to bind outgoing DNS queries to. † |

```c
CARES_EXTERN void ares_set_local_dev ( ares_channel_t * channel , const char * local_dev_name )
```

**Native result:** `void`.

**Call shape [`ares_set_local_dev`](../net.lm2#L6122):**

```lm2
net\dns\cares\ares_set_local_dev(input_channel input_local_dev_name)
```

**C implementation:** [ares_init.c:596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-596)

Source: [ares_init.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-595) · [ares.h:526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-526) · [LMX adapter: net.lm2:6115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6115) · [ares.h:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-527) · [LMX adapter: net.lm2:6115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6115)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c5996966a624fd1e"></a>
## `ares_set_local_ip4`

These next 3 configure local binding for the out-going socket connection. Use these to specify source IP and/or network device on multi-homed systems.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `local_ip` | `uint` | Local IPv4 address used as the source of DNS queries. † |

```c
CARES_EXTERN void ares_set_local_ip4 ( ares_channel_t * channel , unsigned int local_ip )
```

**Native result:** `void`.

**Call shape [`ares_set_local_ip4`](../net.lm2#L6375):**

```lm2
net\dns\cares\ares_set_local_ip4(input_channel input_local_ip)
```

**C implementation:** [ares_init.c:574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-574)

Source: [ares.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-515) · [LMX adapter: net.lm2:6367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6367) · [ares.h:519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-519) · [LMX adapter: net.lm2:6367](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6367)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_5a81d39361521666"></a>
## `ares_set_local_ip6`

local_ip6 should be 16 bytes in length

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `local_ip6` | `const: @uchar` | Local IPv6 address bytes used as the source of DNS queries. † |

```c
CARES_EXTERN void ares_set_local_ip6 ( ares_channel_t * channel , const unsigned char * local_ip6 )
```

**Native result:** `void`.

**Call shape [`ares_set_local_ip6`](../net.lm2#L6225):**

```lm2
net\dns\cares\ares_set_local_ip6(input_channel input_local_ip6)
```

**C implementation:** [ares_init.c:585](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-585)

Source: [ares_init.c:584](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-584) · [ares.h:522](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-522) · [LMX adapter: net.lm2:6218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6218) · [ares.h:523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-523) · [LMX adapter: net.lm2:6218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6218)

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

**Call shape [`ares_set_pending_write_cb`](../net.lm2#L6055):**

```lm2
net\dns\cares\ares_set_pending_write_cb(input_channel input_callback input_user_data)
```

**C implementation:** [ares_socket.c:445](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-445)

Source: [ares.h:542](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-542) · [LMX adapter: net.lm2:6046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6046)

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

**Call shape [`ares_set_server_state_callback`](../net.lm2#L6069):**

```lm2
net\dns\cares\ares_set_server_state_callback(input_channel input_callback input_user_data)
```

**C implementation:** [ares_update_servers.c:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1398)

Source: [ares.h:538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-538) · [LMX adapter: net.lm2:6060](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6060)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_b1ad1ac624ed6bd5"></a>
## `ares_set_servers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `const: @struct_ares_addr_node` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int ares_set_servers ( ares_channel_t * channel , const struct ares_addr_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_csv ) int`.

**Call form `ares_set_servers`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1265)

Source: [ares.h:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1176) · [LMX description: network_extra_cares.lmx:249](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-249)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_715108815d0e7412"></a>
## `ares_set_servers_csv`

Incoming string format: host[:port][,host[:port]]...

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `const: @char` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_set_servers_csv ( ares_channel_t * channel , const char * servers )
```

**Native result:** `int`.

**Call shape [`ares_set_servers_csv`](../net.lm2#L6134):**

```lm2
net\dns\cares\ares_set_servers_csv(input_channel input_servers)
```

<a id="worked-capi_715108815d0e7412"></a>
**LMX example · `ares_set_servers_csv`**

Compare the result of `ares_set_servers_csv` with a reference value `expected` of the same type.

```lm2
int: observed := net\dns\cares\ares_set_servers_csv(channel servers)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

We'll go ahead and honor ports anyhow

</details>

**C implementation:** [ares_update_servers.c:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1348)

Source: [ares_update_servers.c:1347](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1347) · [ares.h:1184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1184) · [LMX adapter: net.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6126) · [ares.h:1185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1185) · [LMX adapter: net.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6126)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_9e7d233b6a4276af"></a>
## `ares_set_servers_ports`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `const: @struct_ares_addr_port_node` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int ares_set_servers_ports ( ares_channel_t * channel , const struct ares_addr_port_node * servers )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_servers_ports_csv ) int`.

**Call form `ares_set_servers_ports`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_update_servers.c:1289](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1289)

Source: [ares.h:1181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1181) · [LMX description: network_extra_cares.lmx:251](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-251)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_25b6328d8178cc30"></a>
## `ares_set_servers_ports_csv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `servers` | `const: @char` | DNS server addresses, and optional ports, to install in the resolver configuration. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_set_servers_ports_csv ( ares_channel_t * channel , const char * servers )
```

**Native result:** `int`.

**Call shape [`ares_set_servers_ports_csv`](../net.lm2#L6140):**

```lm2
net\dns\cares\ares_set_servers_ports_csv(input_channel input_servers)
```

**C implementation:** [ares_update_servers.c:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_update_servers.c&lang=en#line-1353)

Source: [ares.h:1187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1187) · [LMX adapter: net.lm2:6126](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6126)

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

**Call shape [`ares_set_socket_callback`](../net.lm2#L6097):**

```lm2
net\dns\cares\ares_set_socket_callback(input_channel input_callback input_user_data)
```

**C implementation:** [ares_socket.c:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-424)

Source: [ares.h:530](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-530) · [LMX adapter: net.lm2:6088](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6088)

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

**Call shape [`ares_set_socket_configure_callback`](../net.lm2#L6083):**

```lm2
net\dns\cares\ares_set_socket_configure_callback(input_channel input_callback input_user_data)
```

**C implementation:** [ares_socket.c:434](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_socket.c&lang=en#line-434)

Source: [ares.h:534](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-534) · [LMX adapter: net.lm2:6074](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6074)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_6d43c933f0fe6dc6"></a>
## `ares_set_socket_functions`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `funcs` | `const: @struct_ares_socket_functions` | Custom socket-operation table used for DNS network I/O. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

```c
CARES_EXTERN CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void ares_set_socket_functions ( ares_channel_t * channel , const struct ares_socket_functions * funcs , void * user_data )
```

**Native result:** `CARES_DEPRECATED_FOR ( ares_set_socket_functions_ex ) void`.

**Call form `ares_set_socket_functions`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**C implementation:** [ares_set_socket_functions.c:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-579)

Source: [ares.h:579](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-579) · [LMX description: network_extra_cares.lmx:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fnetwork_extra_cares.lmx&lang=en#line-255)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_8ed3763acd42b9f5"></a>
## `ares_set_socket_functions_ex`

Override the native socket functions for the OS with the provided set. An optional user data thunk may be specified which will be passed to each registered callback. Replaces ares_set_socket_functions().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | [in] An initialized c-ares channel. |
| `funcs` | `const: @struct_ares_socket_functions_ex` | [in] Structure registering the implementations for the various functions.  See the structure definition. This will be duplicated and does not need to exist past the life of this call. |
| `user_data` | `@` | [in] User data thunk which will be passed to each call of the registered callbacks. |

**LMX result type:** `ares_status_t`.

```c
CARES_EXTERN ares_status_t ares_set_socket_functions_ex ( ares_channel_t * channel , const struct ares_socket_functions_ex * funcs , void * user_data )
```

**Result:** ARES_SUCCESS on success, or another error code such as ARES_EFORMERR
on misuse.

**Call shape [`ares_set_socket_functions_ex`](../net.lm2#L6342):**

```lm2
net\dns\cares\ares_set_socket_functions_ex(input_channel input_funcs input_user_data)
```

**C implementation:** [ares_set_socket_functions.c:89](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_set_socket_functions.c&lang=en#line-89)

Source: [ares.h:805](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-805) · [LMX adapter: net.lm2:6328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6328) · [ares.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-819) · [LMX adapter: net.lm2:6328](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6328)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_2d16246768afc03b"></a>
## `ares_set_sortlist`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `sortstr` | `const: @char` | Address sort-list specification controlling the ordering of returned addresses. † |

**LMX result type:** `int`.

```c
CARES_EXTERN int ares_set_sortlist ( ares_channel_t * channel , const char * sortstr )
```

**Native result:** `int`.

**Call shape [`ares_set_sortlist`](../net.lm2#L6151):**

```lm2
net\dns\cares\ares_set_sortlist(input_channel input_sortstr)
```

**C implementation:** [ares_init.c:609](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_init.c&lang=en#line-609)

Source: [ares.h:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-548) · [LMX adapter: net.lm2:6144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6144)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_62a605ecb60b1bde"></a>
## `ares_strerror`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `code` | `int` | c-ares error/status code whose description is requested. † |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_strerror ( int code )
```

**Native result:** `const char *`.

**Call shape [`ares_strerror`](../net.lm2#L5842):**

```lm2
net\dns\cares\ares_strerror(input_code)
```

**C implementation:** [ares_strerror.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_strerror.c&lang=en#line-30)

Source: [ares.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1151) · [LMX adapter: net.lm2:5837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5837)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_a168d376a044b0de"></a>
## `ares_threadsafety`

Whether or not the c-ares library was built with threadsafety

### Arguments

No arguments.

**LMX result type:** `ares_bool_t`.

```c
CARES_EXTERN ares_bool_t ares_threadsafety ( void )
```

**Result:** ARES_TRUE if built with threadsafety, ARES_FALSE if not

**Call shape [`ares_threadsafety`](../net.lm2#L7049):**

```lm2
net\dns\cares\ares_threadsafety()
```

<a id="worked-capi_a168d376a044b0de"></a>
**LMX example · `ares_threadsafety`**

Collect the inputs of `ares_threadsafety` in one method description.

```lm2
ReadAresThreadsafety:
    return: net\dns\cares\ares_bool_t
    run:
        return: net\dns\cares\ares_threadsafety()
```

Calling `run` yields a `ares_bool_t` value that another method of the same input type can receive.

**C implementation — source variants:** [ares_threads.c:415](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-415) · [ares_threads.c:497](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Futil%2Fares_threads.c&lang=en#line-497)

Source: [ares.h:1204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1204) · [LMX adapter: net.lm2:7042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7042) · [ares.h:1208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-1208) · [LMX adapter: net.lm2:7042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7042)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_aba9e7c6d99a1a4c"></a>
## `ares_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `const: @ares_channel_t` | Asynchronous DNS resolver channel and its query state. † |
| `maxtv` | `@struct_timeval` | Caller-imposed maximum wait interval used to cap the next resolver timeout. † |
| `tv` | `@struct_timeval` | Destination timeval for the computed next resolver wait interval. † |

**LMX result type:** `@struct_timeval`.

```c
CARES_EXTERN struct timeval * ares_timeout ( const ares_channel_t * channel , struct timeval * maxtv , struct timeval * tv )
```

**Native result:** `struct timeval *`.

**Call shape [`ares_timeout`](../net.lm2#L6713):**

```lm2
net\dns\cares\ares_timeout(input_channel input_maxtv input_tv)
```

**C implementation:** [ares_timeout.c:146](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_timeout.c&lang=en#line-146)

Source: [ares.h:914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-914) · [LMX adapter: net.lm2:6704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-6704)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)


<a id="method-capi_c3ac82fe01cec1dd"></a>
## `ares_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `version` | `@int` | Receives the numeric c-ares version identifier. † |

**LMX result type:** `const: @char`.

```c
CARES_EXTERN const char * ares_version ( int * version )
```

**Native result:** `const char *`.

**Call shape [`ares_version`](../net.lm2#L7291):**

```lm2
net\dns\cares\ares_version(input_version)
```

<a id="worked-capi_c3ac82fe01cec1dd"></a>
**LMX example · `ares_version`**

Save the address returned by `ares_version` and check it before accessing the data.

```lm2
const: @char: address := net\dns\cares\ares_version(version)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [ares_version.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Fsrc%2Flib%2Fares_version.c&lang=en#line-29)

Source: [ares.h:493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcares%2Finclude%2Fares.h&lang=en#line-493) · [LMX adapter: net.lm2:7286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-7286)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Repository: cares](https://github.com/c-ares/c-ares)
