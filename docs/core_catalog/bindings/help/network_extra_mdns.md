# network_extra:mdns — method reference

Pinned source version: `snapshot a569c4759bd4`. License: Unlicense.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_a84d9e26160c5561"></a>
## `mdns_announce_multicast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `answer` | `mdns_record_t` | Parameter of the source C declaration. |
| `authority` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `authority_count` | `size_t` | Parameter of the source C declaration. |
| `additional` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `additional_count` | `size_t` | Parameter of the source C declaration. |

```c
static inline int mdns_announce_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable multicast mDNS announcement (as an unsolicited answer) with variable number of records.Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error. Use this on service startup to announce your instance to the local network.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_announce_multicast(sock := input_sock; buffer := input_buffer; capacity := input_capacity; answer := input_answer; authority := input_authority; authority_count := input_authority_count; additional := input_additional; additional_count := input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L287) · [mdns.h:291](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L291)


<a id="method-capi_ec2f65bceca4d6f8"></a>
## `mdns_answer_add_question_unicast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `record_type` | `mdns_record_type_t` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `name_length` | `size_t` | Parameter of the source C declaration. |
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |

```c
static inline void * mdns_answer_add_question_unicast ( void * buffer , size_t capacity , void * data , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_answer_add_question_unicast(buffer := input_buffer; capacity := input_capacity; data := input_data; record_type := input_record_type; name := input_name; name_length := input_name_length; string_table := input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1195)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_efea4498a780a29f"></a>
## `mdns_answer_add_record`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `record` | `mdns_record_t` | Parameter of the source C declaration. |
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |

```c
static inline void * mdns_answer_add_record ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_answer_add_record(buffer := input_buffer; capacity := input_capacity; data := input_data; record := input_record; string_table := input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1229](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1229)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b05b0d71f487e44f"></a>
## `mdns_answer_add_record_header`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `record` | `mdns_record_t` | Parameter of the source C declaration. |
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |

```c
static inline void * mdns_answer_add_record_header ( void * buffer , size_t capacity , void * data , mdns_record_t record , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_answer_add_record_header(buffer := input_buffer; capacity := input_capacity; data := input_data; record := input_record; string_table := input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1212](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1212)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d7ade5cc4a9564e6"></a>
## `mdns_answer_add_txt_record`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `records` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `record_count` | `size_t` | Parameter of the source C declaration. |
| `rclass` | `uint16_t` | Parameter of the source C declaration. |
| `ttl` | `uint32_t` | Parameter of the source C declaration. |
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |

```c
static inline void * mdns_answer_add_txt_record ( void * buffer , size_t capacity , void * data , const mdns_record_t * records , size_t record_count , uint16_t rclass , uint32_t ttl , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_answer_add_txt_record(buffer := input_buffer; capacity := input_capacity; data := input_data; records := input_records; record_count := input_record_count; rclass := input_rclass; ttl := input_ttl; string_table := input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1299](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1299)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc5da6d05ca907af"></a>
## `mdns_answer_get_record_count`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `records` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `record_count` | `size_t` | Parameter of the source C declaration. |

```c
static inline uint16_t mdns_answer_get_record_count ( const mdns_record_t * records , size_t record_count )
```

**Native result:** `uint16_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_answer_get_record_count(records := input_records; record_count := input_record_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1349)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0ab316597d6a7642"></a>
## `mdns_answer_multicast_rclass_ttl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `answer` | `mdns_record_t` | Parameter of the source C declaration. |
| `authority` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `authority_count` | `size_t` | Parameter of the source C declaration. |
| `additional` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `additional_count` | `size_t` | Parameter of the source C declaration. |
| `rclass` | `uint16_t` | Parameter of the source C declaration. |
| `ttl` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline int mdns_answer_multicast_rclass_ttl ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count , uint16_t rclass , uint32_t ttl )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_answer_multicast_rclass_ttl(sock := input_sock; buffer := input_buffer; capacity := input_capacity; answer := input_answer; authority := input_authority; authority_count := input_authority_count; additional := input_additional; additional_count := input_additional_count; rclass := input_rclass; ttl := input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1427](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1427)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_da7693767397058a"></a>
## `mdns_discovery_recv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `callback` | `mdns_record_callback_fn` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
static inline size_t mdns_discovery_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

