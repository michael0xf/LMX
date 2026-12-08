# network_extra:mdns — method reference

Pinned source version: `snapshot a569c4759bd4`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_a84d9e26160c5561"></a>
## `mdns_announce_multicast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `@const_mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `@const_mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable multicast mDNS announcement (as an unsolicited answer) with variable number of records.Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error. Use this on service startup to announce your instance to the local network.

**Native result:** `int`.

**Call shape [`mdns_announce_multicast`](../net.lm2#L4875):**

```lm2
net\discovery\mdns\mdns_announce_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1485)

Source: [mdns.h:287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L287) · [mdns.h:291](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291) · [mdns.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L287)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_announce_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)


<a id="method-capi_ec2f65bceca4d6f8"></a>
## `mdns_answer_add_question_unicast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `record_type` | `mdns_record_type_t` | DNS resource-record type of the question or answer. † |
| `name` | `const_char_ptr` | DNS service/host name to encode in the question or record. † |
| `name_length` | `size_t` | Length or extent of the data referenced by `name`. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_answer_add_question_unicast`](../net.lm2#L5060):**

```lm2
net\discovery\mdns\mdns_answer_add_question_unicast(input_buffer input_capacity input_data input_record_type input_name input_name_length input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1195](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1195)

Source: [mdns.h:1195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_question_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)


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

**Call shape [`mdns_answer_add_record`](../net.lm2#L5029):**

```lm2
net\discovery\mdns\mdns_answer_add_record(input_buffer input_capacity input_data input_record input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1229)

Source: [mdns.h:1229](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)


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

**Call shape [`mdns_answer_add_record_header`](../net.lm2#L5038):**

```lm2
net\discovery\mdns\mdns_answer_add_record_header(input_buffer input_capacity input_data input_record input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1212](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1212)

Source: [mdns.h:1212](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_record_header](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)


<a id="method-capi_d7ade5cc4a9564e6"></a>
## `mdns_answer_add_txt_record`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `records` | `@const_mdns_record_t` | Source array of DNS resource-record descriptors. † |
| `record_count` | `size_t` | Number of resource-record descriptors in the supplied array. † |
| `rclass` | `uint16_t` | DNS record class and any mDNS class flag bits used by the packet. † |
| `ttl` | `uint32_t` | Record time to live in seconds; a goodbye record uses an expired lifetime. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_answer_add_txt_record`](../net.lm2#L5084):**

```lm2
net\discovery\mdns\mdns_answer_add_txt_record(input_buffer input_capacity input_data input_records input_record_count input_rclass input_ttl input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1299](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1299)

Source: [mdns.h:1299](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_add_txt_record](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)


<a id="method-capi_bc5da6d05ca907af"></a>
## `mdns_answer_get_record_count`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `records` | `@const_mdns_record_t` | Source array of DNS resource-record descriptors. † |
| `record_count` | `size_t` | Number of resource-record descriptors in the supplied array. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )
```

**Native result:** `uint16_t`.

**Call shape [`mdns_answer_get_record_count`](../net.lm2#L5134):**

```lm2
net\discovery\mdns\mdns_answer_get_record_count(input_records input_record_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1349)

Source: [mdns.h:1349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_get_record_count](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)


<a id="method-capi_0ab316597d6a7642"></a>
## `mdns_answer_multicast_rclass_ttl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `@const_mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `@const_mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |
| `rclass` | `uint16_t` | DNS record class and any mDNS class flag bits used by the packet. † |
| `ttl` | `uint32_t` | Record time to live in seconds; a goodbye record uses an expired lifetime. † |

**LMX result type:** `int`.

```c
static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )
```

**Native result:** `int`.

**Call shape [`mdns_answer_multicast_rclass_ttl`](../net.lm2#L4848):**

```lm2
net\discovery\mdns\mdns_answer_multicast_rclass_ttl(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count input_rclass input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1427)

Source: [mdns.h:1427](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_answer_multicast_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)


<a id="method-capi_da7693767397058a"></a>
## `mdns_discovery_recv`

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

Recieve unicast responses to a DNS-SD sent with mdns_discovery_send. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

**Native result:** `size_t`.

**Call shape [`mdns_discovery_recv`](../net.lm2#L4784):**

```lm2
net\discovery\mdns\mdns_discovery_recv(input_sock input_buffer input_capacity input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-879)

Source: [mdns.h:228](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L228) · [mdns.h:232](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232) · [mdns.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L228)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_discovery_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)


<a id="method-capi_1a17c528ee5ca7a0"></a>
## `mdns_discovery_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |

**LMX result type:** `int`.

```c
static inline int mdns_discovery_send ( int sock )
```

Send a multicast DNS-SD reqeuest on the given socket to discover available services. Returns 0 on success, or <0 if error.

**Native result:** `int`.

**Call shape [`mdns_discovery_send`](../net.lm2#L4379):**

```lm2
net\discovery\mdns\mdns_discovery_send(input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-874)

Source: [mdns.h:223](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L223) · [mdns.h:226](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226) · [mdns.h:223](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L223)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_discovery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)


<a id="method-capi_2c56395c37e49ceb"></a>
## `mdns_get_next_substring`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `rawdata` | `const_void_ptr` | Raw DNS packet bytes containing the encoded label sequence. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

**LMX result type:** `mdns_string_pair_t`.

```c
static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )
```

**Native result:** `mdns_string_pair_t`.

**Call shape [`mdns_get_next_substring`](../net.lm2#L4564):**

```lm2
net\discovery\mdns\mdns_get_next_substring(input_rawdata input_size input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:529](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-529)

Source: [mdns.h:529](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_get_next_substring](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)


<a id="method-capi_7d9b2d5a0eda1c06"></a>
## `mdns_goodbye_multicast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `@const_mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `@const_mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable multicast mDNS announcement. Use this on service end for removing the resource from the local network. The records must be identical to the according announcement.

**Native result:** `int`.

**Call shape [`mdns_goodbye_multicast`](../net.lm2#L4889):**

```lm2
net\discovery\mdns\mdns_goodbye_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1494](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1494)

Source: [mdns.h:295](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L295) · [mdns.h:298](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298) · [mdns.h:295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L295)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_goodbye_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)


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

**Call shape [`mdns_htonl`](../net.lm2#L5122):**

```lm2
net\discovery\mdns\mdns_htonl(input_data input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-380)

Source: [mdns.h:380](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_htonl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)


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

**Call shape [`mdns_htons`](../net.lm2#L5110):**

```lm2
net\discovery\mdns\mdns_htons(input_data input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-373)

Source: [mdns.h:373](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_htons](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)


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

**Call shape [`mdns_is_string_ref`](../net.lm2#L5233):**

```lm2
net\discovery\mdns\mdns_is_string_ref(input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-524)

Source: [mdns.h:524](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_is_string_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)


<a id="method-capi_ea92f8e9c5dd89c4"></a>
## `mdns_multicast_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |

**LMX result type:** `int`.

```c
static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )
```

**Native result:** `int`.

**Call shape [`mdns_multicast_send`](../net.lm2#L4679):**

```lm2
net\discovery\mdns\mdns_multicast_send(input_sock input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-819)

Source: [mdns.h:819](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_multicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)


<a id="method-capi_5571ffa97b189815"></a>
## `mdns_multiquery_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `query` | `@const_mdns_query_t` | Array of DNS questions, each giving a record type and name. † |
| `count` | `size_t` | Number of DNS questions in the query array. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |

**LMX result type:** `int`.

```c
static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )
```

Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. Each additional service name query consists of a triplet - a record type (mdns_record_type_t), a name string pointer (const char*) and a name length (size_t). The list of variable arguments should be terminated with a record type of 0. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

**Native result:** `int`.

**Call shape [`mdns_multiquery_send`](../net.lm2#L4929):**

```lm2
net\discovery\mdns\mdns_multiquery_send(input_sock input_query input_count input_buffer input_capacity input_query_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1074)

Source: [mdns.h:245](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L245) · [mdns.h:254](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254) · [mdns.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L245)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_multiquery_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)


<a id="method-capi_378426872175fead"></a>
## `mdns_ntohl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Source address of an integer encoded in network byte order. † |

**LMX result type:** `uint32_t`.

```c
static inline uint32_t mdns_ntohl ( const void * data )
```

**Native result:** `uint32_t`.

**Call shape [`mdns_ntohl`](../net.lm2#L4367):**

```lm2
net\discovery\mdns\mdns_ntohl(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-366)

Source: [mdns.h:366](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_ntohl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)


<a id="method-capi_37a84d2fbf02d1ca"></a>
## `mdns_ntohs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `const_void_ptr` | Source address of an integer encoded in network byte order. † |

**LMX result type:** `uint16_t`.

```c
static inline uint16_t mdns_ntohs ( const void * data )
```

Implementations

**Native result:** `uint16_t`.

**Call shape [`mdns_ntohs`](../net.lm2#L4358):**

```lm2
net\discovery\mdns\mdns_ntohs(input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-359)

Source: [mdns.h:356](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L356) · [mdns.h:359](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359) · [mdns.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L356)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_ntohs](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)


<a id="method-capi_981c2be807c5abac"></a>
## `mdns_query_answer_multicast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `@const_mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `@const_mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable multicast mDNS query answer to any question with variable number of records. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error.

**Native result:** `int`.

**Call shape [`mdns_query_answer_multicast`](../net.lm2#L4905):**

```lm2
net\discovery\mdns\mdns_query_answer_multicast(input_sock input_buffer input_capacity input_answer input_authority input_authority_count input_additional input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1476)

Source: [mdns.h:278](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L278) · [mdns.h:283](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283) · [mdns.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L278)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_answer_multicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)


<a id="method-capi_2cc0bd03e586fe76"></a>
## `mdns_query_answer_unicast`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `address` | `const_void_ptr` | Destination socket address for the unicast DNS packet. † |
| `address_size` | `size_t` | Length or extent of the data referenced by `address`. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |
| `record_type` | `mdns_record_type_t` | DNS resource-record type of the question or answer. † |
| `name` | `const_char_ptr` | DNS service/host name to encode in the question or record. † |
| `name_length` | `size_t` | Length or extent of the data referenced by `name`. † |
| `answer` | `mdns_record_t` | Primary DNS answer record, carrying its name, type and type-specific record data. † |
| `authority` | `@const_mdns_record_t` | Array of DNS records included in the authority section. † |
| `authority_count` | `size_t` | Number of entries in `authority`. † |
| `additional` | `@const_mdns_record_t` | Array of supplemental DNS records included in the additional section. † |
| `additional_count` | `size_t` | Number of entries in `additional`. † |

**LMX result type:** `int`.

```c
static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable unicast mDNS query answer to any question with variable number of records to the given address. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. The record type and name should match the data from the query recieved. Returns 0 if success, or <0 if error.

**Native result:** `int`.

**Call shape [`mdns_query_answer_unicast`](../net.lm2#L4737):**

```lm2
net\discovery\mdns\mdns_query_answer_unicast(input_sock input_address input_address_size input_buffer input_capacity input_query_id input_record_type input_name input_name_length input_answer input_authority input_authority_count input_additional input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1363)

Source: [mdns.h:266](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L266) · [mdns.h:272](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272) · [mdns.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L266)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_answer_unicast](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)


<a id="method-capi_72f6900ad2547067"></a>
## `mdns_query_recv`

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

Receive unicast responses to a mDNS query sent with mdns_[multi]query_send, optionally filtering out any responses not matching the given query ID. Set the query ID to 0 to parse all responses, even if it is not matching the query ID set in a specific query. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

**Native result:** `size_t`.

**Call shape [`mdns_query_recv`](../net.lm2#L4820):**

```lm2
net\discovery\mdns\mdns_query_recv(input_sock input_buffer input_capacity input_callback input_user_data input_query_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1128](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1128)

Source: [mdns.h:257](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L257) · [mdns.h:263](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263) · [mdns.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L257)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_recv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)


<a id="method-capi_780cb7c04ca944dc"></a>
## `mdns_query_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `type` | `mdns_record_type_t` | DNS resource-record type to request. † |
| `name` | `const_char_ptr` | DNS service/host name to encode in the question or record. † |
| `length` | `size_t` | Length of the supplied DNS name/text in bytes. † |
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `query_id` | `uint16_t` | DNS query transaction identifier used in outgoing packets or to select matching replies. † |

**LMX result type:** `int`.

```c
static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )
```

Send a multicast mDNS query on the given socket for the given service name. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

**Native result:** `int`.

**Call shape [`mdns_query_send`](../net.lm2#L4763):**

```lm2
net\discovery\mdns\mdns_query_send(input_sock input_type input_name input_length input_buffer input_capacity input_query_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1064)

Source: [mdns.h:235](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L235) · [mdns.h:242](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242) · [mdns.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L235)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_query_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)


<a id="method-capi_a74f2a5478d19ca2"></a>
## `mdns_record_parse_a`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `addr` | `@struct_sockaddr_in` | Receives the IPv4/IPv6 address decoded from the DNS record. † |

**LMX result type:** `@struct_sockaddr_in`.

```c
static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )
```

Parse an A record, returns the IPv4 address in the record

**Native result:** `struct sockaddr_in *`.

**Call shape [`mdns_record_parse_a`](../net.lm2#L4646):**

```lm2
net\discovery\mdns\mdns_record_parse_a(input_buffer input_size input_offset input_length input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1536](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1536)

Source: [mdns.h:314](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L314) · [mdns.h:316](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316) · [mdns.h:314](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L314)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_a](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)


<a id="method-capi_200d23e2526dfe95"></a>
## `mdns_record_parse_aaaa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `addr` | `@struct_sockaddr_in6` | Receives the IPv4/IPv6 address decoded from the DNS record. † |

**LMX result type:** `@struct_sockaddr_in6`.

```c
static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )
```

Parse an AAAA record, returns the IPv6 address in the record

**Native result:** `struct sockaddr_in6 *`.

**Call shape [`mdns_record_parse_aaaa`](../net.lm2#L4665):**

```lm2
net\discovery\mdns\mdns_record_parse_aaaa(input_buffer input_size input_offset input_length input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1549)

Source: [mdns.h:319](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L319) · [mdns.h:321](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321) · [mdns.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L319)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_aaaa](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)


<a id="method-capi_f136557c653d82f0"></a>
## `mdns_record_parse_ptr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `strbuffer` | `@char` | Destination scratch buffer for an expanded DNS name from the record. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |

**LMX result type:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

Parse records functions

Parse a PTR record, returns the name in the record

**Native result:** `mdns_string_t`.

**Call shape [`mdns_record_parse_ptr`](../net.lm2#L4605):**

```lm2
net\discovery\mdns\mdns_record_parse_ptr(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1504)

Source: [mdns.h:302](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L302) · [mdns.h:306](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306) · [mdns.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L302)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_ptr](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)


<a id="method-capi_3863965362d81c3a"></a>
## `mdns_record_parse_srv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `strbuffer` | `@char` | Destination scratch buffer for an expanded DNS name from the record. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |

**LMX result type:** `mdns_record_srv_t`.

```c
static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

Parse a SRV record, returns the priority, weight, port and name in the record

**Native result:** `mdns_record_srv_t`.

**Call shape [`mdns_record_parse_srv`](../net.lm2#L4585):**

```lm2
net\discovery\mdns\mdns_record_parse_srv(input_buffer input_size input_offset input_length input_strbuffer input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1514](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1514)

Source: [mdns.h:309](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L309) · [mdns.h:311](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311) · [mdns.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L309)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_srv](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)


<a id="method-capi_d68661b4cf425fb7"></a>
## `mdns_record_parse_txt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `length` | `size_t` | Byte length of the record data at the supplied packet offset. † |
| `records` | `@mdns_record_txt_t` | Destination array receiving the parsed TXT key/value fields. † |
| `capacity` | `size_t` | Capacity of the destination TXT-field array, measured in record entries. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )
```

Parse a TXT record, returns the number of key=value records parsed and stores the key-value pairs in the supplied buffer

**Native result:** `size_t`.

**Call shape [`mdns_record_parse_txt`](../net.lm2#L4627):**

```lm2
net\discovery\mdns\mdns_record_parse_txt(input_buffer input_size input_offset input_length input_records input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1562)

Source: [mdns.h:324](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L324) · [mdns.h:327](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327) · [mdns.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L324)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_parse_txt](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)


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

**Call shape [`mdns_record_update_rclass_ttl`](../net.lm2#L5147):**

```lm2
net\discovery\mdns\mdns_record_update_rclass_ttl(input_record input_rclass input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-1287)

Source: [mdns.h:1287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_record_update_rclass_ttl](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)


<a id="method-capi_899e7ffb87dd17c0"></a>
## `mdns_records_parse`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `from` | `@const_struct_sockaddr` | Sender socket address supplied to callbacks for this received DNS packet. † |
| `addrlen` | `size_t` | Size of the sender socket-address structure in bytes. † |
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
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

**Call shape [`mdns_records_parse`](../net.lm2#L4991):**

```lm2
net\discovery\mdns\mdns_records_parse(input_sock input_from input_addrlen input_buffer input_size input_offset input_type input_query_id input_records input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:776](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-776)

Source: [mdns.h:776](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_records_parse](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)


<a id="method-capi_3fddaf01b5767298"></a>
## `mdns_socket_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |

```c
static inline void mdns_socket_close ( int sock )
```

Close a socket opened with mdns_socket_open_ipv4 and mdns_socket_open_ipv6.

**Native result:** `void`.

**Call shape [`mdns_socket_close`](../net.lm2#L4388):**

```lm2
net\discovery\mdns\mdns_socket_close(input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-515)

Source: [mdns.h:211](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L211) · [mdns.h:213](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213) · [mdns.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L211)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_close](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)


<a id="method-capi_46072de6decf85ed"></a>
## `mdns_socket_listen`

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

Listen for incoming multicast DNS-SD and mDNS query requests. The socket should have been opened on port MDNS_PORT using one of the mdns open or setup socket functions. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of queries parsed.

**Native result:** `size_t`.

**Call shape [`mdns_socket_listen`](../net.lm2#L4796):**

```lm2
net\discovery\mdns\mdns_socket_listen(input_sock input_buffer input_capacity input_callback input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-983)

Source: [mdns.h:215](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L215) · [mdns.h:220](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220) · [mdns.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L215)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_listen](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)


<a id="method-capi_1f6234831ce23796"></a>
## `mdns_socket_open_ipv4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `saddr` | `@const_struct_sockaddr_in` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_open_ipv4 ( const struct sockaddr_in * saddr )
```

mDNS/DNS-SD public API

Open and setup a IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass
in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To
send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a
random user level ephemeral port. To run discovery service listening for incoming discoveries
and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape [`mdns_socket_open_ipv4`](../net.lm2#L5189):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv4(input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-387)

Source: [mdns.h:177](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L177) · [mdns.h:185](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185) · [mdns.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L177)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_open_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)


<a id="method-capi_8717cb23910b640f"></a>
## `mdns_socket_open_ipv6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `saddr` | `@const_struct_sockaddr_in6` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )
```

Open and setup a IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape [`mdns_socket_open_ipv6`](../net.lm2#L5203):**

```lm2
net\discovery\mdns\mdns_socket_open_ipv6(input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-451)

Source: [mdns.h:195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L195) · [mdns.h:201](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201) · [mdns.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L195)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_open_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)


<a id="method-capi_f95f9e332768de1b"></a>
## `mdns_socket_setup_ipv4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `saddr` | `@const_struct_sockaddr_in` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )
```

Setup an already opened IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape [`mdns_socket_setup_ipv4`](../net.lm2#L4945):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv4(input_sock input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-399)

Source: [mdns.h:187](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L187) · [mdns.h:193](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193) · [mdns.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L187)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_setup_ipv4](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)


<a id="method-capi_33d90b6d763b00af"></a>
## `mdns_socket_setup_ipv6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `saddr` | `@const_struct_sockaddr_in6` | Local IPv4/IPv6 socket address selecting the interface/address for multicast DNS. † |

**LMX result type:** `int`.

```c
static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )
```

Setup an already opened IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape [`mdns_socket_setup_ipv6`](../net.lm2#L4961):**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv6(input_sock input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:463](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-463)

Source: [mdns.h:203](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L203) · [mdns.h:209](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209) · [mdns.h:203](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L203)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_socket_setup_ipv6](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)


<a id="method-capi_8e59e636acd9c41b"></a>
## `mdns_string_equal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer_lhs` | `const_void_ptr` | One of the DNS packets containing the encoded name being compared. † |
| `size_lhs` | `size_t` | Available byte size of the corresponding DNS packet. † |
| `ofs_lhs` | `@size_t` | Position of the corresponding encoded DNS name, advanced while comparing its labels. † |
| `buffer_rhs` | `const_void_ptr` | One of the DNS packets containing the encoded name being compared. † |
| `size_rhs` | `size_t` | Available byte size of the corresponding DNS packet. † |
| `ofs_rhs` | `@size_t` | Position of the corresponding encoded DNS name, advanced while comparing its labels. † |

**LMX result type:** `int`.

```c
static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )
```

Compare if two strings are equal. If the strings are equal it returns >0 and the offset variables are updated to the end of the corresponding strings. If the strings are not equal it returns 0 and the offset variables are NOT updated.

**Native result:** `int`.

**Call shape [`mdns_string_equal`](../net.lm2#L4531):**

```lm2
net\discovery\mdns\mdns_string_equal(input_buffer_lhs input_size_lhs input_ofs_lhs input_buffer_rhs input_size_rhs input_ofs_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-583)

Source: [mdns.h:341](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L341) · [mdns.h:345](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345) · [mdns.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L341)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_equal](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)


<a id="method-capi_642a96e44e5c447d"></a>
## `mdns_string_extract`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `@size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |
| `str` | `@char` | Character data processed by this text operation. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |

**LMX result type:** `mdns_string_t`.

```c
static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )
```

Internal functions

**Native result:** `mdns_string_t`.

**Call shape [`mdns_string_extract`](../net.lm2#L4550):**

```lm2
net\discovery\mdns\mdns_string_extract(input_buffer input_size input_offset input_str input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-624)

Source: [mdns.h:330](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L330) · [mdns.h:333](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333) · [mdns.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/mdns/mdns.h#L330)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_extract](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)


<a id="method-capi_884a7667dd951244"></a>
## `mdns_string_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `length` | `size_t` | Length of the supplied DNS name/text in bytes. † |
| `c` | `char` | Character to find in the supplied DNS-name text. † |
| `offset` | `size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )
```

**Native result:** `size_t`.

**Call shape [`mdns_string_find`](../net.lm2#L4494):**

```lm2
net\discovery\mdns\mdns_string_find(input_str input_length input_c input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:720](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-720)

Source: [mdns.h:339](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)


<a id="method-capi_b09883d699f0366e"></a>
## `mdns_string_make`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `@` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Available destination/work-buffer capacity in bytes. † |
| `data` | `@` | Current destination cursor within the DNS packet where the next encoded field is written. † |
| `name` | `const_char_ptr` | DNS service/host name to encode in the question or record. † |
| `length` | `size_t` | Length of the supplied DNS name/text in bytes. † |
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |

**LMX result type:** `@`.

```c
static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape [`mdns_string_make`](../net.lm2#L5011):**

```lm2
net\discovery\mdns\mdns_string_make(input_buffer input_capacity input_data input_name input_length input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:738](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-738)

Source: [mdns.h:349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_make](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)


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

**Call shape [`mdns_string_make_ref`](../net.lm2#L5098):**

```lm2
net\discovery\mdns\mdns_string_make_ref(input_data input_capacity input_ref_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-731)

Source: [mdns.h:731](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_make_ref](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)


<a id="method-capi_32f779f0e904eadb"></a>
## `mdns_string_skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |
| `offset` | `@size_t` | Byte position within the supplied packet/name; pointer forms are advanced as encoded content is consumed. † |

**LMX result type:** `int`.

```c
static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )
```

**Native result:** `int`.

**Call shape [`mdns_string_skip`](../net.lm2#L4508):**

```lm2
net\discovery\mdns\mdns_string_skip(input_buffer input_size input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-563)

Source: [mdns.h:336](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_skip](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)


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

**Call shape [`mdns_string_table_add`](../net.lm2#L5178):**

```lm2
net\discovery\mdns\mdns_string_table_add(input_string_table input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-706)

Source: [mdns.h:706](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_table_add](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)


<a id="method-capi_86c71b9670a73bb6"></a>
## `mdns_string_table_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `string_table` | `@mdns_string_table_t` | DNS name-compression table recording prior label offsets within the packet. † |
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `capacity` | `size_t` | Byte bound of the encoded DNS packet examined while looking for an existing name-compression suffix. † |
| `str` | `const_char_ptr` | Character data processed by this text operation. † |
| `first_length` | `size_t` | Length in bytes of the first name component used in the compression-table lookup. † |
| `total_length` | `size_t` | Total byte length of the name considered for compression-table reuse. † |

**LMX result type:** `size_t`.

```c
static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )
```

**Native result:** `size_t`.

**Call shape [`mdns_string_table_find`](../net.lm2#L5167):**

```lm2
net\discovery\mdns\mdns_string_table_find(input_string_table input_buffer input_capacity input_str input_first_length input_total_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-662)

Source: [mdns.h:353](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_string_table_find](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)


<a id="method-capi_934c8b2d08754182"></a>
## `mdns_unicast_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sock` | `int` | UDP socket used for multicast DNS queries, responses or packet reception. † |
| `address` | `const_void_ptr` | Destination socket address for the unicast DNS packet. † |
| `address_size` | `size_t` | Length or extent of the data referenced by `address`. † |
| `buffer` | `const_void_ptr` | DNS packet buffer used by this operation: encoded input for parsing/sending or working storage for receiving/building the packet. † |
| `size` | `size_t` | Available length of the encoded DNS packet in bytes. † |

**LMX result type:** `int`.

```c
static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )
```

**Native result:** `int`.

**Call shape [`mdns_unicast_send`](../net.lm2#L4697):**

```lm2
net\discovery\mdns\mdns_unicast_send(input_sock input_address input_address_size input_buffer input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [mdns.h:810](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fmdns%2Fmdns.h&lang=en#line-810)

Source: [mdns.h:810](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Domain Name System](https://en.wikipedia.org/wiki/Domain_Name_System) · [Wikipedia: Multicast DNS](https://en.wikipedia.org/wiki/Multicast_DNS) · [Repository: mdns: mdns_unicast_send](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)
