# DNS name resolution

DNS name resolution — the c-ares library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\dns`.

DNS resolves names to addresses and returns other domain records. Create a resolver with its settings, submit a query and service sockets and timers until its callback. Parse the response by record type, then release the returned data.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| c-ares | [Help](../../docs/core_catalog/bindings/network_extra_cares.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_cares.lm3) | Perform asynchronous DNS queries and related address conversions; this example only parses local text. |

## Contents

- [DNS queries](#purpose-queries)
- [DNS replies and records](#purpose-answers)
- [Addresses and names](#purpose-addresses)
- [Resolver, events and options](#purpose-resolver)

<a id="purpose-queries"></a>
## DNS queries

A query selects a name, class and record type; its callback receives the outcome.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `name`, `dnsclass`, `type`, `id`, `rd` | Name, dnsclass, and type define the DNS question; id is the query ID, and rd requests recursive resolution. |
| `buf`, `buflen`, `max_udp_size` | Buf receives the allocated DNS packet and buflen its byte length. Max_udp_size advertises the allowed UDP payload size through EDNS; zero omits this option. |

- [`net\dns\ares_create_query`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1264)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `dnsrec`, `name`, `qtype`, `qclass`, `dnsclass`, `type`, `id`, `rd` | Channel services the query. Name/type/class defines the question; query_add appends it to dnsrec. Mkquery also takes id and recursion flag rd. |
| `buf`, `buflen`, `qbuf`, `qlen` | Mkquery returns an allocated packet and byte length through buf/buflen. Send reads qlen bytes of a prepared packet at qbuf. |
| `callback`, `arg`, `qid` | Callback receives the response and supplied arg when the query completes. Qid receives the assigned query ID. |

- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1536) — Add a query to the DNS Record.
- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1551) — Get the count of queries in the DNS Record
- [`net\dns\ares_mkquery`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2474)
- [`net\dns\ares_query`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2722)
- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2739) — Perform a DNS query with a callback containing the parsed DNS record.
- [`net\dns\ares_search`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2808)
- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2825) — Search for a complete DNS message.
- [`net\dns\ares_send`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2840)
- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2856) — Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `idx`, `name`, `qtype`, `qclass` | Idx selects a question in dnsrec. Query_get returns its name, type, and class through output pointers; set_name reads a new name. |
| `channel`, `node`, `service`, `addr`, `addrlen`, `family`, `sa`, `salen`, `flags` | Channel performs lookup by node/name, service, or address addr/sa. Family selects the address family; addrlen/salen gives the address size in bytes. Flags controls getnameinfo. |
| `hints`, `callback`, `arg`, `host` | Hints constrains getaddrinfo results. Callback receives the asynchronous result with arg; gethostbyname_file returns host directly through a pointer. |

- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1563) — Get the data about the query at the provided index.
- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1579) — Replace the question name with a new name.
- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2284)
- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2301)
- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2318)
- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2334)
- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2349)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`dnsrec` is the DNS record; `idx` selects a question in its array, and `qtype` sets that question’s new type.

- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1593) — Replace the question type with a different type.

<a id="purpose-answers"></a>
## DNS replies and records

Parse a response with the method for its record type, then release the allocated response data.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `buf`, `buf_len`, `abuf`, `alen`, `flags`, `dnsrec` | Parse reads a DNS packet at buf/abuf with the specified byte length and returns dnsrec; flags controls parsing. Write reads dnsrec and returns an allocated buf with length buf_len. |
| `dns_rr`, `rr_out`, `sect`, `idx`, `key`, `opt`, `name`, `type`, `rclass`, `ttl` | Rr_add creates name/type/rclass in section sect, sets TTL in seconds, and returns rr_out. Idx selects the record/element to remove, key selects a record field, and opt identifies an option. |
| `val`, `len` | Add_abin appends the input span val of len bytes to array field key. |
| `ipaddr`, `addr`, `out_len`, `addrlen`, `family` | Pton reads ipaddr text, fills addr, and returns the binary address length through out_len. Addr_to_ptr reads an address. Parse_ptr_reply takes the original addr with addrlen and family. |
| `host`, `addrttls`, `naddrttls`, `caa_out`, `mx_out`, `naptr_out`, `soa_out`, `srv_out`, `txt_out`, `uri_out` | Parse_*_reply returns the decoded response through its corresponding output. Naddrttls supplies addrttls capacity in entries and receives the count of addresses with TTL written. |
| `qclass`, `str`, `opcode`, `rcode`, `qtype`, `section` | Fromstr reads str and writes enum qclass/qtype. Tostr converts the supplied class/type/opcode/rcode/section/key to text. |

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1307) — Convert an ip address into the PTR format for in-addr.arpa or in6.arpa
- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1319) — Convert DNS class name as string to ares_dns_class_t
- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1332) — String representation of DNS Class
- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1344) — String representation of DNS OpCode
- [`net\dns\ares_dns_parse`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1382) — Parse a complete DNS message.
- [`net\dns\ares_dns_pton`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1397) — Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).
- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1411) — Convert DNS response code as string to from ares_dns_rcode_t
- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1423) — Convert DNS record type as string to ares_dns_rec_type_t
- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1436) — String representation of DNS Record Type
- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1476) — Duplicate a complete DNS message.
- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1607) — Add a Resource Record to the DNS Record.
- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1625) — Get the count of Resource Records in the provided section
- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1638) — Remove the resource record based on the section and index
- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1693) — Add binary array value (ABINP) data for specified resource record and key.
- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1708) — Delete binary array value (ABINP) data for specified resource record and key by specified index.
- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1722) — Delete the option for the RR by id
- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1962) — Retrieve the datatype associated with a Resource Record key.
- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1974) — Retrieve the DNS Resource Record type associated with a Resource Record key.
- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1986) — String representation of DNS Resource Record Parameter
- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2113) — String representation of DNS Resource Record section
- [`net\dns\ares_dns_write`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2125) — Write a complete DNS message
- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2492)
- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2508)
- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2524)
- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2538)
- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2552)
- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2566)
- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2580)
- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2597)
- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2611)
- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2625)
- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2639)
- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2653)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `dns_rr`, `rr`, `sect`, `idx`, `key`, `opt`, `type` | Dnsrec holds a message, dns_rr/rr an individual record. Sect/idx selects a record, key a field; opt or idx selects a field option. Type selects the record type whose keys are queried. |
| `len`, `val`, `val_len`, `cnt` | Len/val_len receives the binary value’s byte size; val receives the option-data pointer. Cnt receives the key count returned by get_keys. Getter data belongs to the record. |

- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1356) — The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.
- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1369) — The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.
- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1488) — Get the DNS Record Flags
- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1500) — Get the DNS Query ID
- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1512) — Get the DNS Record OpCode
- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1524) — Get the DNS Record RCode
- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1652) — Fetch a writable resource record based on the section and index.
- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1666) — Fetch a non-writeable resource record based on the section and index.
- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1736) — Retrieve a pointer to the binary array data from the specified index.
- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1751) — Retrieve the count of the array of stored binary values.
- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1764) — Retrieve a pointer to the ipv4 address.
- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1777) — Retrieve a pointer to the ipv6 address.
- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1790) — Retrieve a pointer to the binary data.
- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1804) — Retrieve the resource record class
- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1816) — Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.
- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1829) — Retrieve the resource record Name/Hostname
- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1841) — Retrieve the option for the RR by index.
- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1857) — Retrieve the option for the RR by the option key/id.
- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1873) — Retrieve the number of options stored for the RR.
- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1886) — Retrieve a pointer to the string.
- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1899) — Retrieve the resource record TTL
- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1911) — Retrieve the resource record type
- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1923) — Retrieve an 16bit unsigned integer.
- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1936) — Retrieve an 32bit unsigned integer.
- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1949) — Retrieve an 8bit unsigned integer.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`dnsrec`, `id`, `flags`, `opcode`, `rcode` — Dnsrec receives a new DNS message. Id, flags, opcode, and rcode sets its header: identifier, flags, operation, and response code.

- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1448) — Create a new DNS record object

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`dnsrec` is the DNS record that destroy releases along with its owned data.

- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1464) — Destroy a DNS record object

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `dnsrec`, `id`, `dns_rr`, `key`, `opt` | Set_id changes the dnsrec message ID. Other setters select key in dns_rr; set_opt also selects option ID opt. |
| `addr`, `val`, `len`, `val_len` | Addr/val is the new field value: an address, string, number, or binary data. Len/val_len specifies the binary-data length in bytes. |

- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1680) — Overwrite the DNS query id
- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1998) — Set ipv4 address data type for specified resource record and key.
- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2012) — Set ipv6 address data type for specified resource record and key.
- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2026) — Set binary (BIN or BINP) data for specified resource record and key.
- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2041) — Set the option for the RR
- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2057) — Set string data for specified resource record and key.
- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2071) — Set 16bit unsigned integer for specified resource record and key.
- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2085) — Set 32bit unsigned integer for specified resource record and key.
- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2099) — Set 8bit unsigned integer for specified resource record and key.

<a id="purpose-addresses"></a>
## Addresses and names

Conversions distinguish textual names, numeric addresses and structured representations.

| Arguments | Purpose and use |
| --- | --- |
| `encoded`, `abuf`, `alen`, `s`, `enclen` | Encoded points to a name/string inside DNS packet abuf of alen bytes. Expand returns an allocated string through s; enclen receives the byte length of the encoded input. |
| `af`, `src`, `dst`, `size` | Ntop reads binary src and writes text into dst with size-byte capacity. Pton reads text src and writes binary dst; af selects IPv4/IPv6. |
| `host`, `ai` | The hostent or addrinfo object to release with its matching function. |

- [`net\dns\ares_expand_name`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2152)
- [`net\dns\ares_expand_string`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2168)
- [`net\dns\ares_free_hostent`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2210)
- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2234)
- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2380)
- [`net\dns\ares_inet_pton`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2395)

<a id="example-capi_fff5ee4c01044ed1"></a>
### Example: `net\dns\ares_inet_pton`

Convert 127.0.0.1 to four network-order IPv4 bytes [127,0,0,1].

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_network_extra_cares\capi_fff5ee4c01044ed1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `af` | The admitted target-platform value of AF_INET, obtained from its header/profile rather than assumed to be a portable numeric literal. |
| `src` | NUL-terminated ASCII string "127.0.0.1". |
| `dst` | Writable buffer at least sizeof(struct in_addr), with alignment appropriate for the admitted IPv4 address representation. |

Conditions of this example:

- No DNS channel, socket operation or network connection is needed for this conversion.

The example check expects: `1`.

[LMX example](../../docs/core_catalog/bindings/network_extra_cares.help.lmx#L58) · [LMX test](../../docs/core_catalog/bindings/network_extra_cares.help.lmx#L95)


<a id="purpose-resolver"></a>
## Resolver, events and options

A resolver retains servers, options and active queries; service its sockets and timers until work completes.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `dest`, `src` | Channel is the resolver to service. Dup reads src and returns a new channel through dest. |
| `read_fds`, `write_fds`, `read_fd`, `write_fd`, `events`, `nevents`, `flags` | Fds fills sets to wait on; process reads ready sets/descriptors. Process_fds takes nevents entries in events; flags controls their processing. |
| `timeout_ms`, `maxtv`, `tv` | Queue_wait_empty waits at most timeout_ms milliseconds. Timeout compares the resolver’s next deadline with maxtv and writes the selected wait into tv when needed. |
| `options`, `optmask`, `code` | Save_options writes settings into options and their mask into optmask. Code selects the strerror message. |

- [`net\dns\ares_cancel`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1252)
- [`net\dns\ares_dup`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2139)
- [`net\dns\ares_fds`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2184)
- [`net\dns\ares_process`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2667)
- [`net\dns\ares_process_fd`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2681)
- [`net\dns\ares_process_fds`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2695) — Process events on multiple file descriptors based on the event mask associated with each file descriptor.
- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2710)
- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2757) — Retrieve the total number of active queries pending answers from servers.
- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2769) — Block until notified that there are no longer any queries in queue, or the specified timeout has expired.
- [`net\dns\ares_save_options`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2794)
- [`net\dns\ares_strerror`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3060)
- [`net\dns\ares_threadsafety`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3072) — Whether or not the c-ares library was built with threadsafety
- [`net\dns\ares_timeout`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3083)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel`, `options`, `dataptr`, `str` — Destroy releases channel; destroy_options releases saved options. Free_data/free_string releases a c-ares result of the corresponding kind through dataptr/str. Library_cleanup takes no arguments.

