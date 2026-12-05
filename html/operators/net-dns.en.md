# DNS name resolution

DNS name resolution — the c-ares library.

[All operator groups](../operators.en.md)

Group: `net\dns`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| c-ares | [Help](../../docs/core_catalog/bindings/network_extra_cares.help.lmx) | [Adapters](../../docs/core_catalog/bindings/network_extra_cares.lm3) | [Catalog](../../docs/core_catalog/catalog/network_extra_cares.lmx) |

## Contents

- [DNS queries](#purpose-queries)
- [DNS replies and records](#purpose-answers)
- [Addresses and names](#purpose-addresses)
- [Resolver, events and options](#purpose-resolver)

<a id="purpose-queries"></a>
## DNS queries

- [`net\dns\ares_create_query`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L120)
- [`net\dns\ares_dns_record_query_add`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L141) — Add a query to the DNS Record.
- [`net\dns\ares_dns_record_query_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L142) — Get the count of queries in the DNS Record
- [`net\dns\ares_dns_record_query_get`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L143) — Get the data about the query at the provided index.
- [`net\dns\ares_dns_record_query_set_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L144) — Replace the question name with a new name.
- [`net\dns\ares_dns_record_query_set_type`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L145) — Replace the question type with a different type.
- [`net\dns\ares_getaddrinfo`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L196)
- [`net\dns\ares_gethostbyaddr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L197)
- [`net\dns\ares_gethostbyname`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L198)
- [`net\dns\ares_gethostbyname_file`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L199)
- [`net\dns\ares_getnameinfo`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L200)
- [`net\dns\ares_mkquery`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L214)
- [`net\dns\ares_query`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L233)
- [`net\dns\ares_query_dnsrec`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L234) — Perform a DNS query with a callback containing the parsed DNS record.
- [`net\dns\ares_search`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L239)
- [`net\dns\ares_search_dnsrec`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L240) — Search for a complete DNS message.
- [`net\dns\ares_send`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L241)
- [`net\dns\ares_send_dnsrec`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L242) — Send a DNS query as an ares_dns_record_t with a callback containing the parsed DNS record.

<a id="purpose-answers"></a>
## DNS replies and records

- [`net\dns\ares_dns_addr_to_ptr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L123) — Convert an ip address into the PTR format for in-addr.arpa or in6.arpa
- [`net\dns\ares_dns_class_fromstr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L124) — Convert DNS class name as string to ares_dns_class_t
- [`net\dns\ares_dns_class_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L125) — String representation of DNS Class
- [`net\dns\ares_dns_opcode_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L126) — String representation of DNS OpCode
- [`net\dns\ares_dns_opt_get_datatype`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L127) — The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the best match for a datatype for interpreting the option record.
- [`net\dns\ares_dns_opt_get_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L128) — The options/parameters extensions to some RRs can be somewhat opaque, this is a helper to return the name if the option is known.
- [`net\dns\ares_dns_parse`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L129) — Parse a complete DNS message.
- [`net\dns\ares_dns_pton`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L130) — Convert any valid ip address (ipv4 or ipv6) into struct ares_addr and return the starting pointer of the network byte order address and the length of the address (4 or 16).
- [`net\dns\ares_dns_rcode_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L131) — Convert DNS response code as string to from ares_dns_rcode_t
- [`net\dns\ares_dns_rec_type_fromstr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L132) — Convert DNS record type as string to ares_dns_rec_type_t
- [`net\dns\ares_dns_rec_type_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L133) — String representation of DNS Record Type
- [`net\dns\ares_dns_record_create`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L134) — Create a new DNS record object
- [`net\dns\ares_dns_record_destroy`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L135) — Destroy a DNS record object
- [`net\dns\ares_dns_record_duplicate`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L136) — Duplicate a complete DNS message.
- [`net\dns\ares_dns_record_get_flags`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L137) — Get the DNS Record Flags
- [`net\dns\ares_dns_record_get_id`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L138) — Get the DNS Query ID
- [`net\dns\ares_dns_record_get_opcode`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L139) — Get the DNS Record OpCode
- [`net\dns\ares_dns_record_get_rcode`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L140) — Get the DNS Record RCode
- [`net\dns\ares_dns_record_rr_add`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L146) — Add a Resource Record to the DNS Record.
- [`net\dns\ares_dns_record_rr_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L147) — Get the count of Resource Records in the provided section
- [`net\dns\ares_dns_record_rr_del`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L148) — Remove the resource record based on the section and index
- [`net\dns\ares_dns_record_rr_get`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L149) — Fetch a writable resource record based on the section and index.
- [`net\dns\ares_dns_record_rr_get_const`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L150) — Fetch a non-writeable resource record based on the section and index.
- [`net\dns\ares_dns_record_set_id`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L151) — Overwrite the DNS query id
- [`net\dns\ares_dns_rr_add_abin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L152) — Add binary array value (ABINP) data for specified resource record and key.
- [`net\dns\ares_dns_rr_del_abin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L153) — Delete binary array value (ABINP) data for specified resource record and key by specified index.
- [`net\dns\ares_dns_rr_del_opt_byid`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L154) — Delete the option for the RR by id
- [`net\dns\ares_dns_rr_get_abin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L155) — Retrieve a pointer to the binary array data from the specified index.
- [`net\dns\ares_dns_rr_get_abin_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L156) — Retrieve the count of the array of stored binary values.
- [`net\dns\ares_dns_rr_get_addr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L157) — Retrieve a pointer to the ipv4 address.
- [`net\dns\ares_dns_rr_get_addr6`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L158) — Retrieve a pointer to the ipv6 address.
- [`net\dns\ares_dns_rr_get_bin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L159) — Retrieve a pointer to the binary data.
- [`net\dns\ares_dns_rr_get_class`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L160) — Retrieve the resource record class
- [`net\dns\ares_dns_rr_get_keys`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L161) — Retrieve a list of Resource Record keys that can be set or retrieved for the Resource record type.
- [`net\dns\ares_dns_rr_get_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L162) — Retrieve the resource record Name/Hostname
- [`net\dns\ares_dns_rr_get_opt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L163) — Retrieve the option for the RR by index.
- [`net\dns\ares_dns_rr_get_opt_byid`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L164) — Retrieve the option for the RR by the option key/id.
- [`net\dns\ares_dns_rr_get_opt_cnt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L165) — Retrieve the number of options stored for the RR.
- [`net\dns\ares_dns_rr_get_str`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L166) — Retrieve a pointer to the string.
- [`net\dns\ares_dns_rr_get_ttl`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L167) — Retrieve the resource record TTL
- [`net\dns\ares_dns_rr_get_type`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L168) — Retrieve the resource record type
- [`net\dns\ares_dns_rr_get_u16`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L169) — Retrieve an 16bit unsigned integer.
- [`net\dns\ares_dns_rr_get_u32`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L170) — Retrieve an 32bit unsigned integer.
- [`net\dns\ares_dns_rr_get_u8`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L171) — Retrieve an 8bit unsigned integer.
- [`net\dns\ares_dns_rr_key_datatype`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L172) — Retrieve the datatype associated with a Resource Record key.
- [`net\dns\ares_dns_rr_key_to_rec_type`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L173) — Retrieve the DNS Resource Record type associated with a Resource Record key.
- [`net\dns\ares_dns_rr_key_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L174) — String representation of DNS Resource Record Parameter
- [`net\dns\ares_dns_rr_set_addr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L175) — Set ipv4 address data type for specified resource record and key.
- [`net\dns\ares_dns_rr_set_addr6`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L176) — Set ipv6 address data type for specified resource record and key.
- [`net\dns\ares_dns_rr_set_bin`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L177) — Set binary (BIN or BINP) data for specified resource record and key.
- [`net\dns\ares_dns_rr_set_opt`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L178) — Set the option for the RR
- [`net\dns\ares_dns_rr_set_str`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L179) — Set string data for specified resource record and key.
- [`net\dns\ares_dns_rr_set_u16`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L180) — Set 16bit unsigned integer for specified resource record and key.
- [`net\dns\ares_dns_rr_set_u32`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L181) — Set 32bit unsigned integer for specified resource record and key.
- [`net\dns\ares_dns_rr_set_u8`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L182) — Set 8bit unsigned integer for specified resource record and key.
- [`net\dns\ares_dns_section_tostr`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L183) — String representation of DNS Resource Record section
- [`net\dns\ares_dns_write`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L184) — Write a complete DNS message
- [`net\dns\ares_parse_a_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L216)
- [`net\dns\ares_parse_aaaa_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L217)
- [`net\dns\ares_parse_caa_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L218)
- [`net\dns\ares_parse_mx_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L219)
- [`net\dns\ares_parse_naptr_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L220)
- [`net\dns\ares_parse_ns_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L221)
- [`net\dns\ares_parse_ptr_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L222)
- [`net\dns\ares_parse_soa_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L223)
- [`net\dns\ares_parse_srv_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L224)
- [`net\dns\ares_parse_txt_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L225)
- [`net\dns\ares_parse_txt_reply_ext`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L226)
- [`net\dns\ares_parse_uri_reply`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L227)

<a id="purpose-addresses"></a>
## Addresses and names

- [`net\dns\ares_expand_name`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L186)
- [`net\dns\ares_expand_string`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L187)
- [`net\dns\ares_free_hostent`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L190)
- [`net\dns\ares_freeaddrinfo`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L192)
- [`net\dns\ares_inet_ntop`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L203)
- [`net\dns\ares_inet_pton`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L204)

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

[Example and result check](../../docs/core_catalog/bindings/network_extra_cares.help.lmx)

<a id="purpose-resolver"></a>
## Resolver, events and options

- [`net\dns\ares_cancel`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L119)
- [`net\dns\ares_destroy`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L121)
- [`net\dns\ares_destroy_options`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L122)
- [`net\dns\ares_dup`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L185)
- [`net\dns\ares_fds`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L188)
- [`net\dns\ares_free_data`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L189)
- [`net\dns\ares_free_string`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L191)
- [`net\dns\ares_get_servers`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L193)
- [`net\dns\ares_get_servers_csv`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L194)
- [`net\dns\ares_get_servers_ports`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L195)
- [`net\dns\ares_getsock`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L201)
- [`net\dns\ares_init`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L205)
- [`net\dns\ares_init_options`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L206)
- [`net\dns\ares_library_android_initialized`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L207)
- [`net\dns\ares_library_cleanup`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L208)
- [`net\dns\ares_library_init`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L209)
- [`net\dns\ares_library_init_android`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L210)
- [`net\dns\ares_library_init_jvm`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L211)
- [`net\dns\ares_library_init_mem`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L212)
- [`net\dns\ares_library_initialized`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L213)
- [`net\dns\ares_process`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L229)
- [`net\dns\ares_process_fd`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L230)
- [`net\dns\ares_process_fds`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L231) — Process events on multiple file descriptors based on the event mask associated with each file descriptor.
- [`net\dns\ares_process_pending_write`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L232)
- [`net\dns\ares_queue_active_queries`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L235) — Retrieve the total number of active queries pending answers from servers.
- [`net\dns\ares_queue_wait_empty`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L236) — Block until notified that there are no longer any queries in queue, or the specified timeout has expired.
- [`net\dns\ares_reinit`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L237)
- [`net\dns\ares_save_options`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L238)
- [`net\dns\ares_set_local_dev`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L244)
- [`net\dns\ares_set_local_ip4`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L245)
- [`net\dns\ares_set_local_ip6`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L246)
- [`net\dns\ares_set_pending_write_cb`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L247)
- [`net\dns\ares_set_server_state_callback`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L248)
- [`net\dns\ares_set_servers`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L249)
- [`net\dns\ares_set_servers_csv`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L250)
- [`net\dns\ares_set_servers_ports`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L251)
- [`net\dns\ares_set_servers_ports_csv`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L252)
- [`net\dns\ares_set_socket_callback`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L253)
- [`net\dns\ares_set_socket_configure_callback`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L254)
- [`net\dns\ares_set_socket_functions`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L255)
- [`net\dns\ares_set_socket_functions_ex`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L256) — Override the native socket functions for the OS with the provided set.
- [`net\dns\ares_set_sortlist`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L257)
- [`net\dns\ares_strerror`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L261)
- [`net\dns\ares_threadsafety`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L262) — Whether or not the c-ares library was built with threadsafety
- [`net\dns\ares_timeout`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L263)
- [`net\dns\ares_version`](../../docs/core_catalog/catalog/network_extra_cares.lmx#L264)

[All operator groups](../operators.en.md)