Recieve unicast responses to a DNS-SD sent with mdns_discovery_send. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_discovery_recv(sock := input_sock; buffer := input_buffer; capacity := input_capacity; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:228](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L228) · [mdns.h:232](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L232)


<a id="method-capi_1a17c528ee5ca7a0"></a>
## `mdns_discovery_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |

```c
static inline int mdns_discovery_send ( int sock )
```

Send a multicast DNS-SD reqeuest on the given socket to discover available services. Returns 0 on success, or <0 if error.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_discovery_send(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:223](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L223) · [mdns.h:226](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L226)


<a id="method-capi_2c56395c37e49ceb"></a>
## `mdns_get_next_substring`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `rawdata` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |

```c
static inline mdns_string_pair_t mdns_get_next_substring ( const void * rawdata , size_t size , size_t offset )
```

**Native result:** `mdns_string_pair_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_get_next_substring(rawdata := input_rawdata; size := input_size; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:529](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L529)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7d9b2d5a0eda1c06"></a>
## `mdns_goodbye_multicast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `answer` | `mdns_record_t` | Parameter of the source C declaration. |
| `authority` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `authority_count` | `size_t` | Parameter of the source C declaration. |
| `additional` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `additional_count` | `size_t` | Parameter of the source C declaration. |

```c
static inline int mdns_goodbye_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable multicast mDNS announcement. Use this on service end for removing the resource from the local network. The records must be identical to the according announcement.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_goodbye_multicast(sock := input_sock; buffer := input_buffer; capacity := input_capacity; answer := input_answer; authority := input_authority; authority_count := input_authority_count; additional := input_additional; additional_count := input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:295](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L295) · [mdns.h:298](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L298)


<a id="method-capi_bc9e0d8a3104f2cc"></a>
## `mdns_htonl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |
| `val` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void * mdns_htonl ( void * data , uint32_t val )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_htonl(data := input_data; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:380](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L380)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d424090b5ccc1ee0"></a>
## `mdns_htons`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |
| `val` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline void * mdns_htons ( void * data , uint16_t val )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_htons(data := input_data; val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:373](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L373)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86bb8d8fb1a9f919"></a>
## `mdns_is_string_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `val` | `uint8_t` | Parameter of the source C declaration. |

```c
static inline int mdns_is_string_ref ( uint8_t val )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_is_string_ref(val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:524](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L524)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ea92f8e9c5dd89c4"></a>
## `mdns_multicast_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
static inline int mdns_multicast_send ( int sock , const void * buffer , size_t size )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_multicast_send(sock := input_sock; buffer := input_buffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:819](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L819)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5571ffa97b189815"></a>
## `mdns_multiquery_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `query` | `const mdns_query_t *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `query_id` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline int mdns_multiquery_send ( int sock , const mdns_query_t * query , size_t count , void * buffer , size_t capacity , uint16_t query_id )
```

Send a multicast mDNS query on the given socket for the given service names. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. Each additional service name query consists of a triplet - a record type (mdns_record_type_t), a name string pointer (const char*) and a name length (size_t). The list of variable arguments should be terminated with a record type of 0. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_multiquery_send(sock := input_sock; query := input_query; count := input_count; buffer := input_buffer; capacity := input_capacity; query_id := input_query_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:245](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L245) · [mdns.h:254](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L254)


<a id="method-capi_378426872175fead"></a>
## `mdns_ntohl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |

```c
static inline uint32_t mdns_ntohl ( const void * data )
```

**Native result:** `uint32_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_ntohl(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:366](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L366)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_37a84d2fbf02d1ca"></a>
## `mdns_ntohs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `const void *` | Parameter of the source C declaration. |

```c
static inline uint16_t mdns_ntohs ( const void * data )
```

Implementations

**Native result:** `uint16_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_ntohs(data := input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:356](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L356) · [mdns.h:359](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L359)


<a id="method-capi_981c2be807c5abac"></a>
## `mdns_query_answer_multicast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `answer` | `mdns_record_t` | Parameter of the source C declaration. |
| `authority` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `authority_count` | `size_t` | Parameter of the source C declaration. |
| `additional` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `additional_count` | `size_t` | Parameter of the source C declaration. |

