# DNS name resolution

DNS name resolution — the c-ares library.

[All operator groups](../operators.en.md)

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

- `net\dns\ares_create_query`

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\dns\ares_dns_record_query_add` — Add a query to the DNS Record.
- `net\dns\ares_dns_record_query_cnt` — Get the count of queries in the DNS Record
- `net\dns\ares_mkquery`
- `net\dns\ares_query`
- `net\dns\ares_query_dnsrec` — Perform a DNS query with a callback containing the parsed DNS record.
- `net\dns\ares_search`
- `net\dns\ares_search_dnsrec` — Search for a complete DNS message.
- `net\dns\ares_send`
- `net\dns\ares_send_dnsrec` — Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\dns\ares_dns_record_query_get` — Get the data about the query at the provided index.
- `net\dns\ares_dns_record_query_set_name` — Replace the question name with a new name.
- `net\dns\ares_getaddrinfo`
- `net\dns\ares_gethostbyaddr`
- `net\dns\ares_gethostbyname`
- `net\dns\ares_gethostbyname_file`
- `net\dns\ares_getnameinfo`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\dns\ares_dns_record_query_set_type` — Replace the question type with a different type.

<a id="purpose-answers"></a>
## DNS replies and records

Parse a response with the method for its record type, then release the allocated response data.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\dns\ares_dns_addr_to_ptr` — Convert an ip address into the PTR format for in-addr.arpa or in6.arpa
- `net\dns\ares_dns_class_fromstr` — Convert DNS class name as string to ares_dns_class_t
- `net\dns\ares_dns_class_tostr` — String representation of DNS Class
- `net\dns\ares_dns_opcode_tostr` — String representation of DNS OpCode
- `net\dns\ares_dns_parse` — Parse a complete DNS message.
- `net\dns\ares_dns_pton` — Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).
- `net\dns\ares_dns_rcode_tostr` — Convert DNS response code as string to from ares_dns_rcode_t
- `net\dns\ares_dns_rec_type_fromstr` — Convert DNS record type as string to ares_dns_rec_type_t
- `net\dns\ares_dns_rec_type_tostr` — String representation of DNS Record Type
- `net\dns\ares_dns_record_duplicate` — Duplicate a complete DNS message.
- `net\dns\ares_dns_record_rr_add` — Add a Resource Record to the DNS Record.
- `net\dns\ares_dns_record_rr_cnt` — Get the count of Resource Records in the provided section
- `net\dns\ares_dns_record_rr_del` — Remove the resource record based on the section and index
- `net\dns\ares_dns_rr_add_abin` — Add binary array value (ABINP) data for specified resource record and key.
- `net\dns\ares_dns_rr_del_abin` — Delete binary array value (ABINP) data for specified resource record and key by specified index.
- `net\dns\ares_dns_rr_del_opt_byid` — Delete the option for the RR by id
- `net\dns\ares_dns_rr_key_datatype` — Retrieve the datatype associated with a Resource Record key.
- `net\dns\ares_dns_rr_key_to_rec_type` — Retrieve the DNS Resource Record type associated with a Resource Record key.
- `net\dns\ares_dns_rr_key_tostr` — String representation of DNS Resource Record Parameter
- `net\dns\ares_dns_section_tostr` — String representation of DNS Resource Record section
- `net\dns\ares_dns_write` — Write a complete DNS message
- `net\dns\ares_parse_a_reply`
- `net\dns\ares_parse_aaaa_reply`
- `net\dns\ares_parse_caa_reply`
- `net\dns\ares_parse_mx_reply`
- `net\dns\ares_parse_naptr_reply`
- `net\dns\ares_parse_ns_reply`
- `net\dns\ares_parse_ptr_reply`
- `net\dns\ares_parse_soa_reply`
- `net\dns\ares_parse_srv_reply`
- `net\dns\ares_parse_txt_reply`
- `net\dns\ares_parse_txt_reply_ext`
- `net\dns\ares_parse_uri_reply`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\dns\ares_dns_opt_get_datatype` — The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.
- `net\dns\ares_dns_opt_get_name` — The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.
- `net\dns\ares_dns_record_get_flags` — Get the DNS Record Flags
- `net\dns\ares_dns_record_get_id` — Get the DNS Query ID
- `net\dns\ares_dns_record_get_opcode` — Get the DNS Record OpCode
- `net\dns\ares_dns_record_get_rcode` — Get the DNS Record RCode
- `net\dns\ares_dns_record_rr_get` — Fetch a writable resource record based on the section and index.
- `net\dns\ares_dns_record_rr_get_const` — Fetch a non-writeable resource record based on the section and index.
- `net\dns\ares_dns_rr_get_abin` — Retrieve a pointer to the binary array data from the specified index.
- `net\dns\ares_dns_rr_get_abin_cnt` — Retrieve the count of the array of stored binary values.
- `net\dns\ares_dns_rr_get_addr` — Retrieve a pointer to the ipv4 address.
- `net\dns\ares_dns_rr_get_addr6` — Retrieve a pointer to the ipv6 address.
- `net\dns\ares_dns_rr_get_bin` — Retrieve a pointer to the binary data.
- `net\dns\ares_dns_rr_get_class` — Retrieve the resource record class
- `net\dns\ares_dns_rr_get_keys` — Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.
- `net\dns\ares_dns_rr_get_name` — Retrieve the resource record Name/Hostname
- `net\dns\ares_dns_rr_get_opt` — Retrieve the option for the RR by index.
- `net\dns\ares_dns_rr_get_opt_byid` — Retrieve the option for the RR by the option key/id.
- `net\dns\ares_dns_rr_get_opt_cnt` — Retrieve the number of options stored for the RR.
- `net\dns\ares_dns_rr_get_str` — Retrieve a pointer to the string.
- `net\dns\ares_dns_rr_get_ttl` — Retrieve the resource record TTL
- `net\dns\ares_dns_rr_get_type` — Retrieve the resource record type
- `net\dns\ares_dns_rr_get_u16` — Retrieve an 16bit unsigned integer.
- `net\dns\ares_dns_rr_get_u32` — Retrieve an 32bit unsigned integer.
- `net\dns\ares_dns_rr_get_u8` — Retrieve an 8bit unsigned integer.

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\dns\ares_dns_record_create` — Create a new DNS record object

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\dns\ares_dns_record_destroy` — Destroy a DNS record object

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\dns\ares_dns_record_set_id` — Overwrite the DNS query id
- `net\dns\ares_dns_rr_set_addr` — Set ipv4 address data type for specified resource record and key.
- `net\dns\ares_dns_rr_set_addr6` — Set ipv6 address data type for specified resource record and key.
- `net\dns\ares_dns_rr_set_bin` — Set binary (BIN or BINP) data for specified resource record and key.
- `net\dns\ares_dns_rr_set_opt` — Set the option for the RR
- `net\dns\ares_dns_rr_set_str` — Set string data for specified resource record and key.
- `net\dns\ares_dns_rr_set_u16` — Set 16bit unsigned integer for specified resource record and key.
- `net\dns\ares_dns_rr_set_u32` — Set 32bit unsigned integer for specified resource record and key.
- `net\dns\ares_dns_rr_set_u8` — Set 8bit unsigned integer for specified resource record and key.