- [`net\dns\ares_destroy`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1283)
- [`net\dns\ares_destroy_options`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1295)
- [`net\dns\ares_free_data`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2198)
- [`net\dns\ares_free_string`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2222)
- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1231)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `servers` | Channel is the resolver whose DNS servers are queried. Servers receives an allocated address list; get_servers_csv returns a string directly. |
| `socks`, `numsocks`, `version` | Getsock fills socks with capacity numsocks entries and returns a readiness-interest mask. Version receives the numeric version; the function returns its text. |

- [`net\dns\ares_get_servers`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2246)
- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2259)
- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2271)
- [`net\dns\ares_getsock`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2366)
- [`net\dns\ares_version`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3097)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `channelptr`, `options`, `optmask`, `channel`, `flags` | Init returns a new resolver through channelptr; options supplies settings selected by optmask. Reinit refreshes channel. Flags selects global library initialization. |
| `connectivity_manager`, `jvm`, `amalloc`, `afree`, `arealloc` | Connectivity_manager and jvm connect Android system name resolution. Amalloc/afree/arealloc replaces memory-management functions. |

- [`net\dns\ares_init`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2409)
- [`net\dns\ares_init_options`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2421)
- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1225)
- [`net\dns\ares_library_init`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1236)
- [`net\dns\ares_library_init_android`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2435)
- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2447)
- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2459)
- [`net\dns\ares_library_initialized`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L1244)
- [`net\dns\ares_reinit`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2782)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `local_dev_name`, `local_ip`, `local_ip6` | Channel is the resolver to configure. Local_dev_name selects a network interface; local_ip/local_ip6 supplies the local IPv4/IPv6 address for its sockets. |
| `servers`, `sortstr` | Servers supplies DNS servers as an address list or CSV string. Sortstr specifies result-address ordering by network. |
| `callback`, `user_data`, `funcs` | Callback with user_data handles socket creation/configuration, server-state changes, or pending writes, as selected by the setter. Funcs supplies socket functions with the same user_data. |

- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2872)
- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2885)
- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2898)
- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2911)
- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2925)
- [`net\dns\ares_set_servers`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2939)
- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2952)
- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2965)
- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2978)
- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L2991)
- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3005)
- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3019)
- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3033) — Override the native socket functions for the OS with the provided set.
- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/bindings/network_extra_cares.lm3#L3047)

[All operator groups](../operators.en.md)