```c
static inline int mdns_query_answer_multicast ( int sock , void * buffer , size_t capacity , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable multicast mDNS query answer to any question with variable number of records. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. Returns 0 if success, or <0 if error.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_query_answer_multicast(sock := input_sock; buffer := input_buffer; capacity := input_capacity; answer := input_answer; authority := input_authority; authority_count := input_authority_count; additional := input_additional; additional_count := input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:278](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L278) · [mdns.h:283](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L283)


<a id="method-capi_2cc0bd03e586fe76"></a>
## `mdns_query_answer_unicast`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `address` | `const void *` | Parameter of the source C declaration. |
| `address_size` | `size_t` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `query_id` | `uint16_t` | Parameter of the source C declaration. |
| `record_type` | `mdns_record_type_t` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `name_length` | `size_t` | Parameter of the source C declaration. |
| `answer` | `mdns_record_t` | Parameter of the source C declaration. |
| `authority` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `authority_count` | `size_t` | Parameter of the source C declaration. |
| `additional` | `const mdns_record_t *` | Parameter of the source C declaration. |
| `additional_count` | `size_t` | Parameter of the source C declaration. |

```c
static inline int mdns_query_answer_unicast ( int sock , const void * address , size_t address_size , void * buffer , size_t capacity , uint16_t query_id , mdns_record_type_t record_type , const char * name , size_t name_length , mdns_record_t answer , const mdns_record_t * authority , size_t authority_count , const mdns_record_t * additional , size_t additional_count )
```

Send a variable unicast mDNS query answer to any question with variable number of records to the given address. Use the top bit of the query class field (MDNS_UNICAST_RESPONSE) in the query recieved to determine if the answer should be sent unicast (bit set) or multicast (bit not set). Buffer must be 32 bit aligned. The record type and name should match the data from the query recieved. Returns 0 if success, or <0 if error.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_query_answer_unicast(sock := input_sock; address := input_address; address_size := input_address_size; buffer := input_buffer; capacity := input_capacity; query_id := input_query_id; record_type := input_record_type; name := input_name; name_length := input_name_length; answer := input_answer; authority := input_authority; authority_count := input_authority_count; additional := input_additional; additional_count := input_additional_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:266](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L266) · [mdns.h:272](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L272)


<a id="method-capi_72f6900ad2547067"></a>
## `mdns_query_recv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `callback` | `mdns_record_callback_fn` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |
| `query_id` | `int` | Parameter of the source C declaration. |

```c
static inline size_t mdns_query_recv ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data , int query_id )
```

Receive unicast responses to a mDNS query sent with mdns_[multi]query_send, optionally filtering out any responses not matching the given query ID. Set the query ID to 0 to parse all responses, even if it is not matching the query ID set in a specific query. Any data will be piped to the given callback for parsing. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of responses parsed.

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_query_recv(sock := input_sock; buffer := input_buffer; capacity := input_capacity; callback := input_callback; user_data := input_user_data; query_id := input_query_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:257](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L257) · [mdns.h:263](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L263)


<a id="method-capi_780cb7c04ca944dc"></a>
## `mdns_query_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `type` | `mdns_record_type_t` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `query_id` | `uint16_t` | Parameter of the source C declaration. |

```c
static inline int mdns_query_send ( int sock , mdns_record_type_t type , const char * name , size_t length , void * buffer , size_t capacity , uint16_t query_id )
```

Send a multicast mDNS query on the given socket for the given service name. The supplied buffer will be used to build the query packet and must be 32 bit aligned. The query ID can be set to non-zero to filter responses, however the RFC states that the query ID SHOULD be set to 0 for multicast queries. The query will request a unicast response if the socket is bound to an ephemeral port, or a multicast response if the socket is bound to mDNS port 5353. Returns the used query ID, or <0 if error.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_query_send(sock := input_sock; type := input_type; name := input_name; length := input_length; buffer := input_buffer; capacity := input_capacity; query_id := input_query_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:235](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L235) · [mdns.h:242](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L242)


<a id="method-capi_a74f2a5478d19ca2"></a>
## `mdns_record_parse_a`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `addr` | `struct sockaddr_in *` | Parameter of the source C declaration. |