<a id="purpose-addresses"></a>
## Addresses and names

Conversions distinguish textual names, numeric addresses and structured representations.

- `net\dns\ares_expand_name`
- `net\dns\ares_expand_string`
- `net\dns\ares_free_hostent`
- `net\dns\ares_freeaddrinfo`
- `net\dns\ares_inet_ntop`
- `net\dns\ares_inet_pton`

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

- `net\dns\ares_cancel`
- `net\dns\ares_dup`
- `net\dns\ares_fds`
- `net\dns\ares_process`
- `net\dns\ares_process_fd`
- `net\dns\ares_process_fds` — Process events on multiple file descriptors based on the event mask associated with each file descriptor.
- `net\dns\ares_process_pending_write`
- `net\dns\ares_queue_active_queries` — Retrieve the total number of active queries pending answers from servers.
- `net\dns\ares_queue_wait_empty` — Block until notified that there are no longer any queries in queue, or the specified timeout has expired.
- `net\dns\ares_save_options`
- `net\dns\ares_strerror`
- `net\dns\ares_threadsafety` — Whether or not the c-ares library was built with threadsafety
- `net\dns\ares_timeout`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\dns\ares_destroy`
- `net\dns\ares_destroy_options`
- `net\dns\ares_free_data`
- `net\dns\ares_free_string`
- `net\dns\ares_library_cleanup`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\dns\ares_get_servers`
- `net\dns\ares_get_servers_csv`
- `net\dns\ares_get_servers_ports`
- `net\dns\ares_getsock`
- `net\dns\ares_version`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\dns\ares_init`
- `net\dns\ares_init_options`
- `net\dns\ares_library_android_initialized`
- `net\dns\ares_library_init`
- `net\dns\ares_library_init_android`
- `net\dns\ares_library_init_jvm`
- `net\dns\ares_library_init_mem`
- `net\dns\ares_library_initialized`
- `net\dns\ares_reinit`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\dns\ares_set_local_dev`
- `net\dns\ares_set_local_ip4`
- `net\dns\ares_set_local_ip6`
- `net\dns\ares_set_pending_write_cb`
- `net\dns\ares_set_server_state_callback`
- `net\dns\ares_set_servers`
- `net\dns\ares_set_servers_csv`
- `net\dns\ares_set_servers_ports`
- `net\dns\ares_set_servers_ports_csv`
- `net\dns\ares_set_socket_callback`
- `net\dns\ares_set_socket_configure_callback`
- `net\dns\ares_set_socket_functions`
- `net\dns\ares_set_socket_functions_ex` — Override the native socket functions for the OS with the provided set.
- `net\dns\ares_set_sortlist`

[All operator groups](../operators.en.md)
