# network_extra:mdns — method reference

Pinned source version: `snapshot a569c4759bd4`. License: Unlicense.

<a id="example"></a>
## LMX example · `mdns_ntohs`

A DNS message stores the high byte first. Read hexadecimal bytes `12 34`.

```lm2
DnsNumber:
    const: @: bytes
    return: uint16_t
    run:
        return: net\discovery\mdns\mdns_ntohs(bytes)
```

The result is `0x1234`, or 4660, ready for arithmetic.

[`mdns_ntohs`](#method-capi_37a84d2fbf02d1ca)

## Practical examples

- [Pack a domain name into mDNS wire format](#scenario-more_systems_mdns_name)

## Function examples

[`mdns_answer_get_record_count`](#worked-capi_bc5da6d05ca907af) · [`mdns_discovery_send`](#worked-capi_1a17c528ee5ca7a0) · [`mdns_is_string_ref`](#worked-capi_86bb8d8fb1a9f919) · [`mdns_record_parse_a`](#worked-capi_a74f2a5478d19ca2)

[`mdns_socket_close`](#worked-capi_3fddaf01b5767298) · [`mdns_socket_setup_ipv4`](#worked-capi_f95f9e332768de1b)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_a84d9e26160c5561"></a>
## `mdns_announce_multicast`

Send a variable multicast mDNS announcement (as an unsolicited answer) with variable number of records.Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error. Use this on service startup to announce your instance to the local network.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `const: @mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `const: @mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Native result:** `int`.

**Call shape [`mdns_announce_multicast`](../net.lm2#L5065):**

```lm2
net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Implementation in header:** [mdns.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1485) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

Source: [mdns.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-287) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-291) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-287) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:291 (mdns: mdns_announce_multicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-291) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)


<a id="method-capi_ec2f65bceca4d6f8"></a>
## `mdns_answer_add_question_unicast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `record_type` | `mdns_record_type_t` | DNS resource-record type of the question or answer. † |
| `name` | `const: @char` | DNS service/host name to encode in the question or record. † |
| `name_length` | `size_t` | Length or extent of the data referenced by `name`. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_answer_add_question_unicast`](../net.lm2#L5267):**

```lm2
net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
```

**Implementation in header:** [mdns.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5248)

Source: [mdns.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5248)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1195 (mdns: mdns_answer_add_question_unicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195) · [LMX adapter: net.lm2:5248](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5248)


<a id="method-capi_efea4498a780a29f"></a>
## `mdns_answer_add_record`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `record` | `mdns_record_t` | DNS resource record with its name, type, class, lifetime and typed record payload. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_answer_add_record ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_answer_add_record`](../net.lm2#L5232):**

```lm2
net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
```

**Implementation in header:** [mdns.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

Source: [mdns.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1229 (mdns: mdns_answer_add_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229) · [LMX adapter: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)


<a id="method-capi_b05b0d71f487e44f"></a>
## `mdns_answer_add_record_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `record` | `mdns_record_t` | DNS resource record with its name, type, class, lifetime and typed record payload. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_answer_add_record_header ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_answer_add_record_header`](../net.lm2#L5243):**

```lm2
net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
```

**Implementation in header:** [mdns.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

Source: [mdns.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1212 (mdns: mdns_answer_add_record_header)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212) · [LMX adapter: net.lm2:5217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5217)


<a id="method-capi_d7ade5cc4a9564e6"></a>
## `mdns_answer_add_txt_record`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `records` | `const: @mdns_record_t` | Source array of DNS resource-record descriptors. † |
| `record_count` | `size_t` | Number of resource-record descriptors in the supplied array. † |
| `rclass` | `uint16_t` | DNS record class and any mDNS class flag bits used by the packet. † |
| `ttl` | `uint32_t` | Record time to live in seconds; a goodbye record uses an expired lifetime. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_answer_add_txt_record`](../net.lm2#L5293):**

```lm2
net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
```

**Implementation in header:** [mdns.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:5272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5272)

Source: [mdns.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:5272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5272)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1299 (mdns: mdns_answer_add_txt_record)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299) · [LMX adapter: net.lm2:5272](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5272)


<a id="method-capi_bc5da6d05ca907af"></a>
## `mdns_answer_get_record_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `records` | `const: @mdns_record_t` | Source array of DNS resource-record descriptors. † |
| `record_count` | `size_t` | Number of resource-record descriptors in the supplied array. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )
```

**Native result:** `uint16_t`.

**Call shape [`mdns_answer_get_record_count`](../net.lm2#L5342):**

```lm2
net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
```

<a id="worked-capi_bc5da6d05ca907af"></a>
**LMX example · `mdns_answer_get_record_count`**

Compare the result of `mdns_answer_get_record_count` with a threshold of 16, including the boundary.

```lm2
uint16_t: measured := net\discovery\mdns\mdns_answer_get_record_count(records record_count)
int: atLeast16 := measured >= 16
```

The test is false for 15 and true for 16. The measured value remains available.

**Implementation in header:** [mdns.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5335)

Source: [mdns.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5335)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1349 (mdns: mdns_answer_get_record_count)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349) · [LMX adapter: net.lm2:5335](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5335)


<a id="method-capi_0ab316597d6a7642"></a>
## `mdns_answer_multicast_rclass_ttl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `const: @mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `const: @mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |
| `rclass` | `uint16_t` | DNS record class and any mDNS class flag bits used by the packet. † |
| `ttl` | `uint32_t` | Record time to live in seconds; a goodbye record uses an expired lifetime. † |

**LMX result type:** `int`.

```c
static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )
```

**Native result:** `int`.

**Call shape [`mdns_answer_multicast_rclass_ttl`](../net.lm2#L5037):**

```lm2
net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
```

**Implementation in header:** [mdns.h:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:5013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5013)

Source: [mdns.h:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:5013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5013)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1427 (mdns: mdns_answer_multicast_rclass_ttl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427) · [LMX adapter: net.lm2:5013](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5013)


<a id="method-capi_da7693767397058a"></a>
## `mdns_discovery_recv`

Recieve unicast responses to a DNS-SD sent with mdns_discovery_send. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `callback` | `mdns_record_callback_fn` | Callback invoked for DNS questions/resource records found in received packets. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_discovery_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

**Native result:** `size_t`.

**Call shape [`mdns_discovery_recv`](../net.lm2#L4968):**

```lm2
net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
```

**Implementation in header:** [mdns.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-879) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

Source: [mdns.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-228) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950) · [mdns.h:232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-232) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950) · [mdns.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-228) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:232 (mdns: mdns_discovery_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-232) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)


<a id="method-capi_1a17c528ee5ca7a0"></a>
## `mdns_discovery_send`

Send a multicast DNS-SD reqeuest on the given socket to discover available services. Returns 0 on success, or <0 if error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |

**LMX result type:** `int`.

```c
static inline int mdns_discovery_send ( int sock )
```

**Native result:** `int`.

**Call shape [`mdns_discovery_send`](../net.lm2#L4522):**

```lm2
net\discovery\mdns\mdns_discovery_send(input_sock)
```

<a id="worked-capi_1a17c528ee5ca7a0"></a>
**LMX example · `mdns_discovery_send`**

Compare the result of `mdns_discovery_send` with a reference value `expected` of the same type.

```lm2
int:
    observed := net\discovery\mdns\mdns_discovery_send(sock)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [mdns.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-874) · [LMX adapter: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515)

Source: [mdns.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-223) · [LMX adapter: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515) · [mdns.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-226) · [LMX adapter: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515) · [mdns.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-223) · [LMX adapter: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:226 (mdns: mdns_discovery_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-226) · [LMX adapter: net.lm2:4515](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4515)


<a id="method-capi_2c56395c37e49ceb"></a>
## `mdns_get_next_substring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rawdata` | `const: @` | Raw DNS packet bytes containing the encoded label sequence. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

**LMX result type:** `mdns_string_pair_t`.

```c
static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )
```

**Native result:** `mdns_string_pair_t`.

**Call shape [`mdns_get_next_substring`](../net.lm2#L4742):**

```lm2
net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
```

**Implementation in header:** [mdns.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4733)

Source: [mdns.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4733)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:529 (mdns: mdns_get_next_substring)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529) · [LMX adapter: net.lm2:4733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4733)


<a id="method-capi_7d9b2d5a0eda1c06"></a>
## `mdns_goodbye_multicast`

Send a variable multicast mDNS announcement. Use this on service end for removing the resource from the local network. The records must be identical to the according announcement.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `const: @mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `const: @mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Native result:** `int`.

**Call shape [`mdns_goodbye_multicast`](../net.lm2#L5080):**

```lm2
net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Implementation in header:** [mdns.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1494) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

Source: [mdns.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-295) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-298) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:295](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-295) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:298 (mdns: mdns_goodbye_multicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-298) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)


<a id="method-capi_bc9e0d8a3104f2cc"></a>
## `mdns_htonl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Destination address for the integer encoded in network byte order. † |
| `val` | `uint32_t` | Host-order integer to store in network byte order. † |

**LMX result type:** `@`.

```c
static inline void * mdns_htonl ( void * data , uint32_t val )
```

**Native result:** `void *`.

**Call shape [`mdns_htonl`](../net.lm2#L5330):**

```lm2
net\discovery\mdns\mdns_htonl(input_data input_val)
```

**Implementation in header:** [mdns.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5323)

Source: [mdns.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5323)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:380 (mdns: mdns_htonl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380) · [LMX adapter: net.lm2:5323](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5323)


<a id="method-capi_d424090b5ccc1ee0"></a>
## `mdns_htons`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Destination address for the integer encoded in network byte order. † |
| `val` | `uint16_t` | Host-order integer to store in network byte order. † |

**LMX result type:** `@`.

```c
static inline void * mdns_htons ( void * data , uint16_t val )
```

**Native result:** `void *`.

**Call shape [`mdns_htons`](../net.lm2#L5318):**

```lm2
net\discovery\mdns\mdns_htons(input_data input_val)
```

**Implementation in header:** [mdns.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5311)

Source: [mdns.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5311)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:373 (mdns: mdns_htons)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373) · [LMX adapter: net.lm2:5311](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5311)


<a id="method-capi_86bb8d8fb1a9f919"></a>
## `mdns_is_string_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `uint8_t` | DNS label-leading byte tested for the compressed-name reference marker. † |

**LMX result type:** `int`.

```c
static inline int mdns_is_string_ref ( uint8_t val )
```

**Native result:** `int`.

**Call shape [`mdns_is_string_ref`](../net.lm2#L5463):**

```lm2
net\discovery\mdns\mdns_is_string_ref(input_val)
```

<a id="worked-capi_86bb8d8fb1a9f919"></a>
**LMX example · `mdns_is_string_ref`**

Record the answer from `mdns_is_string_ref` and count true results.

```lm2
int: matches := 0, flag := net\discovery\mdns\mdns_is_string_ref(val)
if: flag
    matches += 1
```

After this call the count is 1 for true and 0 for false.

**Implementation in header:** [mdns.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5458)

Source: [mdns.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5458)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:524 (mdns: mdns_is_string_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524) · [LMX adapter: net.lm2:5458](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5458)


<a id="method-capi_ea92f8e9c5dd89c4"></a>
## `mdns_multicast_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |

**LMX result type:** `int`.

```c
static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )
```

**Native result:** `int`.

**Call shape [`mdns_multicast_send`](../net.lm2#L4858):**

```lm2
net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
```

**Implementation in header:** [mdns.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4848)

Source: [mdns.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4848)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:819 (mdns: mdns_multicast_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819) · [LMX adapter: net.lm2:4848](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4848)


<a id="method-capi_5571ffa97b189815"></a>
## `mdns_multiquery_send`

Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `query` | `const: @mdns_query_t` | Array of DNS questions, each giving a record type and name. † |
| `count` | `size_t` | Number of DNS questions in the query array. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |

**LMX result type:** `int`.

```c
static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )
```

**Native result:** `int`.

**Call shape [`mdns_multiquery_send`](../net.lm2#L5122):**

```lm2
net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
```

<details>
<summary>Details from the library documentation</summary>

Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries.

Each additional service name query consists of a triplet - a record type (mdns_record_type_t), a name string pointer (const char*) and a name length (size_t). The list of variable arguments should be terminated with a record type of 0. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353.

Returns the used query ID, or <0 if error.

</details>

**Implementation in header:** [mdns.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1074) · [LMX adapter: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102)

Source: [mdns.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-245) · [LMX adapter: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102) · [mdns.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-254) · [LMX adapter: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102) · [mdns.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-245) · [LMX adapter: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:254 (mdns: mdns_multiquery_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-254) · [LMX adapter: net.lm2:5102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5102)


<a id="method-capi_378426872175fead"></a>
## `mdns_ntohl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Source address of an integer encoded in network byte order. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t mdns_ntohl ( const void * data )
```

**Native result:** `uint32_t`.

**Call shape [`mdns_ntohl`](../net.lm2#L4510):**

```lm2
net\discovery\mdns\mdns_ntohl(input_data)
```

**Implementation in header:** [mdns.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4505)

Source: [mdns.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4505)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:366 (mdns: mdns_ntohl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366) · [LMX adapter: net.lm2:4505](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4505)


<a id="method-capi_37a84d2fbf02d1ca"></a>
## `mdns_ntohs`

Implementations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const: @` | Source address of an integer encoded in network byte order. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t mdns_ntohs ( const void * data )
```

**Native result:** `uint16_t`.

**Call shape [`mdns_ntohs`](../net.lm2#L4501):**

```lm2
net\discovery\mdns\mdns_ntohs(input_data)
```

**Implementation in header:** [mdns.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495)

Source: [mdns.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-356) · [LMX adapter: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495) · [mdns.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495) · [mdns.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-356) · [LMX adapter: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:359 (mdns: mdns_ntohs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359) · [LMX adapter: net.lm2:4495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4495)


<a id="method-capi_981c2be807c5abac"></a>
## `mdns_query_answer_multicast`

Send a variable multicast mDNS query answer to any question with variable number of records. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `const: @mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `const: @mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Native result:** `int`.

**Call shape [`mdns_query_answer_multicast`](../net.lm2#L5097):**

```lm2
net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Implementation in header:** [mdns.h:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1476) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

Source: [mdns.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-278) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-283) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042) · [mdns.h:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-278) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:283 (mdns: mdns_query_answer_multicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-283) · [LMX adapter: net.lm2:5042](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5042)


<a id="method-capi_2cc0bd03e586fe76"></a>
## `mdns_query_answer_unicast`

Send a variable unicast mDNS query answer to any question with variable number of records to the given address. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. The record type and name should match the data from the query recieved. Returns 0 if success, or <0 if error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `address` | `const: @` | Destination socket address for the unicast DNS packet. † |
| `address_size` | `size_t` | Length or extent of the data referenced by `address`. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |
| `record_type` | `mdns_record_type_t` | DNS resource-record type of the question or answer. † |
| `name` | `const: @char` | DNS service/host name to encode in the question or record. † |
| `name_length` | `size_t` | Length or extent of the data referenced by `name`. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `const: @mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `const: @mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

**Native result:** `int`.

**Call shape [`mdns_query_answer_unicast`](../net.lm2#L4918):**

```lm2
net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
```

**Implementation in header:** [mdns.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1363) · [LMX adapter: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882)

Source: [mdns.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-266) · [LMX adapter: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882) · [mdns.h:272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-272) · [LMX adapter: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882) · [mdns.h:266](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-266) · [LMX adapter: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:272 (mdns: mdns_query_answer_unicast)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-272) · [LMX adapter: net.lm2:4882](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4882)


<a id="method-capi_72f6900ad2547067"></a>
## `mdns_query_recv`

Receive unicast responses to a mDNS query sent with mdns_[multi]query_send, optionally filtering out any responses not matching the given query ID. Set the query ID to 0 to parse all responses, even if it is not matching the query ID set in a specific query. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `callback` | `mdns_record_callback_fn` | Callback invoked for DNS questions/resource records found in received packets. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |
| `query_id` | `int` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_query_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data , int query_id )
```

**Native result:** `size_t`.

**Call shape [`mdns_query_recv`](../net.lm2#L5008):**

```lm2
net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
```

**Implementation in header:** [mdns.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1128) · [LMX adapter: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987)

Source: [mdns.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-257) · [LMX adapter: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987) · [mdns.h:263](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-263) · [LMX adapter: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987) · [mdns.h:257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-257) · [LMX adapter: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:263 (mdns: mdns_query_recv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-263) · [LMX adapter: net.lm2:4987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4987)


<a id="method-capi_780cb7c04ca944dc"></a>
## `mdns_query_send`

Send a multicast mDNS query on the given socket for the given service name. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `type` | `mdns_record_type_t` | DNS resource-record type to request. † |
| `name` | `const: @char` | DNS service/host name to encode in the question or record. † |
| `length` | `size_t` | Length of the supplied DNS name/text in bytes. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |

**LMX result type:** `int`.

```c
static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )
```

**Native result:** `int`.

**Call shape [`mdns_query_send`](../net.lm2#L4945):**

```lm2
net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
```

**Implementation in header:** [mdns.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1064) · [LMX adapter: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923)

Source: [mdns.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-235) · [LMX adapter: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923) · [mdns.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-242) · [LMX adapter: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923) · [mdns.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-235) · [LMX adapter: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:242 (mdns: mdns_query_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-242) · [LMX adapter: net.lm2:4923](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4923)


<a id="method-capi_a74f2a5478d19ca2"></a>
## `mdns_record_parse_a`

Parse an A record, returns the IPv4 address in the record

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `addr` | `@struct_sockaddr_in` | Receives the IPv4/IPv6 address decoded from the DNS record. † |

**LMX result type:** `@struct_sockaddr_in`.

```c
static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )
```

**Native result:** `struct sockaddr_in *`.

**Call shape [`mdns_record_parse_a`](../net.lm2#L4824):**

```lm2
net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
```

<a id="worked-capi_a74f2a5478d19ca2"></a>
**LMX example · `mdns_record_parse_a`**

Save the address returned by `mdns_record_parse_a` and check it before accessing the data.

```lm2
@net\discovery\mdns\struct_sockaddr_in: address := net\discovery\mdns\mdns_record_parse_a(buffer size offset length addr)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**Implementation in header:** [mdns.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1536) · [LMX adapter: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

Source: [mdns.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-314) · [LMX adapter: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810) · [mdns.h:316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-316) · [LMX adapter: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810) · [mdns.h:314](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-314) · [LMX adapter: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:316 (mdns: mdns_record_parse_a)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-316) · [LMX adapter: net.lm2:4810](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4810)


<a id="method-capi_200d23e2526dfe95"></a>
## `mdns_record_parse_aaaa`

Parse an AAAA record, returns the IPv6 address in the record

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `addr` | `@struct_sockaddr_in6` | Receives the IPv4/IPv6 address decoded from the DNS record. † |

**LMX result type:** `@struct_sockaddr_in6`.

```c
static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )
```

**Native result:** `struct sockaddr_in6 *`.

**Call shape [`mdns_record_parse_aaaa`](../net.lm2#L4843):**

```lm2
net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
```

**Implementation in header:** [mdns.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1549) · [LMX adapter: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829)

Source: [mdns.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-319) · [LMX adapter: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829) · [mdns.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-321) · [LMX adapter: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829) · [mdns.h:319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-319) · [LMX adapter: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:321 (mdns: mdns_record_parse_aaaa)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-321) · [LMX adapter: net.lm2:4829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4829)


<a id="method-capi_f136557c653d82f0"></a>
## `mdns_record_parse_ptr`

Parse records functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `strbuffer` | `@char` | Destination scratch buffer for an expanded DNS name from the record. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |

**LMX result type:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

**Native result:** `mdns_string_t`.

**Call shape [`mdns_record_parse_ptr`](../net.lm2#L4783):**

```lm2
net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

<details>
<summary>Details from the library documentation</summary>

Parse a PTR record, returns the name in the record

</details>

**Implementation in header:** [mdns.h:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1504) · [LMX adapter: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767)

Source: [mdns.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-302) · [LMX adapter: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767) · [mdns.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-306) · [LMX adapter: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767) · [mdns.h:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-302) · [LMX adapter: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:306 (mdns: mdns_record_parse_ptr)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-306) · [LMX adapter: net.lm2:4767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4767)


<a id="method-capi_3863965362d81c3a"></a>
## `mdns_record_parse_srv`

Parse a SRV record, returns the priority, weight, port and name in the record

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `strbuffer` | `@char` | Destination scratch buffer for an expanded DNS name from the record. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |

**LMX result type:** `mdns_record_srv_t`.

```c
static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

**Native result:** `mdns_record_srv_t`.

**Call shape [`mdns_record_parse_srv`](../net.lm2#L4763):**

```lm2
net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

**Implementation in header:** [mdns.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1514) · [LMX adapter: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747)

Source: [mdns.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-309) · [LMX adapter: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747) · [mdns.h:311](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-311) · [LMX adapter: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747) · [mdns.h:309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-309) · [LMX adapter: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:311 (mdns: mdns_record_parse_srv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-311) · [LMX adapter: net.lm2:4747](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4747)


<a id="method-capi_d68661b4cf425fb7"></a>
## `mdns_record_parse_txt`

Parse a TXT record, returns the number of key=value records parsed and stores the key-value pairs in the supplied buffer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `records` | `@mdns_record_txt_t` | Destination array receiving the parsed TXT key/value fields. † |
| `capacity` | `size_t` | Capacity of the destination TXT-field array, measured in record entries. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )
```

**Native result:** `size_t`.

**Call shape [`mdns_record_parse_txt`](../net.lm2#L4805):**

```lm2
net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
```

**Implementation in header:** [mdns.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1562) · [LMX adapter: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788)

Source: [mdns.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-324) · [LMX adapter: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788) · [mdns.h:327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-327) · [LMX adapter: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788) · [mdns.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-324) · [LMX adapter: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:327 (mdns: mdns_record_parse_txt)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-327) · [LMX adapter: net.lm2:4788](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4788)


<a id="method-capi_bc34ebced1b41a21"></a>
## `mdns_record_update_rclass_ttl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `record` | `@mdns_record_t` | DNS resource record with its name, type, class, lifetime and typed record payload. † |
| `rclass` | `uint16_t` | DNS record class and any mDNS class flag bits used by the packet. † |
| `ttl` | `uint32_t` | Record time to live in seconds; a goodbye record uses an expired lifetime. † |

```c
static inline void mdns_record_update_rclass_ttl ( mdns_record_t * record , uint16_t rclass , uint32_t ttl )
```

**Native result:** `void`.

**Call shape [`mdns_record_update_rclass_ttl`](../net.lm2#L5355):**

```lm2
net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
```

**Implementation in header:** [mdns.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5347)

Source: [mdns.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5347)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:1287 (mdns: mdns_record_update_rclass_ttl)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287) · [LMX adapter: net.lm2:5347](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5347)


<a id="method-capi_899e7ffb87dd17c0"></a>
## `mdns_records_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `from` | `const: @struct_sockaddr` | Sender socket address supplied to callbacks for this received DNS packet. † |
| `addrlen` | `size_t` | Size of the sender socket-address structure in bytes. † |
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `@size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `type` | `mdns_entry_type_t` | DNS packet section whose entries are being parsed: question, answer, authority or additional. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |
| `records` | `size_t` | Number of DNS records to parse in the current packet section. † |
| `callback` | `mdns_record_callback_fn` | Callback invoked for DNS questions/resource records found in received packets. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_records_parse ( int sock , const struct sockaddr * from , size_t addrlen , const void * buffer , size_t size , size_t * offset , mdns_entry_type_t type , uint16_t query_id , size_t records , mdns_record_callback_fn callback , void * user_data )
```

**Native result:** `size_t`.

**Call shape [`mdns_records_parse`](../net.lm2#L5190):**

```lm2
net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
```

**Implementation in header:** [mdns.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:5161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5161)

Source: [mdns.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:5161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5161)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:776 (mdns: mdns_records_parse)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776) · [LMX adapter: net.lm2:5161](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5161)


<a id="method-capi_3fddaf01b5767298"></a>
## `mdns_socket_close`

Close a socket opened with mdns_socket_open_ipv4 and mdns_socket_open_ipv6.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |

```c
static inline void mdns_socket_close ( int sock )
```

**Native result:** `void`.

**Call shape [`mdns_socket_close`](../net.lm2#L4531):**

```lm2
net\discovery\mdns\mdns_socket_close(input_sock)
```

<a id="worked-capi_3fddaf01b5767298"></a>
**LMX example · `mdns_socket_close`**

Finish using the resource once, even when control reaches this code repeatedly.

```lm2
if: releasePending
    net\discovery\mdns\mdns_socket_close(sock)
    releasePending := 0
```

The owner sets `releasePending` after acquiring the resource. A second pass with the flag cleared skips `mdns_socket_close`.

**Implementation in header:** [mdns.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-515) · [LMX adapter: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526)

Source: [mdns.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-211) · [LMX adapter: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526) · [mdns.h:213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-213) · [LMX adapter: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526) · [mdns.h:211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-211) · [LMX adapter: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:213 (mdns: mdns_socket_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-213) · [LMX adapter: net.lm2:4526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4526)


<a id="method-capi_46072de6decf85ed"></a>
## `mdns_socket_listen`

Listen for incoming multicast DNS-SD and mDNS query requests. The socket should have been opened on port MDNS_PORT using one of the mdns open or setup socket functions. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of queries parsed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `callback` | `mdns_record_callback_fn` | Callback invoked for DNS questions/resource records found in received packets. † |
| `user_data` | `@` | Application-defined context associated with this operation or object. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_socket_listen ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

**Native result:** `size_t`.

**Call shape [`mdns_socket_listen`](../net.lm2#L4982):**

```lm2
net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
```

**Implementation in header:** [mdns.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-983) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

Source: [mdns.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-215) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950) · [mdns.h:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-220) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950) · [mdns.h:215](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-215) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:220 (mdns: mdns_socket_listen)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-220) · [LMX adapter: net.lm2:4950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4950)


<a id="method-capi_1f6234831ce23796"></a>
## `mdns_socket_open_ipv4`

mDNS/DNS-SD public API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `saddr` | `const: @struct_sockaddr_in` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_open_ipv4 ( const struct sockaddr_in * saddr )
```

**Native result:** `int`.

**Call shape [`mdns_socket_open_ipv4`](../net.lm2#L5402):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
```

<details>
<summary>Details from the library documentation</summary>

Open and setup a IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass
in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To
send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a
random user level ephemeral port. To run discovery service listening for incoming discoveries
and queries, you must set MDNS_PORT as port.

</details>

**Implementation in header:** [mdns.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-387) · [LMX adapter: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395)

Source: [mdns.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-177) · [LMX adapter: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395) · [mdns.h:185](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-185) · [LMX adapter: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395) · [mdns.h:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-177) · [LMX adapter: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:185 (mdns: mdns_socket_open_ipv4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-185) · [LMX adapter: net.lm2:5395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5395)


<a id="method-capi_8717cb23910b640f"></a>
## `mdns_socket_open_ipv6`

Open and setup a IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `saddr` | `const: @struct_sockaddr_in6` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )
```

**Native result:** `int`.

**Call shape [`mdns_socket_open_ipv6`](../net.lm2#L5417):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
```

**Implementation in header:** [mdns.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-451) · [LMX adapter: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407)

Source: [mdns.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-195) · [LMX adapter: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407) · [mdns.h:201](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-201) · [LMX adapter: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407) · [mdns.h:195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-195) · [LMX adapter: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:201 (mdns: mdns_socket_open_ipv6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-201) · [LMX adapter: net.lm2:5407](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5407)


<a id="method-capi_f95f9e332768de1b"></a>
## `mdns_socket_setup_ipv4`

Setup an already opened IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `saddr` | `const: @struct_sockaddr_in` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )
```

**Native result:** `int`.

**Call shape [`mdns_socket_setup_ipv4`](../net.lm2#L5139):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
```

<a id="worked-capi_f95f9e332768de1b"></a>
**LMX example · `mdns_socket_setup_ipv4`**

Compare the result of `mdns_socket_setup_ipv4` with a reference value `expected` of the same type.

```lm2
int:
    observed := net\discovery\mdns\mdns_socket_setup_ipv4(sock saddr)
    matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**Implementation in header:** [mdns.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-399) · [LMX adapter: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127)

Source: [mdns.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-187) · [LMX adapter: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127) · [mdns.h:193](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-193) · [LMX adapter: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127) · [mdns.h:187](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-187) · [LMX adapter: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:193 (mdns: mdns_socket_setup_ipv4)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-193) · [LMX adapter: net.lm2:5127](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5127)


<a id="method-capi_33d90b6d763b00af"></a>
## `mdns_socket_setup_ipv6`

Setup an already opened IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `saddr` | `const: @struct_sockaddr_in6` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )
```

**Native result:** `int`.

**Call shape [`mdns_socket_setup_ipv6`](../net.lm2#L5156):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
```

**Implementation in header:** [mdns.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-463) · [LMX adapter: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144)

Source: [mdns.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-203) · [LMX adapter: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144) · [mdns.h:209](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-209) · [LMX adapter: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144) · [mdns.h:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-203) · [LMX adapter: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:209 (mdns: mdns_socket_setup_ipv6)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-209) · [LMX adapter: net.lm2:5144](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5144)


<a id="method-capi_8e59e636acd9c41b"></a>
## `mdns_string_equal`

Compare if two strings are equal. If the strings are equal it returns >0 and the offset variables are updated to the end of the corresponding strings. If the strings are not equal it returns 0 and the offset variables are NOT updated.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer_lhs` | `const: @` | One of the DNS packets containing the encoded name being compared. † |
| `size_lhs` | `size_t` | Available byte size of the corresponding DNS packet. † |
| `ofs_lhs` | `@size_t` | Position of the corresponding encoded DNS name, advanced while comparing its labels. † |
| `buffer_rhs` | `const: @` | One of the DNS packets containing the encoded name being compared. † |
| `size_rhs` | `size_t` | Available byte size of the corresponding DNS packet. † |
| `ofs_rhs` | `@size_t` | Position of the corresponding encoded DNS name, advanced while comparing its labels. † |

**LMX result type:** `int`.

```c
static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )
```

**Native result:** `int`.

**Call shape [`mdns_string_equal`](../net.lm2#L4707):**

```lm2
net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
```

**Implementation in header:** [mdns.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-583) · [LMX adapter: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689)

Source: [mdns.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-341) · [LMX adapter: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689) · [mdns.h:345](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-345) · [LMX adapter: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689) · [mdns.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-341) · [LMX adapter: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:345 (mdns: mdns_string_equal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-345) · [LMX adapter: net.lm2:4689](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4689)


<a id="method-capi_642a96e44e5c447d"></a>
## `mdns_string_extract`

Internal functions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `@size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |

**LMX result type:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )
```

**Native result:** `mdns_string_t`.

**Call shape [`mdns_string_extract`](../net.lm2#L4728):**

```lm2
net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
```

**Implementation in header:** [mdns.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-624) · [LMX adapter: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712)

Source: [mdns.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-330) · [LMX adapter: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712) · [mdns.h:333](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-333) · [LMX adapter: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712) · [mdns.h:330](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-330) · [LMX adapter: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:333 (mdns: mdns_string_extract)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-333) · [LMX adapter: net.lm2:4712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4712)


<a id="method-capi_884a7667dd951244"></a>
## `mdns_string_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const: @char` | Character data processed by this text operation. † |
| `length` | `size_t` | Length of the supplied DNS name/text in bytes. † |
| `c` | `char` | Character to find in the supplied DNS-name text. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )
```

**Native result:** `size_t`.

**Call shape [`mdns_string_find`](../net.lm2#L4668):**

```lm2
net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
```

**Implementation in header:** [mdns.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-720) · [LMX adapter: net.lm2:4656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4656)

Source: [mdns.h:339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-339) · [LMX adapter: net.lm2:4656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4656)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:339 (mdns: mdns_string_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-339) · [LMX adapter: net.lm2:4656](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4656)


<a id="method-capi_b09883d699f0366e"></a>
## `mdns_string_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `name` | `const: @char` | DNS service/host name to encode in the question or record. † |
| `length` | `size_t` | Length of the supplied DNS name/text in bytes. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_string_make`](../net.lm2#L5212):**

```lm2
net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
```

**Implementation in header:** [mdns.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-738) · [LMX adapter: net.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5195)

Source: [mdns.h:349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-349) · [LMX adapter: net.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:349 (mdns: mdns_string_make)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-349) · [LMX adapter: net.lm2:5195](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5195)

<a id="scenario-more_systems_mdns_name"></a>
**Pack a domain name into mDNS wire format**

The name printer.local. travels as length-prefixed labels rather than an ordinary string. Encode it in a buffer without sending a packet.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"

MoreSystemsMdnsName:
    return: int
    run:
        [64]uchar: wire
        [64]char: decoded
        Standard\memset(@wire[0] 0 64)
        size_t: offset := 0
        @: end := net\discovery\mdns\mdns_string_make(@wire[0] 64 @wire[0] "printer.local." 14 0)
        Standard\assert(end = @wire[15] && wire[0] = 7 && wire[8] = 5 && wire[14] = 0)
        net\discovery\mdns\mdns_string_t: name := net\discovery\mdns\mdns_string_extract(@wire[0] 15 @offset @decoded[0] 64)
        Standard\assert(name\length = 14 && Standard\memcmp(name\str "printer.local." 14) = 0)
        Standard\assert(offset = 15)
        Standard\puts("mDNS name: printer.local.; wire bytes = 15")
        return: 0
```

Reading it back restores the original name and advances the offset just past the terminating zero byte.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_mdns_name.lm3&lang=en&ref=main#line-1)


<a id="method-capi_bed42eb848210876"></a>
## `mdns_string_make_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `ref_offset` | `size_t` | Packet-relative byte offset of the DNS name reused by a compression reference. † |

**LMX result type:** `@`.

```c
static inline void * mdns_string_make_ref ( void * data , size_t capacity , size_t ref_offset )
```

**Native result:** `void *`.

**Call shape [`mdns_string_make_ref`](../net.lm2#L5306):**

```lm2
net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
```

**Implementation in header:** [mdns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5298)

Source: [mdns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5298)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:731 (mdns: mdns_string_make_ref)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731) · [LMX adapter: net.lm2:5298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5298)


<a id="method-capi_32f779f0e904eadb"></a>
## `mdns_string_skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `@size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

**LMX result type:** `int`.

```c
static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )
```

**Native result:** `int`.

**Call shape [`mdns_string_skip`](../net.lm2#L4684):**

```lm2
net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
```

**Implementation in header:** [mdns.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-563) · [LMX adapter: net.lm2:4673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4673)

Source: [mdns.h:336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-336) · [LMX adapter: net.lm2:4673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4673)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:336 (mdns: mdns_string_skip)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-336) · [LMX adapter: net.lm2:4673](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4673)


<a id="method-capi_402df844843cc741"></a>
## `mdns_string_table_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

```c
static inline void mdns_string_table_add ( mdns_string_table_t * string_table , size_t offset )
```

**Native result:** `void`.

**Call shape [`mdns_string_table_add`](../net.lm2#L5390):**

```lm2
net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
```

**Implementation in header:** [mdns.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5382)

Source: [mdns.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5382)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:706 (mdns: mdns_string_table_add)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706) · [LMX adapter: net.lm2:5382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5382)


<a id="method-capi_86c71b9670a73bb6"></a>
## `mdns_string_table_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Byte bound of the encoded DNS packet examined while looking for an existing name-compression suffix. † |
| `str` | `const: @char` | Character data processed by this text operation. † |
| `first_length` | `size_t` | Length in bytes of the first name component used in the compression-table lookup. † |
| `total_length` | `size_t` | Total byte length of the name considered for compression-table reuse. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )
```

**Native result:** `size_t`.

**Call shape [`mdns_string_table_find`](../net.lm2#L5377):**

```lm2
net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
```

**Implementation in header:** [mdns.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-662) · [LMX adapter: net.lm2:5360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5360)

Source: [mdns.h:353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-353) · [LMX adapter: net.lm2:5360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5360)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:353 (mdns: mdns_string_table_find)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-353) · [LMX adapter: net.lm2:5360](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-5360)


<a id="method-capi_934c8b2d08754182"></a>
## `mdns_unicast_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `address` | `const: @` | Destination socket address for the unicast DNS packet. † |
| `address_size` | `size_t` | Length or extent of the data referenced by `address`. † |
| `buffer` | `const: @` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |

**LMX result type:** `int`.

```c
static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )
```

**Native result:** `int`.

**Call shape [`mdns_unicast_send`](../net.lm2#L4877):**

```lm2
net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
```

**Implementation in header:** [mdns.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4863)

Source: [mdns.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4863)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [C source: mdns.h:810 (mdns: mdns_unicast_send)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810) · [LMX adapter: net.lm2:4863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-4863)