```c
static inline struct sockaddr_in * mdns_record_parse_a ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in * addr )
```

Parse an A record, returns the IPv4 address in the record

**Native result:** `struct sockaddr_in *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_record_parse_a(buffer := input_buffer; size := input_size; offset := input_offset; length := input_length; addr := input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:314](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L314) · [mdns.h:316](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L316)


<a id="method-capi_200d23e2526dfe95"></a>
## `mdns_record_parse_aaaa`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `addr` | `struct sockaddr_in6 *` | Parameter of the source C declaration. |

```c
static inline struct sockaddr_in6 * mdns_record_parse_aaaa ( const void * buffer , size_t size , size_t offset , size_t length , struct sockaddr_in6 * addr )
```

Parse an AAAA record, returns the IPv6 address in the record

**Native result:** `struct sockaddr_in6 *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_record_parse_aaaa(buffer := input_buffer; size := input_size; offset := input_offset; length := input_length; addr := input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:319](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L319) · [mdns.h:321](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L321)


<a id="method-capi_f136557c653d82f0"></a>
## `mdns_record_parse_ptr`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `strbuffer` | `char *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |

```c
static inline mdns_string_t mdns_record_parse_ptr ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

Parse records functions

Parse a PTR record, returns the name in the record

**Native result:** `mdns_string_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_record_parse_ptr(buffer := input_buffer; size := input_size; offset := input_offset; length := input_length; strbuffer := input_strbuffer; capacity := input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:302](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L302) · [mdns.h:306](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L306)


<a id="method-capi_3863965362d81c3a"></a>
## `mdns_record_parse_srv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `strbuffer` | `char *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |

```c
static inline mdns_record_srv_t mdns_record_parse_srv ( const void * buffer , size_t size , size_t offset , size_t length , char * strbuffer , size_t capacity )
```

Parse a SRV record, returns the priority, weight, port and name in the record

**Native result:** `mdns_record_srv_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_record_parse_srv(buffer := input_buffer; size := input_size; offset := input_offset; length := input_length; strbuffer := input_strbuffer; capacity := input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:309](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L309) · [mdns.h:311](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L311)


<a id="method-capi_d68661b4cf425fb7"></a>
## `mdns_record_parse_txt`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `records` | `mdns_record_txt_t *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |

```c
static inline size_t mdns_record_parse_txt ( const void * buffer , size_t size , size_t offset , size_t length , mdns_record_txt_t * records , size_t capacity )
```

Parse a TXT record, returns the number of key=value records parsed and stores the key-value pairs in the supplied buffer

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_record_parse_txt(buffer := input_buffer; size := input_size; offset := input_offset; length := input_length; records := input_records; capacity := input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:324](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L324) · [mdns.h:327](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L327)


<a id="method-capi_bc34ebced1b41a21"></a>
## `mdns_record_update_rclass_ttl`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `record` | `mdns_record_t *` | Parameter of the source C declaration. |
| `rclass` | `uint16_t` | Parameter of the source C declaration. |
| `ttl` | `uint32_t` | Parameter of the source C declaration. |

```c
static inline void mdns_record_update_rclass_ttl ( mdns_record_t * record , uint16_t rclass , uint32_t ttl )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_record_update_rclass_ttl(record := input_record; rclass := input_rclass; ttl := input_ttl)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:1287](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L1287)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_899e7ffb87dd17c0"></a>
## `mdns_records_parse`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `from` | `const struct sockaddr *` | Parameter of the source C declaration. |
| `addrlen` | `size_t` | Parameter of the source C declaration. |
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t *` | Parameter of the source C declaration. |
| `type` | `mdns_entry_type_t` | Parameter of the source C declaration. |
| `query_id` | `uint16_t` | Parameter of the source C declaration. |
| `records` | `size_t` | Parameter of the source C declaration. |
| `callback` | `mdns_record_callback_fn` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
static inline size_t mdns_records_parse ( int sock , const struct sockaddr * from , size_t addrlen , const void * buffer , size_t size , size_t * offset , mdns_entry_type_t type , uint16_t query_id , size_t records , mdns_record_callback_fn callback , void * user_data )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_records_parse(sock := input_sock; from := input_from; addrlen := input_addrlen; buffer := input_buffer; size := input_size; offset := input_offset; type := input_type; query_id := input_query_id; records := input_records; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:776](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L776)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3fddaf01b5767298"></a>
## `mdns_socket_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |

```c
static inline void mdns_socket_close ( int sock )
```

Close a socket opened with mdns_socket_open_ipv4 and mdns_socket_open_ipv6.

**Native result:** `void`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_socket_close(sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:211](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L211) · [mdns.h:213](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L213)


<a id="method-capi_46072de6decf85ed"></a>
## `mdns_socket_listen`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `callback` | `mdns_record_callback_fn` | Parameter of the source C declaration. |
| `user_data` | `void *` | Parameter of the source C declaration. |

```c
static inline size_t mdns_socket_listen ( int sock , void * buffer , size_t capacity , mdns_record_callback_fn callback , void * user_data )
```

Listen for incoming multicast DNS-SD and mDNS query requests. The socket should have been opened on port MDNS_PORT using one of the mdns open or setup socket functions. Buffer must be 32 bit aligned. Parsing is stopped when callback function returns non-zero. Returns the number of queries parsed.

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_socket_listen(sock := input_sock; buffer := input_buffer; capacity := input_capacity; callback := input_callback; user_data := input_user_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:215](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L215) · [mdns.h:220](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L220)


<a id="method-capi_1f6234831ce23796"></a>
## `mdns_socket_open_ipv4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `saddr` | `const struct sockaddr_in *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
net\discovery\mdns\mdns_socket_open_ipv4(saddr := input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:177](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L177) · [mdns.h:185](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L185)


<a id="method-capi_8717cb23910b640f"></a>
## `mdns_socket_open_ipv6`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `saddr` | `const struct sockaddr_in6 *` | Parameter of the source C declaration. |

```c
static inline int mdns_socket_open_ipv6 ( const struct sockaddr_in6 * saddr )
```

Open and setup a IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_socket_open_ipv6(saddr := input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:195](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L195) · [mdns.h:201](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L201)


<a id="method-capi_f95f9e332768de1b"></a>
## `mdns_socket_setup_ipv4`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `saddr` | `const struct sockaddr_in *` | Parameter of the source C declaration. |

```c
static inline int mdns_socket_setup_ipv4 ( int sock , const struct sockaddr_in * saddr )
```

Setup an already opened IPv4 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for INADDR_ANY. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv4(sock := input_sock; saddr := input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:187](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L187) · [mdns.h:193](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L193)


<a id="method-capi_33d90b6d763b00af"></a>
## `mdns_socket_setup_ipv6`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `saddr` | `const struct sockaddr_in6 *` | Parameter of the source C declaration. |

```c
static inline int mdns_socket_setup_ipv6 ( int sock , const struct sockaddr_in6 * saddr )
```

Setup an already opened IPv6 socket for mDNS/DNS-SD. To bind the socket to a specific interface, pass in the appropriate socket address in saddr, otherwise pass a null pointer for in6addr_any. To send one-shot discovery requests and queries pass a null pointer or set 0 as port to assign a random user level ephemeral port. To run discovery service listening for incoming discoveries and queries, you must set MDNS_PORT as port.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_socket_setup_ipv6(sock := input_sock; saddr := input_saddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:203](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L203) · [mdns.h:209](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L209)


<a id="method-capi_8e59e636acd9c41b"></a>
## `mdns_string_equal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer_lhs` | `const void *` | Parameter of the source C declaration. |
| `size_lhs` | `size_t` | Parameter of the source C declaration. |
| `ofs_lhs` | `size_t *` | Parameter of the source C declaration. |
| `buffer_rhs` | `const void *` | Parameter of the source C declaration. |
| `size_rhs` | `size_t` | Parameter of the source C declaration. |
| `ofs_rhs` | `size_t *` | Parameter of the source C declaration. |

```c
static inline int mdns_string_equal ( const void * buffer_lhs , size_t size_lhs , size_t * ofs_lhs , const void * buffer_rhs , size_t size_rhs , size_t * ofs_rhs )
```

Compare if two strings are equal. If the strings are equal it returns >0 and the offset variables are updated to the end of the corresponding strings. If the strings are not equal it returns 0 and the offset variables are NOT updated.

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_equal(buffer_lhs := input_buffer_lhs; size_lhs := input_size_lhs; ofs_lhs := input_ofs_lhs; buffer_rhs := input_buffer_rhs; size_rhs := input_size_rhs; ofs_rhs := input_ofs_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:341](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L341) · [mdns.h:345](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L345)


<a id="method-capi_642a96e44e5c447d"></a>
## `mdns_string_extract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t *` | Parameter of the source C declaration. |
| `str` | `char *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |

```c
static inline mdns_string_t mdns_string_extract ( const void * buffer , size_t size , size_t * offset , char * str , size_t capacity )
```

Internal functions

**Native result:** `mdns_string_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_extract(buffer := input_buffer; size := input_size; offset := input_offset; str := input_str; capacity := input_capacity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:330](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L330) · [mdns.h:333](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L333)


<a id="method-capi_884a7667dd951244"></a>
## `mdns_string_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `str` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `c` | `char` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |

```c
static inline size_t mdns_string_find ( const char * str , size_t length , char c , size_t offset )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_find(str := input_str; length := input_length; c := input_c; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:339](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L339)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b09883d699f0366e"></a>
## `mdns_string_make`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `data` | `void *` | Parameter of the source C declaration. |
| `name` | `const char *` | Parameter of the source C declaration. |
| `length` | `size_t` | Parameter of the source C declaration. |
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |

```c
static inline void * mdns_string_make ( void * buffer , size_t capacity , void * data , const char * name , size_t length , mdns_string_table_t * string_table )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_make(buffer := input_buffer; capacity := input_capacity; data := input_data; name := input_name; length := input_length; string_table := input_string_table)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:349](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L349)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bed42eb848210876"></a>
## `mdns_string_make_ref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `ref_offset` | `size_t` | Parameter of the source C declaration. |

```c
static inline void * mdns_string_make_ref ( void * data , size_t capacity , size_t ref_offset )
```

**Native result:** `void *`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_make_ref(data := input_data; capacity := input_capacity; ref_offset := input_ref_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:731](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L731)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_32f779f0e904eadb"></a>
## `mdns_string_skip`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `offset` | `size_t *` | Parameter of the source C declaration. |

```c
static inline int mdns_string_skip ( const void * buffer , size_t size , size_t * offset )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_skip(buffer := input_buffer; size := input_size; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:336](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L336)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_402df844843cc741"></a>
## `mdns_string_table_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |

```c
static inline void mdns_string_table_add ( mdns_string_table_t * string_table , size_t offset )
```

**Native result:** `void`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_table_add(string_table := input_string_table; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:706](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L706)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_86c71b9670a73bb6"></a>
## `mdns_string_table_find`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `string_table` | `mdns_string_table_t *` | Parameter of the source C declaration. |
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `capacity` | `size_t` | Parameter of the source C declaration. |
| `str` | `const char *` | Parameter of the source C declaration. |
| `first_length` | `size_t` | Parameter of the source C declaration. |
| `total_length` | `size_t` | Parameter of the source C declaration. |

```c
static inline size_t mdns_string_table_find ( mdns_string_table_t * string_table , const void * buffer , size_t capacity , const char * str , size_t first_length , size_t total_length )
```

**Native result:** `size_t`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_string_table_find(string_table := input_string_table; buffer := input_buffer; capacity := input_capacity; str := input_str; first_length := input_first_length; total_length := input_total_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:353](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L353)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_934c8b2d08754182"></a>
## `mdns_unicast_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sock` | `int` | Parameter of the source C declaration. |
| `address` | `const void *` | Parameter of the source C declaration. |
| `address_size` | `size_t` | Parameter of the source C declaration. |
| `buffer` | `const void *` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |

```c
static inline int mdns_unicast_send ( int sock , const void * address , size_t address_size , const void * buffer , size_t size )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\discovery\mdns\mdns_unicast_send(sock := input_sock; address := input_address; address_size := input_address_size; buffer := input_buffer; size := input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mdns.h:810](https://github.com/mjansson/mdns/blob/a569c4759bd47e0f2a7bfc4d4c19620445782806/mdns.h#L810)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
