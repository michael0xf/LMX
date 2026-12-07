# control_extra:lwip — method reference

Pinned source version: `2.2.2 development snapshot (header 2.2.2, exact commit below)`. License: BSD-3-Clause; required ppp_impl.h also retains permissive MBSI/Global Election Systems notice.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

<a id="method-capi_907798970a2bc82c"></a>
## `acd_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which to start the acd client |
| `acd` | `c.lmx_control_extra_lwip_struct_acd_4a40634902` | acd module to be added to the list |
| `acd_conflict_callback` | `c.acd_conflict_callback_t` | callback to be called when conflict information is available |

```c
err_t acd_add ( struct netif * netif , struct acd * acd , acd_conflict_callback_t acd_conflict_callback )
```

**Native result:** `err_t`.

**Call shape [`acd_add`](../net.lm2#L17722):**

```lm2
net\lwip\acd_add(input_netif input_acd input_acd_conflict_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L107) · [acd.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L92)


<a id="method-capi_42f66d3a4f6f2ddd"></a>
## `acd_arp_reply`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface to use for acd processing |
| `hdr` | `c.lmx_control_extra_lwip_struct_etharp_hdr_098fa58d91` | Incoming ARP packet |

```c
void acd_arp_reply ( struct netif * netif , struct etharp_hdr * hdr )
```

Handles every incoming ARP Packet, called by etharp_input().

**Native result:** `void`.

**Call shape [`acd_arp_reply`](../net.lm2#L18047):**

```lm2
net\lwip\acd_arp_reply(input_netif input_hdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L369) · [acd.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L97)


<a id="method-capi_a0bb2cacd2331a24"></a>
## `acd_netif_ip_addr_changed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which the address is changing |
| `old_addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | old ip address |
| `new_addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | new ip address |

```c
void acd_netif_ip_addr_changed ( struct netif * netif , const ip_addr_t * old_addr , const ip_addr_t * new_addr )
```

**Native result:** `void`.

**Call shape [`acd_netif_ip_addr_changed`](../net.lm2#L17694):**

```lm2
net\lwip\acd_netif_ip_addr_changed(input_netif input_old_addr input_new_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:516](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L516) · [acd.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L100)


<a id="method-capi_395fb0360b2dee01"></a>
## `acd_network_changed_link_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which to inform the ACD clients |

```c
void acd_network_changed_link_down ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`acd_network_changed_link_down`](../net.lm2#L15797):**

```lm2
net\lwip\acd_network_changed_link_down(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L220) · [acd.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L99)


<a id="method-capi_2299749bf298ca43"></a>
## `acd_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface from which to remove the acd client |
| `acd` | `c.lmx_control_extra_lwip_struct_acd_4a40634902` | acd module to be removed from the list |

```c
void acd_remove ( struct netif * netif , struct acd * acd )
```

**Native result:** `void`.

**Call shape [`acd_remove`](../net.lm2#L17883):**

```lm2
net\lwip\acd_remove(input_netif input_acd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L144) · [acd.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L94)


<a id="method-capi_d3f90e1c08523466"></a>
## `acd_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which to start the acd client |
| `acd` | `c.lmx_control_extra_lwip_struct_acd_4a40634902` | acd module to start |
| `ipaddr` | `c.ip4_addr_t` | ip address to perform acd on |

```c
err_t acd_start ( struct netif * netif , struct acd * acd , ip4_addr_t ipaddr )
```

**Native result:** `err_t`.

**Call shape [`acd_start`](../net.lm2#L17708):**

```lm2
net\lwip\acd_start(input_netif input_acd input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:173](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L173) · [acd.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L95)


<a id="method-capi_2eb24ef827204025"></a>
## `acd_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acd` | `c.lmx_control_extra_lwip_struct_acd_4a40634902` | acd module to stop |

```c
err_t acd_stop ( struct acd * acd )
```

**Native result:** `err_t`.

**Call shape [`acd_stop`](../net.lm2#L15527):**

```lm2
net\lwip\acd_stop(input_acd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [acd.c:203](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L203) · [acd.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L96)


<a id="method-capi_e1a2e1ecd5a902fc"></a>
## `acd_tmr`

### Arguments

No arguments.

```c
void acd_tmr ( void )
```

Has to be called in loop every ACD_TMR_INTERVAL milliseconds

**Native result:** `void`.

**Call shape [`acd_tmr`](../net.lm2#L20716):**

```lm2
net\lwip\acd_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [acd.c:236](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L236) · [acd.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L98)


<a id="method-capi_167970078aaf6999"></a>
## `altcp_abort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
void altcp_abort ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Call shape [`altcp_abort`](../net.lm2#L15605):**

```lm2
net\lwip\altcp_abort(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L110) · [altcp.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L113)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f020501eaabe05d"></a>
## `altcp_accept`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `accept` | `c.altcp_accept_fn` | — |

```c
void altcp_accept ( struct altcp_pcb * conn , altcp_accept_fn accept )
```

**Native result:** `void`.

**Call shape [`altcp_accept`](../net.lm2#L17038):**

```lm2
net\lwip\altcp_accept(input_conn input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0f97c9adcfdb664f"></a>
## `altcp_arg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `arg` | `@` | — |

```c
void altcp_arg ( struct altcp_pcb * conn , void * arg )
```

**Native result:** `void`.

**Call shape [`altcp_arg`](../net.lm2#L17269):**

```lm2
net\lwip\altcp_arg(input_conn input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L96)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fdadd654df4e5d43"></a>
## `altcp_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `port` | `c.u16_t` | — |

```c
err_t altcp_bind ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port )
```

**Native result:** `err_t`.

**Call shape [`altcp_bind`](../net.lm2#L17137):**

```lm2
net\lwip\altcp_bind(input_conn input_ipaddr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2dcb09b6ef6eac08"></a>
## `altcp_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
err_t altcp_close ( struct altcp_pcb * conn )
```

**Native result:** `err_t`.

**Call shape [`altcp_close`](../net.lm2#L15546):**

```lm2
net\lwip\altcp_close(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_51a31c8238bd0213"></a>
## `altcp_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `port` | `c.u16_t` | — |
| `connected` | `c.altcp_connected_fn` | — |

```c
err_t altcp_connect ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port , altcp_connected_fn connected )
```

**Native result:** `err_t`.

**Call shape [`altcp_connect`](../net.lm2#L17123):**

```lm2
net\lwip\altcp_connect(input_conn input_ipaddr input_port input_connected)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_04a861666ad9b0a6"></a>
## `altcp_dbg_get_tcp_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
enum tcp_state altcp_dbg_get_tcp_state ( struct altcp_pcb * conn )
```

**Native result:** `enum tcp_state`.

**Call shape [`altcp_dbg_get_tcp_state`](../net.lm2#L15560):**

```lm2
net\lwip\altcp_dbg_get_tcp_state(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:139](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L139)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f16ba25514e1c52c"></a>
## `altcp_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `err` | `c.altcp_err_fn` | — |

```c
void altcp_err ( struct altcp_pcb * conn , altcp_err_fn err )
```

**Native result:** `void`.

**Call shape [`altcp_err`](../net.lm2#L17049):**

```lm2
net\lwip\altcp_err(input_conn input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7c2db486cf08a3d6"></a>
## `altcp_get_ip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `local` | `int` | — |

```c
ip_addr_t * altcp_get_ip ( struct altcp_pcb * conn , int local )
```

**Native result:** `ip_addr_t *`.

**Call shape [`altcp_get_ip`](../net.lm2#L17228):**

```lm2
net\lwip\altcp_get_ip(input_conn input_local)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L130)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8942f3793bee5799"></a>
## `altcp_get_port`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `local` | `int` | — |

```c
u16_t altcp_get_port ( struct altcp_pcb * conn , int local )
```

**Native result:** `u16_t`.

**Call shape [`altcp_get_port`](../net.lm2#L17217):**

```lm2
net\lwip\altcp_get_port(input_conn input_local)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2020d0728e621c37"></a>
## `altcp_get_tcp_addrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `local` | `int` | — |
| `addr` | `@c.ip_addr_t` | — |
| `port` | `@c.u16_t` | — |

```c
err_t altcp_get_tcp_addrinfo ( struct altcp_pcb * conn , int local , ip_addr_t * addr , u16_t * port )
```

**Native result:** `err_t`.

**Call shape [`altcp_get_tcp_addrinfo`](../net.lm2#L17258):**

```lm2
net\lwip\altcp_get_tcp_addrinfo(input_conn input_local input_addr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L129)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1ba2dc85393650ee"></a>
## `altcp_keepalive_disable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
void altcp_keepalive_disable ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Call shape [`altcp_keepalive_disable`](../net.lm2#L15610):**

```lm2
net\lwip\altcp_keepalive_disable(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L134)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_79dea38efad403ff"></a>
## `altcp_keepalive_enable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `idle` | `c.u32_t` | — |
| `intvl` | `c.u32_t` | — |
| `count` | `c.u32_t` | — |

```c
void altcp_keepalive_enable ( struct altcp_pcb * conn , u32_t idle , u32_t intvl , u32_t count )
```

**Native result:** `void`.

**Call shape [`altcp_keepalive_enable`](../net.lm2#L17179):**

```lm2
net\lwip\altcp_keepalive_enable(input_conn input_idle input_intvl input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L135)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1680056830f5a33b"></a>
## `altcp_listen_with_backlog_and_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `backlog` | `c.u8_t` | — |
| `err` | `@c.err_t` | — |

```c
struct altcp_pcb * altcp_listen_with_backlog_and_err ( struct altcp_pcb * conn , u8_t backlog , err_t * err )
```

return conn for source code compatibility to tcp callback API only

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_listen_with_backlog_and_err`](../net.lm2#L17205):**

```lm2
net\lwip\altcp_listen_with_backlog_and_err(input_conn input_backlog input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L107) · [altcp.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L108)


<a id="method-capi_5a1247b9785f4a26"></a>
## `altcp_mss`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
u16_t altcp_mss ( struct altcp_pcb * conn )
```

**Native result:** `u16_t`.

**Call shape [`altcp_mss`](../net.lm2#L15569):**

```lm2
net\lwip\altcp_mss(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d8102c8048c13c5"></a>
## `altcp_nagle_disable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
void altcp_nagle_disable ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Call shape [`altcp_nagle_disable`](../net.lm2#L15615):**

```lm2
net\lwip\altcp_nagle_disable(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46f0d3c5cfa264c9"></a>
## `altcp_nagle_disabled`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
int altcp_nagle_disabled ( struct altcp_pcb * conn )
```

**Native result:** `int`.

**Call shape [`altcp_nagle_disabled`](../net.lm2#L15588):**

```lm2
net\lwip\altcp_nagle_disabled(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c2bc8e6992499cee"></a>
## `altcp_nagle_enable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
void altcp_nagle_enable ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Call shape [`altcp_nagle_enable`](../net.lm2#L15620):**

```lm2
net\lwip\altcp_nagle_enable(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L124)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5bb4ba2351bcba2"></a>
## `altcp_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@c.altcp_allocator_t` | — |

```c
struct altcp_pcb * altcp_new ( altcp_allocator_t * allocator )
```

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_new`](../net.lm2#L20935):**

```lm2
net\lwip\altcp_new(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ced041dcf99e7942"></a>
## `altcp_new_ip6`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@c.altcp_allocator_t` | — |

```c
struct altcp_pcb * altcp_new_ip6 ( altcp_allocator_t * allocator )
```

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_new_ip6`](../net.lm2#L20940):**

```lm2
net\lwip\altcp_new_ip6(input_allocator)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_96829722bed9bbcf"></a>
## `altcp_new_ip_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `allocator` | `@c.altcp_allocator_t` | allocator function and argument |
| `ip_type` | `c.u8_t` | IP version of the pcb (`lwip_ip_addr_type`) |

```c
struct altcp_pcb * altcp_new_ip_type ( altcp_allocator_t * allocator , u8_t ip_type )
```

**Result:** a new altcp_pcb or NULL on error

**Call shape [`altcp_new_ip_type`](../net.lm2#L20461):**

```lm2
net\lwip\altcp_new_ip_type(input_allocator input_ip_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.c:179](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp.c#L179) · [altcp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L94)


<a id="method-capi_b346c0c084de2565"></a>
## `altcp_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
err_t altcp_output ( struct altcp_pcb * conn )
```

**Native result:** `err_t`.

**Call shape [`altcp_output`](../net.lm2#L15551):**

```lm2
net\lwip\altcp_output(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_63952b9367d7a40f"></a>
## `altcp_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `poll` | `c.altcp_poll_fn` | — |
| `interval` | `c.u8_t` | — |

```c
void altcp_poll ( struct altcp_pcb * conn , altcp_poll_fn poll , u8_t interval )
```

**Native result:** `void`.

**Call shape [`altcp_poll`](../net.lm2#L17062):**

```lm2
net\lwip\altcp_poll(input_conn input_poll input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e316a7508634b75e"></a>
## `altcp_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `recv` | `c.altcp_recv_fn` | — |

```c
void altcp_recv ( struct altcp_pcb * conn , altcp_recv_fn recv )
```

**Native result:** `void`.

**Call shape [`altcp_recv`](../net.lm2#L17073):**

```lm2
net\lwip\altcp_recv(input_conn input_recv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L98)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3f201bac1556e16"></a>
## `altcp_recved`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `len` | `c.u16_t` | — |

```c
void altcp_recved ( struct altcp_pcb * conn , u16_t len )
```

**Native result:** `void`.

**Call shape [`altcp_recved`](../net.lm2#L17164):**

```lm2
net\lwip\altcp_recved(input_conn input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L103)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dadb840479cc1027"></a>
## `altcp_sent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `sent` | `c.altcp_sent_fn` | — |

```c
void altcp_sent ( struct altcp_pcb * conn , altcp_sent_fn sent )
```

**Native result:** `void`.

**Call shape [`altcp_sent`](../net.lm2#L17084):**

```lm2
net\lwip\altcp_sent(input_conn input_sent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L99)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bfef7abf43a54bc"></a>
## `altcp_setprio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `prio` | `c.u8_t` | — |

```c
void altcp_setprio ( struct altcp_pcb * conn , u8_t prio )
```

**Native result:** `void`.

**Call shape [`altcp_setprio`](../net.lm2#L17190):**

```lm2
net\lwip\altcp_setprio(input_conn input_prio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cfb052e9019c2c0a"></a>
## `altcp_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `shut_rx` | `int` | — |
| `shut_tx` | `int` | — |

```c
err_t altcp_shutdown ( struct altcp_pcb * conn , int shut_rx , int shut_tx )
```

**Native result:** `err_t`.

**Call shape [`altcp_shutdown`](../net.lm2#L17242):**

```lm2
net\lwip\altcp_shutdown(input_conn input_shut_rx input_shut_tx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L115)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1f656585165371d2"></a>
## `altcp_sndbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
u16_t altcp_sndbuf ( struct altcp_pcb * conn )
```

**Native result:** `u16_t`.

**Call shape [`altcp_sndbuf`](../net.lm2#L15574):**

```lm2
net\lwip\altcp_sndbuf(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L121)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bad06242905a6e43"></a>
## `altcp_sndqueuelen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
u16_t altcp_sndqueuelen ( struct altcp_pcb * conn )
```

**Native result:** `u16_t`.

**Call shape [`altcp_sndqueuelen`](../net.lm2#L15579):**

```lm2
net\lwip\altcp_sndqueuelen(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a0d65f43bbf912e9"></a>
## `altcp_tcp_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@` | — |
| `ip_type` | `c.u8_t` | — |

```c
struct altcp_pcb * altcp_tcp_alloc ( void * arg , u8_t ip_type )
```

altcp_tcp allocator function fitting to `altcp_allocator_t` / `altcp_new`.

arg pointer is not used for TCP.

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_tcp_alloc`](../net.lm2#L20441):**

```lm2
net\lwip\altcp_tcp_alloc(input_arg input_ip_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tcp.c:213](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_tcp.c#L213) · [altcp_tcp.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L61)


<a id="method-capi_49cb346d6be17ac1"></a>
## `altcp_tcp_new_ip_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip_type` | `c.u8_t` | — |

```c
struct altcp_pcb * altcp_tcp_new_ip_type ( u8_t ip_type )
```

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_tcp_new_ip_type`](../net.lm2#L16315):**

```lm2
net\lwip\altcp_tcp_new_ip_type(input_ip_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tcp.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e51a3601d56b689a"></a>
## `altcp_tcp_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tpcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | — |

```c
struct altcp_pcb * altcp_tcp_wrap ( struct tcp_pcb * tpcb )
```

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_tcp_wrap`](../net.lm2#L16109):**

```lm2
net\lwip\altcp_tcp_wrap(input_tpcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tcp.h:64](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L64)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ccbf318900e82b72"></a>
## `altcp_tls_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@` | — |
| `ip_type` | `c.u8_t` | — |

```c
struct altcp_pcb * altcp_tls_alloc ( void * arg , u8_t ip_type )
```

altcp_allocator_t / `altcp_new`. 'arg' must contain a struct altcp_tls_config *.

This standard allocator function creates an altcp pcb for
TLS over TCP

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_tls_alloc`](../net.lm2#L20448):**

```lm2
net\lwip\altcp_tls_alloc(input_arg input_ip_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_alloc.c:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_alloc.c#L77) · [altcp_tls.h:139](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L139) · [altcp_tls.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L145)


<a id="method-capi_d6f4dec4153c00cf"></a>
## `altcp_tls_config_server_add_privkey_cert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `c.lmx_control_extra_lwip_struct_altcp_tls_config_ac87abd3d4` | — |
| `privkey` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `privkey_len` | `size_t` | — |
| `privkey_pass` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `privkey_pass_len` | `size_t` | — |
| `cert` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `cert_len` | `size_t` | — |

```c
err_t altcp_tls_config_server_add_privkey_cert ( struct altcp_tls_config * config , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Native result:** `err_t`.

**Call shape [`altcp_tls_config_server_add_privkey_cert`](../net.lm2#L17315):**

```lm2
net\lwip\altcp_tls_config_server_add_privkey_cert(input_config input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L75) · [altcp_tls.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1eda2fe7a4e9d468"></a>
## `altcp_tls_configure_alpn_protocols`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conf` | `c.lmx_control_extra_lwip_struct_altcp_tls_config_ac87abd3d4` | — |
| `protos` | `c.lmx_control_extra_lwip_readonly_char_1ab4ebc1a5` | — |

```c
int altcp_tls_configure_alpn_protocols ( struct altcp_tls_config * conf , const char * * protos )
```

**Native result:** `int`.

**Call shape [`altcp_tls_configure_alpn_protocols`](../net.lm2#L17293):**

```lm2
net\lwip\altcp_tls_configure_alpn_protocols(input_conf input_protos)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L104) · [altcp_tls.h:111](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L111)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d84052a48628292d"></a>
## `altcp_tls_context`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
void * altcp_tls_context ( struct altcp_pcb * conn )
```

**Native result:** `void *`.

**Call shape [`altcp_tls_context`](../net.lm2#L15597):**

```lm2
net\lwip\altcp_tls_context(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L147) · [altcp_tls.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L151)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fcefb326e4b4cf56"></a>
## `altcp_tls_create_config_client`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cert` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `cert_len` | `size_t` | — |

```c
struct altcp_tls_config * altcp_tls_create_config_client ( const u8_t * cert , size_t cert_len )
```

**Native result:** `struct altcp_tls_config *`.

**Call shape [`altcp_tls_create_config_client`](../net.lm2#L16951):**

```lm2
net\lwip\altcp_tls_create_config_client(input_cert input_cert_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L92) · [altcp_tls.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L95)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0829e8439f9b638c"></a>
## `altcp_tls_create_config_client_2wayauth`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ca` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `ca_len` | `size_t` | — |
| `privkey` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `privkey_len` | `size_t` | — |
| `privkey_pass` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `privkey_pass_len` | `size_t` | — |
| `cert` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `cert_len` | `size_t` | — |

```c
struct altcp_tls_config * altcp_tls_create_config_client_2wayauth ( const u8_t * ca , size_t ca_len , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Native result:** `struct altcp_tls_config *`.

**Call shape [`altcp_tls_create_config_client_2wayauth`](../net.lm2#L16975):**

```lm2
net\lwip\altcp_tls_create_config_client_2wayauth(input_ca input_ca_len input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L97) · [altcp_tls.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6bf686c183d2aad"></a>
## `altcp_tls_create_config_server`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cert_count` | `c.u8_t` | — |

```c
struct altcp_tls_config * altcp_tls_create_config_server ( u8_t cert_count )
```

**Native result:** `struct altcp_tls_config *`.

**Call shape [`altcp_tls_create_config_server`](../net.lm2#L16286):**

```lm2
net\lwip\altcp_tls_create_config_server(input_cert_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L70) · [altcp_tls.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L73)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39413472d0a59ea1"></a>
## `altcp_tls_create_config_server_privkey_cert`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `privkey` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `privkey_len` | `size_t` | — |
| `privkey_pass` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `privkey_pass_len` | `size_t` | — |
| `cert` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | — |
| `cert_len` | `size_t` | — |

```c
struct altcp_tls_config * altcp_tls_create_config_server_privkey_cert ( const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

altcp_tls_config_server_add_privkey_cert)

**Native result:** `struct altcp_tls_config *`.

**Call shape [`altcp_tls_create_config_server_privkey_cert`](../net.lm2#L16996):**

```lm2
net\lwip\altcp_tls_create_config_server_privkey_cert(input_privkey input_privkey_len input_privkey_pass input_privkey_pass_len input_cert input_cert_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L83) · [altcp_tls.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L88)


<a id="method-capi_d2c8dc56eaa9a276"></a>
## `altcp_tls_free_config`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conf` | `c.lmx_control_extra_lwip_struct_altcp_tls_config_ac87abd3d4` | — |

```c
void altcp_tls_free_config ( struct altcp_tls_config * conf )
```

**Native result:** `void`.

**Call shape [`altcp_tls_free_config`](../net.lm2#L15629):**

```lm2
net\lwip\altcp_tls_free_config(input_conf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L113) · [altcp_tls.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_761a3fc95ad5e325"></a>
## `altcp_tls_free_entropy`

### Arguments

No arguments.

```c
void altcp_tls_free_entropy ( void )
```

**Native result:** `void`.

**Call shape [`altcp_tls_free_entropy`](../net.lm2#L20721):**

```lm2
net\lwip\altcp_tls_free_entropy()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [altcp_tls.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L118) · [altcp_tls.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L127)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f87be717a1d614d2"></a>
## `altcp_tls_free_session`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `c.lmx_control_extra_lwip_struct_altcp_tls_session_62f9c12de9` | — |

```c
void altcp_tls_free_session ( struct altcp_tls_session * dest )
```

**Native result:** `void`.

**Call shape [`altcp_tls_free_session`](../net.lm2#L15638):**

```lm2
net\lwip\altcp_tls_free_session(input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:184](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L184) · [altcp_tls.h:188](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L188)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1ba81215c310ac0"></a>
## `altcp_tls_get_session`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `dest` | `c.lmx_control_extra_lwip_struct_altcp_tls_session_62f9c12de9` | — |

```c
err_t altcp_tls_get_session ( struct altcp_pcb * conn , struct altcp_tls_session * dest )
```

**Native result:** `err_t`.

**Call shape [`altcp_tls_get_session`](../net.lm2#L17096):**

```lm2
net\lwip\altcp_tls_get_session(input_conn input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:170](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L170) · [altcp_tls.h:175](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L175)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0881a614d35461ad"></a>
## `altcp_tls_init_session`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `c.lmx_control_extra_lwip_struct_altcp_tls_session_62f9c12de9` | — |

```c
void altcp_tls_init_session ( struct altcp_tls_session * dest )
```

**Native result:** `void`.

**Call shape [`altcp_tls_init_session`](../net.lm2#L15643):**

```lm2
net\lwip\altcp_tls_init_session(input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:164](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L164) · [altcp_tls.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L168)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6dab84e2a4e7cda"></a>
## `altcp_tls_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `c.lmx_control_extra_lwip_struct_altcp_tls_config_ac87abd3d4` | — |
| `ip_type` | `c.u8_t` | — |

```c
struct altcp_pcb * altcp_tls_new ( struct altcp_tls_config * config , u8_t ip_type )
```

This standard allocator function creates an altcp pcb for TLS over TCP

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_tls_new`](../net.lm2#L17328):**

```lm2
net\lwip\altcp_tls_new(input_config input_ip_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_alloc.c:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_alloc.c#L58) · [altcp_tls.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L134) · [altcp_tls.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L137)


<a id="method-capi_bd7fe033d1045c6b"></a>
## `altcp_tls_set_session`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `from` | `c.lmx_control_extra_lwip_struct_altcp_tls_session_62f9c12de9` | — |

```c
err_t altcp_tls_set_session ( struct altcp_pcb * conn , struct altcp_tls_session * from )
```

**Native result:** `err_t`.

**Call shape [`altcp_tls_set_session`](../net.lm2#L17107):**

```lm2
net\lwip\altcp_tls_set_session(input_conn input_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:177](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L177) · [altcp_tls.h:182](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L182)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_feac1cc97b36d2fd"></a>
## `altcp_tls_wrap`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `config` | `c.lmx_control_extra_lwip_struct_altcp_tls_config_ac87abd3d4` | — |
| `inner_pcb` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |

```c
struct altcp_pcb * altcp_tls_wrap ( struct altcp_tls_config * config , struct altcp_pcb * inner_pcb )
```

**Native result:** `struct altcp_pcb *`.

**Call shape [`altcp_tls_wrap`](../net.lm2#L17281):**

```lm2
net\lwip\altcp_tls_wrap(input_config input_inner_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp_tls.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L129) · [altcp_tls.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L132)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f11f601de3e57b6c"></a>
## `altcp_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_altcp_pcb_99b950b79c` | — |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `len` | `c.u16_t` | — |
| `apiflags` | `c.u8_t` | — |

```c
err_t altcp_write ( struct altcp_pcb * conn , const void * dataptr , u16_t len , u8_t apiflags )
```

**Native result:** `err_t`.

**Call shape [`altcp_write`](../net.lm2#L17153):**

```lm2
net\lwip\altcp_write(input_conn input_dataptr input_len input_apiflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [altcp.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L117)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f1e41b6874cf469f"></a>
## `autoip_accept_packet`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |

```c
u8_t autoip_accept_packet ( struct netif * netif , const ip4_addr_t * addr )
```

for lwIP internal use by ip4.c

**Native result:** `u8_t`.

**Call shape [`autoip_accept_packet`](../net.lm2#L17943):**

```lm2
net\lwip\autoip_accept_packet(input_netif input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L79) · [autoip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L80)


<a id="method-capi_f66c684f6afeff86"></a>
## `autoip_network_changed_link_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void autoip_network_changed_link_down ( struct netif * netif )
```

Handle a possible change in the network configuration: link down

If there is an AutoIP address configured and AutoIP is in cooperation
with DHCP, then stop the autoip module. When the link goes up, we do not want
the autoip module to start again. DHCP will initiate autoip when needed.

**Native result:** `void`.

**Call shape [`autoip_network_changed_link_down`](../net.lm2#L15803):**

```lm2
net\lwip\autoip_network_changed_link_down(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L315) · [autoip.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L76)


<a id="method-capi_ab92322c56f6b8b1"></a>
## `autoip_network_changed_link_up`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void autoip_network_changed_link_up ( struct netif * netif )
```

Handle a possible change in the network configuration: link up

If there is an AutoIP address configured and AutoIP is not in cooperation
with DHCP, start probing for previous address.

**Native result:** `void`.

**Call shape [`autoip_network_changed_link_up`](../net.lm2#L15809):**

```lm2
net\lwip\autoip_network_changed_link_up(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L295) · [autoip.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L75)


<a id="method-capi_9f86d64a069be10a"></a>
## `autoip_remove_struct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif for which to set the struct autoip |

```c
void autoip_remove_struct ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`autoip_remove_struct`](../net.lm2#L15814):**

```lm2
net\lwip\autoip_remove_struct(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L112) · [autoip.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L72)


<a id="method-capi_2a52ae5f6d71607f"></a>
## `autoip_set_struct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif for which to set the struct autoip |
| `autoip` | `c.lmx_control_extra_lwip_struct_autoip_ea37578df2` | (uninitialised) autoip struct allocated by the application |

```c
void autoip_set_struct ( struct netif * netif , struct autoip * autoip )
```

**Native result:** `void`.

**Call shape [`autoip_set_struct`](../net.lm2#L17894):**

```lm2
net\lwip\autoip_set_struct(input_netif input_autoip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L89) · [autoip.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L71)


<a id="method-capi_118617fdabd5d75e"></a>
## `autoip_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which start the AutoIP client |

```c
err_t autoip_start ( struct netif * netif )
```

**Native result:** `err_t`.

**Call shape [`autoip_start`](../net.lm2#L15729):**

```lm2
net\lwip\autoip_start(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:237](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L237) · [autoip.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L73)


<a id="method-capi_4ef8ea9ffeb8a5cb"></a>
## `autoip_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which stop the AutoIP client |

```c
err_t autoip_stop ( struct netif * netif )
```

**Native result:** `err_t`.

**Call shape [`autoip_stop`](../net.lm2#L15734):**

```lm2
net\lwip\autoip_stop(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L334) · [autoip.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L74)


<a id="method-capi_0973d5e144689de5"></a>
## `autoip_supplied_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif to check |

```c
u8_t autoip_supplied_address ( struct netif * netif )
```

check if AutoIP supplied netif->ip_addr

**Result:** 1 if AutoIP supplied netif->ip_addr (state BOUND),
0 otherwise

**Call shape [`autoip_supplied_address`](../net.lm2#L15789):**

```lm2
net\lwip\autoip_supplied_address(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [autoip.c:356](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L356) · [autoip.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L77)


<a id="method-capi_e2da781a28557e8b"></a>
## `dhcp6_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif from which to remove the struct dhcp |

```c
void dhcp6_cleanup ( struct netif * netif )
```

Remove a struct dhcp6 previously set to the netif using dhcp6_set_struct()

**Native result:** `void`.

**Call shape [`dhcp6_cleanup`](../net.lm2#L15820):**

```lm2
net\lwip\dhcp6_cleanup(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.c:197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L197) · [dhcp6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L77) · [dhcp6.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L79)


<a id="method-capi_f613129591c2b502"></a>
## `dhcp6_disable`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void dhcp6_disable ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`dhcp6_disable`](../net.lm2#L15825):**

```lm2
net\lwip\dhcp6_disable(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a74f7ca5b43eb03"></a>
## `dhcp6_enable_stateful`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t dhcp6_enable_stateful ( struct netif * netif )
```

**Native result:** `err_t`.

**Call shape [`dhcp6_enable_stateful`](../net.lm2#L15739):**

```lm2
net\lwip\dhcp6_enable_stateful(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.c:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L287) · [dhcp6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L81)


<a id="method-capi_a796aa71c1db6222"></a>
## `dhcp6_enable_stateless`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t dhcp6_enable_stateless ( struct netif * netif )
```

**Native result:** `err_t`.

**Call shape [`dhcp6_enable_stateless`](../net.lm2#L15744):**

```lm2
net\lwip\dhcp6_enable_stateless(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_46104737c1e4af67"></a>
## `dhcp6_nd6_ra_trigger`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `managed_addr_config` | `c.u8_t` | — |
| `other_config` | `c.u8_t` | — |

```c
void dhcp6_nd6_ra_trigger ( struct netif * netif , u8_t managed_addr_config , u8_t other_config )
```

This function is called from nd6 module when an RA message is received It triggers DHCPv6 requests (if enabled).

**Native result:** `void`.

**Call shape [`dhcp6_nd6_ra_trigger`](../net.lm2#L18224):**

```lm2
net\lwip\dhcp6_nd6_ra_trigger(input_netif input_managed_addr_config input_other_config)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.c:582](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L582) · [dhcp6.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L87)


<a id="method-capi_c68fb5f378c3c7a5"></a>
## `dhcp6_set_ntp_servers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_ntp_servers` | `c.u8_t` | — |
| `ntp_server_addrs` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |

```c
extern void dhcp6_set_ntp_servers ( u8_t num_ntp_servers , const ip_addr_t * ntp_server_addrs )
```

This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP6_MAX_NTP_SERVERS

**Native result:** `void`.

**Call shape [`dhcp6_set_ntp_servers`](../net.lm2#L19997):**

```lm2
net\lwip\dhcp6_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L90) · [dhcp6.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L93)


<a id="method-capi_6a6878cced9053f1"></a>
## `dhcp6_set_struct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif for which to set the struct dhcp |
| `dhcp6` | `c.lmx_control_extra_lwip_struct_dhcp6_ba7af96b53` | (uninitialised) dhcp6 struct allocated by the application |

```c
void dhcp6_set_struct ( struct netif * netif , struct dhcp6 * dhcp6 )
```

**Native result:** `void`.

**Call shape [`dhcp6_set_struct`](../net.lm2#L18035):**

```lm2
net\lwip\dhcp6_set_struct(input_netif input_dhcp6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp6.c:176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L176) · [dhcp6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L76)


<a id="method-capi_e3c73f8aa70b0479"></a>
## `dhcp6_tmr`

### Arguments

No arguments.

```c
void dhcp6_tmr ( void )
```

DHCPv6 timeout handling (this function must be called every 500ms, see `DHCP6_TIMER_MSECS`).

A DHCPv6 server is expected to respond within a short period of time.
This timer checks whether an outstanding DHCPv6 request is timed out.

**Native result:** `void`.

**Call shape [`dhcp6_tmr`](../net.lm2#L20727):**

```lm2
net\lwip\dhcp6_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dhcp6.c:791](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L791) · [dhcp6.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L85)


<a id="method-capi_ed5e0240268671df"></a>
## `dhcp_cleanup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif from which to remove the struct dhcp |

```c
void dhcp_cleanup ( struct netif * netif )
```

Remove a struct dhcp previously set to the netif using dhcp_set_struct()

**Native result:** `void`.

**Call shape [`dhcp_cleanup`](../net.lm2#L15831):**

```lm2
net\lwip\dhcp_cleanup(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L772) · [dhcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L123) · [dhcp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L125)


<a id="method-capi_a53b589669814bf8"></a>
## `dhcp_coarse_tmr`

### Arguments

No arguments.

```c
void dhcp_coarse_tmr ( void )
```

to be called every minute

The DHCP timer that checks for lease renewal/rebind timeouts.
Must be called once a minute (see `DHCP_COARSE_TIMER_SECS`).

**Native result:** `void`.

**Call shape [`dhcp_coarse_tmr`](../net.lm2#L20733):**

```lm2
net\lwip\dhcp_coarse_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dhcp.c:505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L505) · [dhcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L135) · [dhcp.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L136)


<a id="method-capi_eacd092dbb91bfee"></a>
## `dhcp_fine_tmr`

### Arguments

No arguments.

```c
void dhcp_fine_tmr ( void )
```

to be called every half second

DHCP transaction timeout handling (this function must be called every 500ms,
see `DHCP_FINE_TIMER_MSECS`).

A DHCP server is expected to respond within a short period of time.
This timer checks whether an outstanding DHCP request is timed out.

**Native result:** `void`.

**Call shape [`dhcp_fine_tmr`](../net.lm2#L20739):**

```lm2
net\lwip\dhcp_fine_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dhcp.c:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L540) · [dhcp.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L137) · [dhcp.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L138)


<a id="method-capi_fe9b04d40546e076"></a>
## `dhcp_inform`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface |

```c
void dhcp_inform ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`dhcp_inform`](../net.lm2#L15836):**

```lm2
net\lwip\dhcp_inform(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:884](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L884) · [dhcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L131)


<a id="method-capi_f2e1406464ca804f"></a>
## `dhcp_network_changed_link_up`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void dhcp_network_changed_link_up ( struct netif * netif )
```

Handle a possible change in the network configuration.

This enters the REBOOTING state to verify that the currently bound
address is still valid.

**Native result:** `void`.

**Call shape [`dhcp_network_changed_link_up`](../net.lm2#L15842):**

```lm2
net\lwip\dhcp_network_changed_link_up(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:933](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L933) · [dhcp.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L132)


<a id="method-capi_3e14345f8bf765d1"></a>
## `dhcp_release`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t dhcp_release ( struct netif * netif )
```

**Native result:** `err_t`.

**Call shape [`dhcp_release`](../net.lm2#L15749):**

```lm2
net\lwip\dhcp_release(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L128)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd411715f7345edd"></a>
## `dhcp_release_and_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface |

```c
void dhcp_release_and_stop ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`dhcp_release_and_stop`](../net.lm2#L15847):**

```lm2
net\lwip\dhcp_release_and_stop(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:1319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1319) · [dhcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L130)


<a id="method-capi_2fb3ee10a85a5f64"></a>
## `dhcp_renew`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface which must renew its lease |

```c
err_t dhcp_renew ( struct netif * netif )
```

**Native result:** `err_t`.

**Call shape [`dhcp_renew`](../net.lm2#L15754):**

```lm2
net\lwip\dhcp_renew(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:1151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1151) · [dhcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L127)


<a id="method-capi_07d1c8f1ff2654e2"></a>
## `dhcp_set_ntp_servers`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `num_ntp_servers` | `c.u8_t` | — |
| `ntp_server_addrs` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |

```c
extern void dhcp_set_ntp_servers ( u8_t num_ntp_servers , const ip4_addr_t * ntp_server_addrs )
```

This function must exist, in other to add offered NTP servers to the NTP (or SNTP) engine. See LWIP_DHCP_MAX_NTP_SERVERS

**Native result:** `void`.

**Call shape [`dhcp_set_ntp_servers`](../net.lm2#L19984):**

```lm2
net\lwip\dhcp_set_ntp_servers(input_num_ntp_servers input_ntp_server_addrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L141) · [dhcp.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L144)


<a id="method-capi_60c2f2e62bf4f5a9"></a>
## `dhcp_set_struct`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif for which to set the struct dhcp |
| `dhcp` | `c.lmx_control_extra_lwip_struct_dhcp_c56bddcd0f` | (uninitialised) dhcp struct allocated by the application |

```c
void dhcp_set_struct ( struct netif * netif , struct dhcp * dhcp )
```

**Native result:** `void`.

**Call shape [`dhcp_set_struct`](../net.lm2#L17858):**

```lm2
net\lwip\dhcp_set_struct(input_netif input_dhcp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:748](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L748) · [dhcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L122)


<a id="method-capi_6894b861e4d9b024"></a>
## `dhcp_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface |

```c
err_t dhcp_start ( struct netif * netif )
```

**Result:** lwIP error code
- ERR_OK - No error
- ERR_MEM - Out of memory

**Call shape [`dhcp_start`](../net.lm2#L15760):**

```lm2
net\lwip\dhcp_start(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:793](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L793) · [dhcp.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L126)


<a id="method-capi_bcf8de7c1f1bd33e"></a>
## `dhcp_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface |

```c
void dhcp_stop ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`dhcp_stop`](../net.lm2#L15852):**

```lm2
net\lwip\dhcp_stop(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L129) · [dhcp.c:1413](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/ipv4/dhcp.c#L1413) · [dhcp.c:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/ipv4/dhcp.c#L1319)


<a id="method-capi_93dbb5f406e9aa92"></a>
## `dhcp_supplied_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_readonly_struct_netif_1ccb58d1c3` | the netif to check |

```c
u8_t dhcp_supplied_address ( const struct netif * netif )
```

check if DHCP supplied netif->ip_addr

**Result:** 1 if DHCP supplied netif->ip_addr (states BOUND or RENEWING),
0 otherwise

**Call shape [`dhcp_supplied_address`](../net.lm2#L15505):**

```lm2
net\lwip\dhcp_supplied_address(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dhcp.c:1993](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1993) · [dhcp.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L134)


<a id="method-capi_e4f7865d3416b5a8"></a>
## `dns_gethostbyname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hostname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | the hostname that is to be queried |
| `addr` | `@c.ip_addr_t` | pointer to a ip_addr_t where to store the address if it is already cached in the dns_table (only valid if ERR_OK is returned!) |
| `found` | `c.dns_found_callback` | a callback function to be called on success, failure or timeout (only if ERR_INPROGRESS is returned!) |
| `callback_arg` | `@` | argument to pass to the callback function |

```c
err_t dns_gethostbyname ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg )
```

**Result:** a err_t return code.

**Call shape [`dns_gethostbyname`](../net.lm2#L16620):**

```lm2
net\lwip\dns_gethostbyname(input_hostname input_addr input_found input_callback_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:1528](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L1528) · [dns.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L109)


<a id="method-capi_5cff9e259752b40c"></a>
## `dns_gethostbyname_addrtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hostname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | the hostname that is to be queried |
| `addr` | `@c.ip_addr_t` | pointer to a ip_addr_t where to store the address if it is already cached in the dns_table (only valid if ERR_OK is returned!) |
| `found` | `c.dns_found_callback` | a callback function to be called on success, failure or timeout (only if ERR_INPROGRESS is returned!) |
| `callback_arg` | `@` | argument to pass to the callback function |
| `dns_addrtype` | `c.u8_t` | - LWIP_DNS_ADDRTYPE_IPV4_IPV6: try to resolve IPv4 first, try IPv6 if IPv4 fails only - LWIP_DNS_ADDRTYPE_IPV6_IPV4: try to resolve IPv6 first, try IPv4 if IPv6 fails only - LWIP_DNS_ADDRTYPE_IPV4: try to resolve IPv4 only - LWIP_DNS_ADDRTYPE_IPV6: try to resolve IPv6 only |

```c
err_t dns_gethostbyname_addrtype ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg , u8_t dns_addrtype )
```

**Native result:** `err_t`.

**Call shape [`dns_gethostbyname_addrtype`](../net.lm2#L16642):**

```lm2
net\lwip\dns_gethostbyname_addrtype(input_hostname input_addr input_found input_callback_arg input_dns_addrtype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:1555](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L1555) · [dns.h:111](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L111)


<a id="method-capi_4e688b14f5cd2869"></a>
## `dns_getserver`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numdns` | `c.u8_t` | the index of the DNS server |

```c
const ip_addr_t * dns_getserver ( u8_t numdns )
```

**Result:** IP address of the indexed DNS server or "ip_addr_any" if the DNS
server has not been configured.

**Call shape [`dns_getserver`](../net.lm2#L16325):**

```lm2
net\lwip\dns_getserver(input_numdns)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:372](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L372) · [dns.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L108)


<a id="method-capi_f83a60215cff8134"></a>
## `dns_init`

### Arguments

No arguments.

```c
void dns_init ( void )
```

Initialize the resolver: set up the UDP pcb and configure the default server (if DNS_SERVER_ADDRESS is set).

**Native result:** `void`.

**Call shape [`dns_init`](../net.lm2#L20745):**

```lm2
net\lwip\dns_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns.c:310](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L310) · [dns.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L105)


<a id="method-capi_c76984ec56aba2ed"></a>
## `dns_local_addhost`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hostname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | hostname of the new entry |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | IP address of the new entry |

```c
err_t dns_local_addhost ( const char * hostname , const ip_addr_t * addr )
```

**Result:** ERR_OK if succeeded or ERR_MEM on memory error

**Call shape [`dns_local_addhost`](../net.lm2#L16540):**

```lm2
net\lwip\dns_local_addhost(input_hostname input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:567](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L567) · [dns.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L121)


<a id="method-capi_d73eb5cd155531fe"></a>
## `dns_local_iterate`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `iterator_fn` | `c.dns_found_callback` | a function that is called for every entry in the local host-list |
| `iterator_arg` | `@` | 3rd argument passed to iterator_fn |

```c
size_t dns_local_iterate ( dns_found_callback iterator_fn , void * iterator_arg )
```

**Result:** the number of entries in the local host-list

**Call shape [`dns_local_iterate`](../net.lm2#L16440):**

```lm2
net\lwip\dns_local_iterate(input_iterator_fn input_iterator_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:431](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L431) · [dns.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L117)


<a id="method-capi_8a623c2847d3d3d0"></a>
## `dns_local_lookup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hostname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | Hostname to look for in the local host-list |
| `addr` | `@c.ip_addr_t` | the first IP address for the hostname in the local host-list or IPADDR_NONE if not found. |
| `dns_addrtype` | `c.u8_t` | - LWIP_DNS_ADDRTYPE_IPV4_IPV6: try to resolve IPv4 (ATTENTION: no fallback here!) - LWIP_DNS_ADDRTYPE_IPV6_IPV4: try to resolve IPv6 (ATTENTION: no fallback here!) - LWIP_DNS_ADDRTYPE_IPV4: try to resolve IPv4 only - LWIP_DNS_ADDRTYPE_IPV6: try to resolve IPv6 only |

```c
err_t dns_local_lookup ( const char * hostname , ip_addr_t * addr , u8_t dns_addrtype )
```

**Result:** ERR_OK if found, ERR_ARG if not found

**Call shape [`dns_local_lookup`](../net.lm2#L16683):**

```lm2
net\lwip\dns_local_lookup(input_hostname input_addr input_dns_addrtype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:463](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L463) · [dns.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L118)


<a id="method-capi_61c881fe49451eb9"></a>
## `dns_local_removehost`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hostname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | hostname for which entries shall be removed from the local host-list |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | address for which entries shall be removed from the local host-list |

```c
int dns_local_removehost ( const char * hostname , const ip_addr_t * addr )
```

**Result:** the number of removed entries

**Call shape [`dns_local_removehost`](../net.lm2#L16552):**

```lm2
net\lwip\dns_local_removehost(input_hostname input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:530](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L530) · [dns.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L120)


<a id="method-capi_c4338fdbe8a7070d"></a>
## `dns_setserver`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `numdns` | `c.u8_t` | the index of the DNS server to set must be < DNS_MAX_SERVERS |
| `dnsserver` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | IP address of the DNS server to set |

```c
void dns_setserver ( u8_t numdns , const ip_addr_t * dnsserver )
```

**Native result:** `void`.

**Call shape [`dns_setserver`](../net.lm2#L20007):**

```lm2
net\lwip\dns_setserver(input_numdns input_dnsserver)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [dns.c:353](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L353) · [dns.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L107)


<a id="method-capi_5c79c682a6d16b91"></a>
## `dns_tmr`

### Arguments

No arguments.

```c
void dns_tmr ( void )
```

The DNS resolver client timer - handle retries and timeouts and should be called every DNS_TMR_INTERVAL milliseconds (every second by default).

**Native result:** `void`.

**Call shape [`dns_tmr`](../net.lm2#L20752):**

```lm2
net\lwip\dns_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [dns.c:390](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L390) · [dns.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L106)


<a id="method-capi_3e31f01f279eae09"></a>
## `err_to_errno`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `c.err_t` | — |

```c
int err_to_errno ( err_t err )
```

**Native result:** `int`.

**Call shape [`err_to_errno`](../net.lm2#L15257):**

```lm2
net\lwip\err_to_errno(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [err.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/err.h#L110)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_312aaa78ceaf49e7"></a>
## `etharp_acd_announce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the lwip network interface on which to send the request |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the IP address to announce |

```c
err_t etharp_acd_announce ( struct netif * netif , const ip4_addr_t * ipaddr )
```

Send an ARP request packet announcing an ipaddr. Used to send announce messages for address conflict detection.

**Result:** ERR_OK if the request has been sent
ERR_MEM if the ARP packet couldn't be allocated
any other err_t on failure

**Call shape [`etharp_acd_announce`](../net.lm2#L17986):**

```lm2
net\lwip\etharp_acd_announce(input_netif input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1232) · [etharp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L93)


<a id="method-capi_c351bfc9cf71538d"></a>
## `etharp_acd_probe`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the lwip network interface on which to send the request |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the IP address to probe |

```c
err_t etharp_acd_probe ( struct netif * netif , const ip4_addr_t * ipaddr )
```

Send an ARP request packet probing for an ipaddr. Used to send probe messages for address conflict detection.

**Result:** ERR_OK if the request has been sent
ERR_MEM if the ARP packet couldn't be allocated
any other err_t on failure

**Call shape [`etharp_acd_probe`](../net.lm2#L17995):**

```lm2
net\lwip\etharp_acd_probe(input_netif input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:1214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1214) · [etharp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L92)


<a id="method-capi_8f2d4eb2ab8a59ca"></a>
## `etharp_add_static_entry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | IP address for the new static entry |
| `ethaddr` | `c.lmx_control_extra_lwip_struct_eth_addr_6a92fe8942` | ethernet address for the new static entry |

```c
err_t etharp_add_static_entry ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr )
```

Add a new static entry to the ARP table. If an entry exists for the specified IP address, this entry is overwritten. If packets are queued for the specified IP address, they are sent out.

**Result:** See return values of etharp_add_static_entry

**Call shape [`etharp_add_static_entry`](../net.lm2#L16723):**

```lm2
net\lwip\etharp_add_static_entry(input_ipaddr input_ethaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:495](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L495) · [etharp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L97)


<a id="method-capi_0ef08da96bd50972"></a>
## `etharp_cleanup_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | points to a network interface |

```c
void etharp_cleanup_netif ( struct netif * netif )
```

For Ethernet network interfaces, we might want to send "gratuitous ARP"; this is an ARP packet sent by a node in order to spontaneously cause other nodes to update an entry in their ARP cache. From RFC 3220 "IP Mobility Support for IPv4" section 4.6.

Remove all ARP table entries of the specified netif.

**Native result:** `void`.

**Call shape [`etharp_cleanup_netif`](../net.lm2#L15860):**

```lm2
net\lwip\etharp_cleanup_netif(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:554](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L554) · [etharp.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L84) · [etharp.h:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L89)


<a id="method-capi_c3f08dbfcdbfa5b9"></a>
## `etharp_find_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | points to interface index |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | points to the (network order) IP address index |
| `eth_ret` | `c.lmx_control_extra_lwip_struct_eth_addr_cce1fe7b2c` | points to return pointer |
| `ip_ret` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_4111a4d9d5` | points to return pointer |

```c
ssize_t etharp_find_addr ( struct netif * netif , const ip4_addr_t * ipaddr , struct eth_addr * * eth_ret , const ip4_addr_t * * ip_ret )
```

Finds (stable) ethernet/IP address pair from ARP table using interface and IP address index.

**Result:** table index if found, -1 otherwise

note: the addresses in the ARP table are in network order!

**Call shape [`etharp_find_addr`](../net.lm2#L18078):**

```lm2
net\lwip\etharp_find_addr(input_netif input_ipaddr input_eth_ret input_ip_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L572) · [etharp.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L78)


<a id="method-capi_40aea94f9effbf16"></a>
## `etharp_get_entry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `i` | `size_t` | entry number, 0 to ARP_TABLE_SIZE |
| `ipaddr` | `@@c.ip4_addr_t` | return value: IP address |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_0a48b03834` | return value: points to interface |
| `eth_ret` | `c.lmx_control_extra_lwip_struct_eth_addr_cce1fe7b2c` | return value: ETH address |

```c
int etharp_get_entry ( size_t i , ip4_addr_t * * ipaddr , struct netif * * netif , struct eth_addr * * eth_ret )
```

Possibility to iterate over stable ARP table entries

**Result:** 1 on valid index, 0 otherwise

**Call shape [`etharp_get_entry`](../net.lm2#L20600):**

```lm2
net\lwip\etharp_get_entry(input_i input_ipaddr input_netif input_eth_ret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L603) · [etharp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L80)


<a id="method-capi_4e88d873d0be72e8"></a>
## `etharp_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | The ARP packet that arrived on netif. Is freed by this function. |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface on which the ARP packet pbuf arrived. |

```c
void etharp_input ( struct pbuf * p , struct netif * netif )
```

Responds to ARP requests to us. Upon ARP replies to us, add entry to cache send out queued IP packets. Updates cache with snooped address pairs.

Should be called for incoming ARP packets. The pbuf in the argument
is freed by this function.

**Native result:** `void`.

see: pbuf_free()

**Call shape [`etharp_input`](../net.lm2#L18808):**

```lm2
net\lwip\etharp_input(input_p input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:629](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L629) · [etharp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L101)


<a id="method-capi_9899343a133ddb9c"></a>
## `etharp_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface which the IP packet will be sent on. |
| `q` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | The pbuf(s) containing the IP packet to be sent. |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | The IP address of the packet destination. |

```c
err_t etharp_output ( struct netif * netif , struct pbuf * q , const ip4_addr_t * ipaddr )
```

Resolve and fill-in Ethernet address header for outgoing IP packet.

For IP multicast and broadcast, corresponding Ethernet addresses
are selected and the packet is transmitted on the link.

For unicast addresses, the packet is submitted to etharp_query(). In
case the IP address is outside the local network, the IP address of
the gateway is used.

**Result:** - ERR_RTE No route to destination (no gateway to external networks),
or the return type of either etharp_query() or ethernet_output().

**Call shape [`etharp_output`](../net.lm2#L17681):**

```lm2
net\lwip\etharp_output(input_netif input_q input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:773](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L773) · [etharp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L81)


<a id="method-capi_cc883c437a424632"></a>
## `etharp_query`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface on which ipaddr must be queried for. |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | The IP address to be resolved. |
| `q` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | If non-NULL, a pbuf that must be delivered to the IP address. q is not freed by this function. |

```c
err_t etharp_query ( struct netif * netif , const ip4_addr_t * ipaddr , struct pbuf * q )
```

Send an ARP request for the given IP address and/or queue a packet.

If the IP address was not yet in the cache, a pending ARP cache entry
is added and an ARP request is sent for the given address. The packet
is queued on this entry.

If the IP address was already pending in the cache, a new ARP request
is sent for the given address. The packet is queued on this entry.

If the IP address was already stable in the cache, and a packet is
given, it is directly sent and no ARP request is sent out.

If the IP address was already stable in the cache, and no packet is
given, an ARP request is sent out.

**Result:** - ERR_BUF Could not make room for Ethernet header.
- ERR_MEM Hardware address unknown, and no more ARP entries available
to query for address or queue the packet.
- ERR_MEM Could not queue packet due to memory shortage.
- ERR_RTE No route to destination (no gateway to external networks).
- ERR_ARG Non-unicast address given, those will not appear in ARP cache.

note: q must only be ONE packet, not a packet queue!

**Call shape [`etharp_query`](../net.lm2#L17742):**

```lm2
net\lwip\etharp_query(input_netif input_ipaddr input_q)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:900](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L900) · [etharp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L82)


<a id="method-capi_e50fe97fdd682966"></a>
## `etharp_remove_static_entry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | IP address of the static entry to remove |

```c
err_t etharp_remove_static_entry ( const ip4_addr_t * ipaddr )
```

Remove a static entry from the ARP table previously added with a call to etharp_add_static_entry.

**Result:** ERR_OK: entry removed
ERR_MEM: entry wasn't found
ERR_ARG: entry wasn't a static entry but a dynamic one

**Call shape [`etharp_remove_static_entry`](../net.lm2#L15386):**

```lm2
net\lwip\etharp_remove_static_entry(input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:521](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L521) · [etharp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L98)


<a id="method-capi_70f8b298ed8e449f"></a>
## `etharp_request`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the lwip network interface on which to send the request |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the IP address for which to ask |

```c
err_t etharp_request ( struct netif * netif , const ip4_addr_t * ipaddr )
```

Send an ARP request packet asking for ipaddr.

**Result:** ERR_OK if the request has been sent
ERR_MEM if the ARP packet couldn't be allocated
any other err_t on failure

**Call shape [`etharp_request`](../net.lm2#L18004):**

```lm2
net\lwip\etharp_request(input_netif input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [etharp.c:1197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1197) · [etharp.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L83)


<a id="method-capi_4f239176f94d27ee"></a>
## `etharp_tmr`

### Arguments

No arguments.

```c
void etharp_tmr ( void )
```

Clears expired entries in the ARP table.

This function should be called every ARP_TMR_INTERVAL milliseconds (1 second),
in order to expire entries in the ARP table.

**Native result:** `void`.

**Call shape [`etharp_tmr`](../net.lm2#L20758):**

```lm2
net\lwip\etharp_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [etharp.c:191](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L191) · [etharp.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L77)


<a id="method-capi_29bf98ae91968c32"></a>
## `ethip6_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface which the IP packet will be sent on. |
| `q` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | The pbuf(s) containing the IP packet to be sent. |
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | The IP address of the packet destination. |

```c
err_t ethip6_output ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr )
```

Resolve and fill-in Ethernet address header for outgoing IPv6 packet.

For IPv6 multicast, corresponding Ethernet addresses
are selected and the packet is transmitted on the link.

For unicast addresses, ask the ND6 module what to do. It will either let us
send the the packet right away, or queue the packet for later itself, unless
an error occurs.

anycast addresses

**Result:** - ERR_OK or the return value of `nd6_get_next_hop_addr_or_queue`.

**Call shape [`ethip6_output`](../net.lm2#L17758):**

```lm2
net\lwip\ethip6_output(input_netif input_q input_ip6addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ethip6.c:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ethip6.c#L59) · [ethip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ethip6.h#L60)


<a id="method-capi_8008d92d81012e1e"></a>
## `fcntl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `cmd` | `int` | — |
| `varargs` | `[]lmx` | — |

The variable part of the C call is one `[]lmx` array argument. [C binding](../../types/README.en.md#c-varargs).

```c
int fcntl ( int s , int cmd , ... )
```

This helps code parsers/code completion by not having the COMPAT functions as defines

**Native result:** `int`.

**Call form `fcntl`:** variadic arguments require a finite typed specialization

Source: [sockets.h:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L552) · [sockets.h:588](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L588)


<a id="method-capi_e0f7e133891d07de"></a>
## `icmp6_dest_unreach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'unreachable' should be sent, p->payload pointing to the IPv6 header |
| `c` | `c.lmx_control_extra_lwip_enum_icmp6_dur_code_eb66fe9298` | ICMPv6 code for the unreachable type |

```c
void icmp6_dest_unreach ( struct pbuf * p , enum icmp6_dur_code c )
```

Send an icmpv6 'destination unreachable' packet.

This function must be used only in direct response to a packet that is being
received right now. Otherwise, address zones would be lost.

**Native result:** `void`.

**Call shape [`icmp6_dest_unreach`](../net.lm2#L18464):**

```lm2
net\lwip\icmp6_dest_unreach(input_p input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp6.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L209) · [icmp6.h:57](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L57)


<a id="method-capi_1dbae10803df6da4"></a>
## `icmp6_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the mld packet, p->payload pointing to the icmpv6 header |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which this packet was received |

```c
void icmp6_input ( struct pbuf * p , struct netif * inp )
```

Process an input ICMPv6 message. Called by ip6_input.

Will generate a reply for echo requests. Other messages are forwarded
to nd6_input, or mld6_input.

**Native result:** `void`.

**Call shape [`icmp6_input`](../net.lm2#L18768):**

```lm2
net\lwip\icmp6_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp6.c:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L73) · [icmp6.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L56)


<a id="method-capi_6acc2670d11c5589"></a>
## `icmp6_packet_too_big`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'packet too big' should be sent, p->payload pointing to the IPv6 header |
| `mtu` | `c.u32_t` | the maximum mtu that we can accept |

```c
void icmp6_packet_too_big ( struct pbuf * p , u32_t mtu )
```

Send an icmpv6 'packet too big' packet.

This function must be used only in direct response to a packet that is being
received right now. Otherwise, address zones would be lost.

**Native result:** `void`.

**Call shape [`icmp6_packet_too_big`](../net.lm2#L18935):**

```lm2
net\lwip\icmp6_packet_too_big(input_p input_mtu)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp6.c:225](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L225) · [icmp6.h:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L58)


<a id="method-capi_96278acbbd4cf6d3"></a>
## `icmp6_param_problem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'param problem' should be sent, p->payload pointing to the IP header |
| `c` | `c.lmx_control_extra_lwip_enum_icmp6_pp_code_d501d9282a` | ICMPv6 code for the param problem type |
| `pointer` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | the pointer to the byte where the parameter is found |

```c
void icmp6_param_problem ( struct pbuf * p , enum icmp6_pp_code c , const void * pointer )
```

Send an icmpv6 'parameter problem' packet.

This function must be used only in direct response to a packet that is being
received right now. Otherwise, address zones would be lost and the calculated
offset would be wrong (calculated against ip6_current_header()).

**Native result:** `void`.

**Call shape [`icmp6_param_problem`](../net.lm2#L18492):**

```lm2
net\lwip\icmp6_param_problem(input_p input_c input_pointer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp6.c:279](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L279) · [icmp6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L62)


<a id="method-capi_4cae3309a27a2b12"></a>
## `icmp6_time_exceeded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'time exceeded' should be sent, p->payload pointing to the IPv6 header |
| `c` | `c.lmx_control_extra_lwip_enum_icmp6_te_code_df86785602` | ICMPv6 code for the time exceeded type |

```c
void icmp6_time_exceeded ( struct pbuf * p , enum icmp6_te_code c )
```

Send an icmpv6 'time exceeded' packet.

This function must be used only in direct response to a packet that is being
received right now. Otherwise, address zones would be lost.

**Native result:** `void`.

**Call shape [`icmp6_time_exceeded`](../net.lm2#L18477):**

```lm2
net\lwip\icmp6_time_exceeded(input_p input_c)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp6.c:241](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L241) · [icmp6.h:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L59)


<a id="method-capi_76bca386e9de63b9"></a>
## `icmp6_time_exceeded_with_addrs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'time exceeded' should be sent, p->payload pointing to the IPv6 header |
| `c` | `c.lmx_control_extra_lwip_enum_icmp6_te_code_df86785602` | ICMPv6 code for the time exceeded type |
| `src_addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | source address of the original packet, with zone information |
| `dest_addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | destination address of the original packet, with zone information |

```c
void icmp6_time_exceeded_with_addrs ( struct pbuf * p , enum icmp6_te_code c , const ip6_addr_t * src_addr , const ip6_addr_t * dest_addr )
```

Send an icmpv6 'time exceeded' packet, with explicit source and destination addresses.

This function may be used to send a response sometime after receiving the
packet for which this response is meant. The provided source and destination
addresses are used primarily to retain their zone information.

**Native result:** `void`.

**Call shape [`icmp6_time_exceeded_with_addrs`](../net.lm2#L18636):**

```lm2
net\lwip\icmp6_time_exceeded_with_addrs(input_p input_c input_src_addr input_dest_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp6.c:257](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L257) · [icmp6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L60)


<a id="method-capi_69f73d57ce8bb236"></a>
## `icmp_dest_unreach`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'unreachable' should be sent, p->payload pointing to the IP header |
| `t` | `c.lmx_control_extra_lwip_enum_icmp_dur_type_9674a02ed5` | type of the 'unreachable' packet |

```c
void icmp_dest_unreach ( struct pbuf * p , enum icmp_dur_type t )
```

Send an icmp 'destination unreachable' packet, called from ip_input() if the transport layer protocol is unknown and from udp_input() if the local port is not bound.

**Native result:** `void`.

**Call shape [`icmp_dest_unreach`](../net.lm2#L18506):**

```lm2
net\lwip\icmp_dest_unreach(input_p input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L299) · [icmp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L81)


<a id="method-capi_c30869c7733ea0ba"></a>
## `icmp_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the icmp echo request packet, p->payload pointing to the icmp header |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which this packet was received |

```c
void icmp_input ( struct pbuf * p , struct netif * inp )
```

Processes ICMP input packets, called from ip_input().

Currently only processes icmp echo requests and sends
out the echo response.

**Native result:** `void`.

**Call shape [`icmp_input`](../net.lm2#L18775):**

```lm2
net\lwip\icmp_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L70) · [icmp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L80)


<a id="method-capi_266640a1ab188ae2"></a>
## `icmp_time_exceeded`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the input packet for which the 'time exceeded' should be sent, p->payload pointing to the IP header |
| `t` | `c.lmx_control_extra_lwip_enum_icmp_te_type_1fbd665388` | type of the 'time exceeded' packet |

```c
void icmp_time_exceeded ( struct pbuf * p , enum icmp_te_type t )
```

Send a 'time exceeded' packet, called from ip_forward() if TTL is 0.

**Native result:** `void`.

**Call shape [`icmp_time_exceeded`](../net.lm2#L18619):**

```lm2
net\lwip\icmp_time_exceeded(input_p input_t)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [icmp.c:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L316) · [icmp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L82)


<a id="method-capi_28edd3dfacc9e0c6"></a>
## `igmp_init`

### Arguments

No arguments.

```c
void igmp_init ( void )
```

Prototypes

Initialize the IGMP module

**Native result:** `void`.

**Call shape [`igmp_init`](../net.lm2#L20764):**

```lm2
net\lwip\igmp_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [igmp.c:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L110) · [igmp.h:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L89) · [igmp.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L90)


<a id="method-capi_b2ae3fa1da364186"></a>
## `igmp_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | received igmp packet, p->payload pointing to the igmp header |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which the packet was received |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | destination ip address of the igmp packet |

```c
void igmp_input ( struct pbuf * p , struct netif * inp , const ip4_addr_t * dest )
```

Called from ip_input() if a new IGMP packet is received.

**Native result:** `void`.

**Call shape [`igmp_input`](../net.lm2#L18272):**

```lm2
net\lwip\igmp_input(input_p input_inp input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L315) · [igmp.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L95)


<a id="method-capi_68f997ba96dc24b0"></a>
## `igmp_joingroup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ifaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | ip address of the network interface which should join a new group |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the ip address of the group which to join |

```c
err_t igmp_joingroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )
```

**Result:** ERR_OK if group was joined on the netif(s), an err_t otherwise

**Call shape [`igmp_joingroup`](../net.lm2#L15368):**

```lm2
net\lwip\igmp_joingroup(input_ifaddr input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:440](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L440) · [igmp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L96)


<a id="method-capi_063946f401726412"></a>
## `igmp_joingroup_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface which should join a new group |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the ip address of the group which to join |

```c
err_t igmp_joingroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )
```

**Result:** ERR_OK if group was joined on the netif, an err_t otherwise

**Call shape [`igmp_joingroup_netif`](../net.lm2#L17955):**

```lm2
net\lwip\igmp_joingroup_netif(input_netif input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L476) · [igmp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L97)


<a id="method-capi_1c5b0b76a00cc19a"></a>
## `igmp_leavegroup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ifaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | ip address of the network interface which should leave a group |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the ip address of the group which to leave |

```c
err_t igmp_leavegroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )
```

**Result:** ERR_OK if group was left on the netif(s), an err_t otherwise

**Call shape [`igmp_leavegroup`](../net.lm2#L15375):**

```lm2
net\lwip\igmp_leavegroup(input_ifaddr input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L537) · [igmp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L98)


<a id="method-capi_8ad03bc7770b955a"></a>
## `igmp_leavegroup_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface which should leave a group |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the ip address of the group which to leave |

```c
err_t igmp_leavegroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )
```

**Result:** ERR_OK if group was left on the netif, an err_t otherwise

**Call shape [`igmp_leavegroup_netif`](../net.lm2#L17962):**

```lm2
net\lwip\igmp_leavegroup_netif(input_netif input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L572) · [igmp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L99)


<a id="method-capi_54f1c6edf2a1cf79"></a>
## `igmp_lookfor_group`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ifp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface for which to look |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the group ip address to search for |

```c
struct igmp_group * igmp_lookfor_group ( struct netif * ifp , const ip4_addr_t * addr )
```

Search for a group in the netif's igmp group list

**Result:** a struct igmp_group* if the group has been found,
NULL if the group wasn't found.

**Call shape [`igmp_lookfor_group`](../net.lm2#L17931):**

```lm2
net\lwip\igmp_lookfor_group(input_ifp input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L209) · [igmp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L94)


<a id="method-capi_089bfc5f1e0f49b2"></a>
## `igmp_report_groups`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which report IGMP memberships |

```c
void igmp_report_groups ( struct netif * netif )
```

Report IGMP memberships for this interface

**Native result:** `void`.

**Call shape [`igmp_report_groups`](../net.lm2#L15866):**

```lm2
net\lwip\igmp_report_groups(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:186](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L186) · [igmp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L93)


<a id="method-capi_bc87f0e253f3b8aa"></a>
## `igmp_start`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which start IGMP processing |

```c
err_t igmp_start ( struct netif * netif )
```

Start IGMP processing on interface

**Native result:** `err_t`.

**Call shape [`igmp_start`](../net.lm2#L15766):**

```lm2
net\lwip\igmp_start(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L122) · [igmp.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L91)


<a id="method-capi_f602e99b05a8741b"></a>
## `igmp_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which stop IGMP processing |

```c
err_t igmp_stop ( struct netif * netif )
```

Stop IGMP processing on interface

**Native result:** `err_t`.

**Call shape [`igmp_stop`](../net.lm2#L15772):**

```lm2
net\lwip\igmp_stop(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [igmp.c:154](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L154) · [igmp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L92)


<a id="method-capi_d92ef356058a4a25"></a>
## `igmp_tmr`

### Arguments

No arguments.

```c
void igmp_tmr ( void )
```

The igmp timer function (both for NO_SYS=1 and =0) Should be called every IGMP_TMR_INTERVAL milliseconds (100 ms is default).

**Native result:** `void`.

**Call shape [`igmp_tmr`](../net.lm2#L20771):**

```lm2
net\lwip\igmp_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [igmp.c:636](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L636) · [igmp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L100)


<a id="method-capi_222715dbd9a83724"></a>
## `inet_chksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | start of the buffer to calculate the checksum (no alignment needed) |
| `len` | `c.u16_t` | length of the buffer to calculate the checksum |

```c
u16_t inet_chksum ( const void * dataptr , u16_t len )
```

inet_chksum:

Calculates the Internet checksum over a portion of memory. Used primarily for IP
and ICMP.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`inet_chksum`](../net.lm2#L17027):**

```lm2
net\lwip\inet_chksum(input_dataptr input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:544](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L544) · [inet_chksum.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L74)


<a id="method-capi_4b69b2d2b7f21107"></a>
## `inet_chksum_pbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf chain over that the checksum should be calculated |

```c
u16_t inet_chksum_pbuf ( struct pbuf * p )
```

Calculate a checksum over a chain of pbufs (without pseudo-header, much like inet_chksum only pbufs are used).

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`inet_chksum_pbuf`](../net.lm2#L16010):**

```lm2
net\lwip\inet_chksum_pbuf(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:560](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L560) · [inet_chksum.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L75)


<a id="method-capi_6821539add3ce2d7"></a>
## `inet_chksum_pseudo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs over that a checksum should be calculated (ip data part) |
| `proto` | `c.u8_t` | ip protocol (used for checksum of pseudo header) |
| `proto_len` | `c.u16_t` | length of the ip data part (used for checksum of pseudo header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | source ip address (used for checksum of pseudo header) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |

```c
u16_t inet_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip4_addr_t * src , const ip4_addr_t * dest )
```

inet_chksum_pseudo:

Calculates the IPv4 pseudo Internet checksum used by TCP and UDP for a pbuf chain.
IP addresses are expected to be in network byte order.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`inet_chksum_pseudo`](../net.lm2#L19018):**

```lm2
net\lwip\inet_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L297) · [inet_chksum.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L81)


<a id="method-capi_9ad56bd0a17e1c4e"></a>
## `inet_chksum_pseudo_partial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs over that a checksum should be calculated (ip data part) |
| `proto` | `c.u8_t` | ip protocol (used for checksum of pseudo header) |
| `proto_len` | `c.u16_t` | length of the ip data part (used for checksum of pseudo header) |
| `chksum_len` | `c.u16_t` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | source ip address (used for checksum of pseudo header) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |

```c
u16_t inet_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip4_addr_t * src , const ip4_addr_t * dest )
```

inet_chksum_pseudo_partial:

Calculates the IPv4 pseudo Internet checksum used by TCP and UDP for a pbuf chain.
IP addresses are expected to be in network byte order.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`inet_chksum_pseudo_partial`](../net.lm2#L19063):**

```lm2
net\lwip\inet_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:443](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L443) · [inet_chksum.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L83)


<a id="method-capi_b3727d2e819510fd"></a>
## `ip4_addr_isbroadcast_u32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.u32_t` | address to be checked |
| `netif` | `c.lmx_control_extra_lwip_readonly_struct_netif_1ccb58d1c3` | the network interface against which the address is checked |

```c
u8_t ip4_addr_isbroadcast_u32 ( u32_t addr , const struct netif * netif )
```

Determine if an address is a broadcast address on a network interface

**Result:** returns non-zero if the address is a broadcast address

deprecated: Renamed to ip4_addr_eq

**Call shape [`ip4_addr_isbroadcast_u32`](../net.lm2#L19930):**

```lm2
net\lwip\ip4_addr_isbroadcast_u32(input_addr input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_addr.c:50](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L50) · [ip4_addr.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L150) · [ip4_addr.h:160](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L160)


<a id="method-capi_d07e10ad3700a329"></a>
## `ip4_addr_netmask_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netmask` | `c.u32_t` | the IPv4 netmask to check (in network byte order!) |

```c
u8_t ip4_addr_netmask_valid ( u32_t netmask )
```

Checks if a netmask is valid (starting with ones, then only zeros)

**Result:** 1 if the netmask is valid, 0 if it is not

**Call shape [`ip4_addr_netmask_valid`](../net.lm2#L16265):**

```lm2
net\lwip\ip4_addr_netmask_valid(input_netmask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_addr.c:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L87) · [ip4_addr.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L163)


<a id="method-capi_db738985f2d4f373"></a>
## `ip4_debug_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | an IP packet, p->payload pointing to the IP header |

```c
void ip4_debug_print ( struct pbuf * p )
```

Print an IP header by using LWIP_DEBUGF

**Native result:** `void`.

**Call shape [`ip4_debug_print`](../net.lm2#L16030):**

```lm2
net\lwip\ip4_debug_print(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:1133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1133) · [ip4.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L98)


<a id="method-capi_e46bbe349bd69fea"></a>
## `ip4_frag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | ip packet to send |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which to send |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | destination ip address to which to send |

```c
err_t ip4_frag ( struct pbuf * p , struct netif * netif , const ip4_addr_t * dest )
```

Fragment an IP datagram if too large for the netif.

Chop the datagram in MTU sized chunks and send them in order
by pointing PBUF_REFs into p.

**Result:** ERR_OK if sent successfully, err_t otherwise

**Call shape [`ip4_frag`](../net.lm2#L18287):**

```lm2
net\lwip\ip4_frag(input_p input_netif input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_frag.c:729](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L729) · [ip4_frag.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L91)


<a id="method-capi_be0731e205be0833"></a>
## `ip4_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the received IP packet (p->payload points to IP header) |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which this packet was received |

```c
err_t ip4_input ( struct pbuf * p , struct netif * inp )
```

This function is called by the network interface device driver when an IP packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip_forward). The IP checksum is always checked.

Finally, the packet is sent to the upper layer protocol input function.

**Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
processed, but currently always returns ERR_OK)

**Call shape [`ip4_input`](../net.lm2#L18728):**

```lm2
net\lwip\ip4_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:445](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L445) · [ip4.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L71)


<a id="method-capi_c38e663f33522f55"></a>
## `ip4_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to send (p->payload points to the data, e.g. next protocol header; if dest == LWIP_IP_HDRINCL, p already includes an IP header and p->payload points to that IP header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the source IP address to send from (if src == IP4_ADDR_ANY, the IP  address of the netif used to send is used as source address) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the destination IP address to send the packet to |
| `ttl` | `c.u8_t` | the TTL value to be set in the IP header |
| `tos` | `c.u8_t` | the TOS value to be set in the IP header |
| `proto` | `c.u8_t` | the PROTOCOL to be set in the IP header |

```c
err_t ip4_output ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto )
```

Simple interface to ip_output_if. It finds the outgoing network interface and calls upon ip_output_if to do the actual work.

**Result:** ERR_RTE if no route is found
see ip_output_if() for more return values

**Call shape [`ip4_output`](../net.lm2#L18396):**

```lm2
net\lwip\ip4_output(input_p input_src input_dest input_ttl input_tos input_proto)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:1054](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1054) · [ip4.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L72)


<a id="method-capi_317a2ab6699536d7"></a>
## `ip4_output_hinted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to send (p->payload points to the data, e.g. next protocol header; if dest == LWIP_IP_HDRINCL, p already includes an IP header and p->payload points to that IP header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the source IP address to send from (if src == IP4_ADDR_ANY, the IP  address of the netif used to send is used as source address) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the destination IP address to send the packet to |
| `ttl` | `c.u8_t` | the TTL value to be set in the IP header |
| `tos` | `c.u8_t` | the TOS value to be set in the IP header |
| `proto` | `c.u8_t` | the PROTOCOL to be set in the IP header |
| `netif_hint` | `c.lmx_control_extra_lwip_struct_netif_hint_e503d9e170` | netif output hint pointer set to netif->hint before calling ip_output_if() |

```c
err_t ip4_output_hinted ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif_hint * netif_hint )
```

Like ip_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip_output_if.

**Result:** ERR_RTE if no route is found
see ip_output_if() for more return values

**Call shape [`ip4_output_hinted`](../net.lm2#L18591):**

```lm2
net\lwip\ip4_output_hinted(input_p input_src input_dest input_ttl input_tos input_proto input_netif_hint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:1090](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1090) · [ip4.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L79)


<a id="method-capi_8551d02f3f812191"></a>
## `ip4_output_if`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to send (p->payload points to the data, e.g. next protocol header; if dest == LWIP_IP_HDRINCL, p already includes an IP header and p->payload points to that IP header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the source IP address to send from (if src == IP4_ADDR_ANY, the IP  address of the netif used to send is used as source address) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the destination IP address to send the packet to |
| `ttl` | `c.u8_t` | the TTL value to be set in the IP header |
| `tos` | `c.u8_t` | the TOS value to be set in the IP header |
| `proto` | `c.u8_t` | the PROTOCOL to be set in the IP header |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which to send this packet |

```c
err_t ip4_output_if ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )
```

Sends an IP packet on a network interface. This function constructs the IP header and calculates the IP header checksum. If the source IP address is NULL, the IP address of the outgoing network interface is filled in as source address. If the destination IP address is LWIP_IP_HDRINCL, p is assumed to already include an IP header and p->payload points to it instead of the data.

**Result:** ERR_OK if the packet was sent OK
ERR_BUF if p doesn't have enough space for IP/LINK headers
returns errors returned by netif->output

note: ip_id: RFC791 "some host may be able to simply use
unique identifiers independent of destination"

**Call shape [`ip4_output_if`](../net.lm2#L18552):**

```lm2
net\lwip\ip4_output_if(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:795](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L795) · [ip4.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L74)


<a id="method-capi_5d266a91bb1b358f"></a>
## `ip4_output_if_opt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `ttl` | `c.u8_t` | — |
| `tos` | `c.u8_t` | — |
| `proto` | `c.u8_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ip_options` | `@` | — |
| `optlen` | `c.u16_t` | — |

```c
err_t ip4_output_if_opt ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )
```

Same as ip_output_if() but with the possibility to include IP options:

@ param ip_options pointer to the IP options, copied into the IP header
@ param optlen length of ip_options

**Native result:** `err_t`.

**Call shape [`ip4_output_if_opt`](../net.lm2#L18332):**

```lm2
net\lwip\ip4_output_if_opt(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:829](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L829) · [ip4.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L83)


<a id="method-capi_000111d1f01c4315"></a>
## `ip4_output_if_opt_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `ttl` | `c.u8_t` | — |
| `tos` | `c.u8_t` | — |
| `proto` | `c.u8_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ip_options` | `@` | — |
| `optlen` | `c.u16_t` | — |

```c
err_t ip4_output_if_opt_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )
```

Same as ip_output_if_opt() but 'src' address is not replaced by netif address when it is 'any'.

**Native result:** `err_t`.

**Call shape [`ip4_output_if_opt_src`](../net.lm2#L18346):**

```lm2
net\lwip\ip4_output_if_opt_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif input_ip_options input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:869](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L869) · [ip4.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L86)


<a id="method-capi_390703fed9889b96"></a>
## `ip4_output_if_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `ttl` | `c.u8_t` | — |
| `tos` | `c.u8_t` | — |
| `proto` | `c.u8_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t ip4_output_if_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )
```

Same as ip_output_if() but 'src' address is not replaced by netif address when it is 'any'.

**Native result:** `err_t`.

**Call shape [`ip4_output_if_src`](../net.lm2#L18564):**

```lm2
net\lwip\ip4_output_if_src(input_p input_src input_dest input_ttl input_tos input_proto input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:856](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L856) · [ip4.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L76)


<a id="method-capi_469e5363547d7fd6"></a>
## `ip4_reass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | points to a pbuf chain of the fragment |

```c
struct pbuf * ip4_reass ( struct pbuf * p )
```

Reassembles incoming IP fragments into an IP datagram.

**Result:** NULL if reassembly is incomplete, ? otherwise

**Call shape [`ip4_reass`](../net.lm2#L15985):**

```lm2
net\lwip\ip4_reass(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_frag.c:498](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L498) · [ip4_frag.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L72)


<a id="method-capi_16d7d9553fafaa51"></a>
## `ip4_route`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the destination IP address for which to find the route |

```c
struct netif * ip4_route ( const ip4_addr_t * dest )
```

Finds the appropriate network interface for a given IP address. It searches the list of network interfaces linearly. A match is found if the masked IP address of the network interface equals the masked IP address given to the function.

**Result:** the netif on which to send to reach dest

**Call shape [`ip4_route`](../net.lm2#L15356):**

```lm2
net\lwip\ip4_route(input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:142](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L142) · [ip4.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L65)


<a id="method-capi_1a66d6533ad6d85b"></a>
## `ip4_route_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |

```c
struct netif * ip4_route_src ( const ip4_addr_t * src , const ip4_addr_t * dest )
```

Source based IPv4 routing must be fully implemented in LWIP_HOOK_IP4_ROUTE_SRC(). This function only provides the parameters.

**Native result:** `struct netif *`.

**Call shape [`ip4_route_src`](../net.lm2#L15399):**

```lm2
net\lwip\ip4_route_src(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.c:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L124) · [ip4.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L67)


<a id="method-capi_69cefb56b8280869"></a>
## `ip4_set_default_multicast_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `default_multicast_netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void ip4_set_default_multicast_netif ( struct netif * default_multicast_netif )
```

**Native result:** `void`.

**Call shape [`ip4_set_default_multicast_netif`](../net.lm2#L15720):**

```lm2
net\lwip\ip4_set_default_multicast_netif(input_default_multicast_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0810ebfd7bd991e2"></a>
## `ip4addr_aton`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | IP address in ascii representation (e.g. "127.0.0.1") |
| `addr` | `@c.ip4_addr_t` | pointer to which to save the ip address in network order |

```c
int ip4addr_aton ( const char * cp , ip4_addr_t * addr )
```

Check whether "cp" is a valid ascii representation of an Internet address and convert to a binary address. Returns 1 if the address is valid, 0 if not. This replaces inet_addr, the return value from which cannot distinguish between failure and a local broadcast address.

**Result:** 1 if cp could be converted to addr, 0 on failure

**Call shape [`ip4addr_aton`](../net.lm2#L16586):**

```lm2
net\lwip\ip4addr_aton(input_cp input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_addr.c:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L133) · [ip4_addr.h:214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L214)


<a id="method-capi_02c15d2561ad512e"></a>
## `ip4addr_ntoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | ip address in network order to convert |

```c
char * ip4addr_ntoa ( const ip4_addr_t * addr )
```

returns ptr to static buffer; not reentrant!

Convert numeric IP address into decimal dotted ASCII representation.
returns ptr to static buffer; not reentrant!

**Result:** pointer to a global static (!) buffer that holds the ASCII
representation of addr

**Call shape [`ip4addr_ntoa`](../net.lm2#L15343):**

```lm2
net\lwip\ip4addr_ntoa(input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_addr.c:260](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L260) · [ip4_addr.h:215](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L215) · [ip4_addr.h:216](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L216)


<a id="method-capi_af029e02368b0c3a"></a>
## `ip4addr_ntoa_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | ip address in network order to convert |
| `buf` | `@char` | target buffer where the string is stored |
| `buflen` | `int` | length of buf |

```c
char * ip4addr_ntoa_r ( const ip4_addr_t * addr , char * buf , int buflen )
```

Same as ip4addr_ntoa, but reentrant since a user-supplied buffer is used.

**Result:** either pointer to buf which now holds the ASCII
representation of addr or NULL if buf was too small

**Call shape [`ip4addr_ntoa_r`](../net.lm2#L16765):**

```lm2
net\lwip\ip4addr_ntoa_r(input_addr input_buf input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_addr.c:275](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L275) · [ip4_addr.h:217](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L217)


<a id="method-capi_e385a4a49b4694fc"></a>
## `ip6_chksum_pseudo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs over that a checksum should be calculated (ip data part) |
| `proto` | `c.u8_t` | ipv6 protocol/next header (used for checksum of pseudo header) |
| `proto_len` | `c.u16_t` | length of the ipv6 payload (used for checksum of pseudo header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | source ipv6 address (used for checksum of pseudo header) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | destination ipv6 address (used for checksum of pseudo header) |

```c
u16_t ip6_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip6_addr_t * src , const ip6_addr_t * dest )
```

Calculates the checksum with IPv6 pseudo header used by TCP and UDP for a pbuf chain. IPv6 addresses are expected to be in network byte order.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`ip6_chksum_pseudo`](../net.lm2#L18998):**

```lm2
net\lwip\ip6_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L331) · [inet_chksum.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L88)


<a id="method-capi_ed5b1a38749aa87e"></a>
## `ip6_chksum_pseudo_partial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs over that a checksum should be calculated (ip data part) |
| `proto` | `c.u8_t` | ipv6 protocol/next header (used for checksum of pseudo header) |
| `proto_len` | `c.u16_t` | length of the ipv6 payload (used for checksum of pseudo header) |
| `chksum_len` | `c.u16_t` | number of payload bytes used to compute chksum |
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | source ipv6 address (used for checksum of pseudo header) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | destination ipv6 address (used for checksum of pseudo header) |

```c
u16_t ip6_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip6_addr_t * src , const ip6_addr_t * dest )
```

Calculates the checksum with IPv6 pseudo header used by TCP and UDP for a pbuf chain. IPv6 addresses are expected to be in network byte order. Will only compute for a portion of the payload.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`ip6_chksum_pseudo_partial`](../net.lm2#L19041):**

```lm2
net\lwip\ip6_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L477) · [inet_chksum.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L90)


<a id="method-capi_aba3b774e28f0bb9"></a>
## `ip6_debug_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | an IPv6 packet, p->payload pointing to the IPv6 header |

```c
void ip6_debug_print ( struct pbuf * p )
```

Print an IPv6 header by using LWIP_DEBUGF

**Native result:** `void`.

**Call shape [`ip6_debug_print`](../net.lm2#L16036):**

```lm2
net\lwip\ip6_debug_print(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:1450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1450) · [ip6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L81)


<a id="method-capi_8cd9e199051e4723"></a>
## `ip6_frag`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | ipv6 packet to send |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which to send |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | destination ipv6 address to which to send |

```c
err_t ip6_frag ( struct pbuf * p , struct netif * netif , const ip6_addr_t * dest )
```

Fragment an IPv6 datagram if too large for the netif or path MTU.

Chop the datagram in MTU sized chunks and send them in order
by pointing PBUF_REFs into p

**Result:** ERR_OK if sent successfully, err_t otherwise

**Call shape [`ip6_frag`](../net.lm2#L18522):**

```lm2
net\lwip\ip6_frag(input_p input_netif input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6_frag.c:723](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L723) · [ip6_frag.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L145)


<a id="method-capi_fd1ca293dde9fbe9"></a>
## `ip6_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the received IPv6 packet (p->payload points to IPv6 header) |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which this packet was received |

```c
err_t ip6_input ( struct pbuf * p , struct netif * inp )
```

This function is called by the network interface device driver when an IPv6 packet is received. The function does the basic checks of the IP header such as packet size being at least larger than the header size etc. If the packet was not destined for us, the packet is forwarded (using ip6_forward).

Finally, the packet is sent to the upper layer protocol input function.

**Result:** ERR_OK if the packet was processed (could return ERR_* if it wasn't
processed, but currently always returns ERR_OK)

**Call shape [`ip6_input`](../net.lm2#L18739):**

```lm2
net\lwip\ip6_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L494) · [ip6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L62)


<a id="method-capi_c92bbe67cd0c77ae"></a>
## `ip6_options_add_hbh_ra`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to which we will prepend the options header |
| `nexth` | `c.u8_t` | the next header protocol number (e.g. IP6_NEXTH_ICMP6) |
| `value` | `c.u8_t` | the value of the router alert option data (e.g. IP6_ROUTER_ALERT_VALUE_MLD) |

```c
err_t ip6_options_add_hbh_ra ( struct pbuf * p , u8_t nexth , u8_t value )
```

Add a hop-by-hop options header with a router alert option and padding.

Used by MLD when sending a Multicast listener report/done message.

**Result:** ERR_OK if hop-by-hop header was added, ERR_* otherwise

**Call shape [`ip6_options_add_hbh_ra`](../net.lm2#L19079):**

```lm2
net\lwip\ip6_options_add_hbh_ra(input_p input_nexth input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:1395](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1395) · [ip6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L74)


<a id="method-capi_0593b55f40901873"></a>
## `ip6_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to send (p->payload points to the data, e.g. next protocol header; if dest == LWIP_IP_HDRINCL, p already includes an IPv6 header and p->payload points to that IPv6 header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the source IPv6 address to send from (if src == IP6_ADDR_ANY, an IP address of the netif is selected and used as source address. if src == NULL, IP6_ADDR_ANY is used as source) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination IPv6 address to send the packet to |
| `hl` | `c.u8_t` | the Hop Limit value to be set in the IPv6 header |
| `tc` | `c.u8_t` | the Traffic Class value to be set in the IPv6 header |
| `nexth` | `c.u8_t` | the Next Header to be set in the IPv6 header |

```c
err_t ip6_output ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth )
```

Simple interface to ip6_output_if. It finds the outgoing network interface and calls upon ip6_output_if to do the actual work.

**Result:** ERR_RTE if no route is found
see ip_output_if() for more return values

**Call shape [`ip6_output`](../net.lm2#L18371):**

```lm2
net\lwip\ip6_output(input_p input_src input_dest input_hl input_tc input_nexth)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:1273](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1273) · [ip6.h:63](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L63)


<a id="method-capi_d457ca01e73ccf10"></a>
## `ip6_output_hinted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to send (p->payload points to the data, e.g. next protocol header; if dest == LWIP_IP_HDRINCL, p already includes an IPv6 header and p->payload points to that IPv6 header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the source IPv6 address to send from (if src == IP6_ADDR_ANY, an IP address of the netif is selected and used as source address. if src == NULL, IP6_ADDR_ANY is used as source) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination IPv6 address to send the packet to |
| `hl` | `c.u8_t` | the Hop Limit value to be set in the IPv6 header |
| `tc` | `c.u8_t` | the Traffic Class value to be set in the IPv6 header |
| `nexth` | `c.u8_t` | the Next Header to be set in the IPv6 header |
| `netif_hint` | `c.lmx_control_extra_lwip_struct_netif_hint_e503d9e170` | netif output hint pointer set to netif->hint before calling ip_output_if() |

```c
err_t ip6_output_hinted ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif_hint * netif_hint )
```

Like ip6_output, but takes and addr_hint pointer that is passed on to netif->addr_hint before calling ip6_output_if.

**Result:** ERR_RTE if no route is found
see ip_output_if() for more return values

**Call shape [`ip6_output_hinted`](../net.lm2#L18423):**

```lm2
net\lwip\ip6_output_hinted(input_p input_src input_dest input_hl input_tc input_nexth input_netif_hint)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:1331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1331) · [ip6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L70)


<a id="method-capi_1c9e7fb201a0de14"></a>
## `ip6_output_if`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the packet to send (p->payload points to the data, e.g. next protocol header; if dest == LWIP_IP_HDRINCL, p already includes an IPv6 header and p->payload points to that IPv6 header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the source IPv6 address to send from (if src == IP6_ADDR_ANY, an IP address of the netif is selected and used as source address. if src == NULL, IP6_ADDR_ANY is used as source) (src is possibly not properly zoned) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination IPv6 address to send the packet to (possibly not properly zoned) |
| `hl` | `c.u8_t` | the Hop Limit value to be set in the IPv6 header |
| `tc` | `c.u8_t` | the Traffic Class value to be set in the IPv6 header |
| `nexth` | `c.u8_t` | the Next Header to be set in the IPv6 header |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which to send this packet |

```c
err_t ip6_output_if ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )
```

Sends an IPv6 packet on a network interface. This function constructs the IPv6 header. If the source IPv6 address is NULL, the IPv6 "ANY" address is used as source (usually during network startup). If the source IPv6 address it IP6_ADDR_ANY, the most appropriate IPv6 address of the outgoing network interface is filled in as source address. If the destination IPv6 address is LWIP_IP_HDRINCL, p is assumed to already include an IPv6 header and p->payload points to it instead of the data.

**Result:** ERR_OK if the packet was sent OK
ERR_BUF if p doesn't have enough space for IPv6/LINK headers
returns errors returned by netif->output_ip6

**Call shape [`ip6_output_if`](../net.lm2#L18682):**

```lm2
net\lwip\ip6_output_if(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:1123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1123) · [ip6.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L65)


<a id="method-capi_82120e17a4ac46d7"></a>
## `ip6_output_if_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | — |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | — |
| `hl` | `c.u8_t` | — |
| `tc` | `c.u8_t` | — |
| `nexth` | `c.u8_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t ip6_output_if_src ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )
```

Same as ip6_output_if() but 'src' address is not replaced by netif address when it is 'any'.

**Native result:** `err_t`.

**Call shape [`ip6_output_if_src`](../net.lm2#L18694):**

```lm2
net\lwip\ip6_output_if_src(input_p input_src input_dest input_hl input_tc input_nexth input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:1169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1169) · [ip6.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L67)


<a id="method-capi_9cff27c3aeb9afe2"></a>
## `ip6_reass`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | points to the IPv6 Fragment Header |

```c
struct pbuf * ip6_reass ( struct pbuf * p )
```

Reassembles incoming IPv6 fragments into an IPv6 datagram.

**Result:** NULL if reassembly is incomplete, pbuf pointing to
IPv6 Header if reassembly is complete

**Call shape [`ip6_reass`](../net.lm2#L15992):**

```lm2
net\lwip\ip6_reass(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6_frag.c:266](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L266) · [ip6_frag.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L126)


<a id="method-capi_3fe6644bf6f03c60"></a>
## `ip6_reass_tmr`

### Arguments

No arguments.

```c
void ip6_reass_tmr ( void )
```

**Native result:** `void`.

**Call shape [`ip6_reass_tmr`](../net.lm2#L20776):**

```lm2
net\lwip\ip6_reass_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ip6_frag.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ad155e1d9b9d3264"></a>
## `ip6_route`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the source IPv6 address, if known |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination IPv6 address for which to find the route |

```c
struct netif * ip6_route ( const ip6_addr_t * src , const ip6_addr_t * dest )
```

Finds the appropriate network interface for a given IPv6 address. It tries to select a netif following a sequence of heuristics: 1) if there is only 1 netif, return it 2) if the destination is a zoned address, match its zone to a netif 3) if the either the source or destination address is a scoped address, match the source address's zone (if set) or address (if not) to a netif 4) tries to match the destination subnet to a configured address 5) tries to find a router-announced route 6) tries to match the (unscoped) source address to the netif 7) returns the default netif, if configured

Note that each of the two given addresses may or may not be properly zoned.

**Result:** the netif on which to send to reach dest

**Call shape [`ip6_route`](../net.lm2#L15450):**

```lm2
net\lwip\ip6_route(input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L67) · [ip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L60)


<a id="method-capi_30e35ffc503bc459"></a>
## `ip6_select_source_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which to send a packet |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination we are trying to reach (possibly not properly zoned) |

```c
const ip_addr_t * ip6_select_source_address ( struct netif * netif , const ip6_addr_t * dest )
```

**Result:** the most suitable source address to use, or NULL if no suitable
source address is found

**Call shape [`ip6_select_source_address`](../net.lm2#L17814):**

```lm2
net\lwip\ip6_select_source_address(input_netif input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6.c:257](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L257) · [ip6.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L61)


<a id="method-capi_ac074ebf4a5a8a4e"></a>
## `ip6addr_aton`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | IPv6 address in ascii representation (e.g. "FF01::1") |
| `addr` | `@c.ip6_addr_t` | pointer to which to save the ip address in network order |

```c
int ip6addr_aton ( const char * cp , ip6_addr_t * addr )
```

Check whether "cp" is a valid ascii representation of an IPv6 address and convert to a binary address. Returns 1 if the address is valid, 0 if not.

**Result:** 1 if cp could be converted to addr, 0 on failure

**Call shape [`ip6addr_aton`](../net.lm2#L16601):**

```lm2
net\lwip\ip6addr_aton(input_cp input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6_addr.c:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L62) · [ip6_addr.h:359](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L359)


<a id="method-capi_fbb2e1839d1607d5"></a>
## `ip6addr_ntoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | ip6 address in network order to convert |

```c
char * ip6addr_ntoa ( const ip6_addr_t * addr )
```

returns ptr to static buffer; not reentrant!

Convert numeric IPv6 address into ASCII representation.
returns ptr to static buffer; not reentrant!

**Result:** pointer to a global static (!) buffer that holds the ASCII
representation of addr

**Call shape [`ip6addr_ntoa`](../net.lm2#L15411):**

```lm2
net\lwip\ip6addr_ntoa(input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6_addr.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L209) · [ip6_addr.h:360](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L360) · [ip6_addr.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L361)


<a id="method-capi_592b33c7fe421852"></a>
## `ip6addr_ntoa_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | ip6 address in network order to convert |
| `buf` | `@char` | target buffer where the string is stored |
| `buflen` | `int` | length of buf |

```c
char * ip6addr_ntoa_r ( const ip6_addr_t * addr , char * buf , int buflen )
```

Same as ipaddr_ntoa, but reentrant since a user-supplied buffer is used.

**Result:** either pointer to buf which now holds the ASCII
representation of addr or NULL if buf was too small

**Call shape [`ip6addr_ntoa_r`](../net.lm2#L16795):**

```lm2
net\lwip\ip6addr_ntoa_r(input_addr input_buf input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip6_addr.c:224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L224) · [ip6_addr.h:362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L362)


<a id="method-capi_7a55dff495418bef"></a>
## `ip_chksum_pseudo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs over that a checksum should be calculated (ip data part) |
| `proto` | `c.u8_t` | ip protocol (used for checksum of pseudo header) |
| `proto_len` | `c.u16_t` | length of the ip data part (used for checksum of pseudo header) |
| `src` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | source ip address (used for checksum of pseudo header) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |

```c
u16_t ip_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip_addr_t * src , const ip_addr_t * dest )
```

ip_chksum_pseudo:

Calculates the IPv4 or IPv6 pseudo Internet checksum used by TCP and UDP for a pbuf chain.
IP addresses are expected to be in network byte order.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`ip_chksum_pseudo`](../net.lm2#L18977):**

```lm2
net\lwip\ip_chksum_pseudo(input_p input_proto input_proto_len input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:366](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L366) · [inet_chksum.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L95)


<a id="method-capi_6955220926bd153e"></a>
## `ip_chksum_pseudo_partial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs over that a checksum should be calculated (ip data part) |
| `proto` | `c.u8_t` | ip protocol (used for checksum of pseudo header) |
| `proto_len` | `c.u16_t` | length of the ip data part (used for checksum of pseudo header) |
| `chksum_len` | `c.u16_t` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | source ip address (used for checksum of pseudo header) |
| `dest` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |

```c
u16_t ip_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip_addr_t * src , const ip_addr_t * dest )
```

ip_chksum_pseudo_partial:

Calculates the IPv4 or IPv6 pseudo Internet checksum used by TCP and UDP for a pbuf chain.

**Result:** checksum (as u16_t) to be saved directly in the protocol header

**Call shape [`ip_chksum_pseudo_partial`](../net.lm2#L18957):**

```lm2
net\lwip\ip_chksum_pseudo_partial(input_p input_proto input_proto_len input_chksum_len input_src input_dest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:514](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L514) · [inet_chksum.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L97)


<a id="method-capi_45f60131d2b8f63d"></a>
## `ip_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t ip_input ( struct pbuf * p , struct netif * inp )
```

**Native result:** `err_t`.

**Call shape [`ip_input`](../net.lm2#L18745):**

```lm2
net\lwip\ip_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip.h#L286)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e72cdd4c95e04778"></a>
## `ip_reass_init`

### Arguments

No arguments.

```c
void ip_reass_init ( void )
```

**Native result:** `void`.

**Call shape [`ip_reass_init`](../net.lm2#L20781):**

```lm2
net\lwip\ip_reass_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ip4_frag.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L70)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08cd8ecac67f1ac8"></a>
## `ip_reass_tmr`

### Arguments

No arguments.

```c
void ip_reass_tmr ( void )
```

Reassembly timer base function for both NO_SYS == 0 and 1 (!).

Should be called every 1000 msec (defined by IP_TMR_INTERVAL).

**Native result:** `void`.

**Call shape [`ip_reass_tmr`](../net.lm2#L20787):**

```lm2
net\lwip\ip_reass_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [ip4_frag.c:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L121) · [ip4_frag.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L71)


<a id="method-capi_8c66d3294d16a594"></a>
## `ipaddr_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | IP address in ascii representation (e.g. "127.0.0.1") |

```c
u32_t ipaddr_addr ( const char * cp )
```

For backwards compatibility

Ascii internet address interpretation routine.
The value returned is in network order.

**Result:** ip address in network order

**Call shape [`ipaddr_addr`](../net.lm2#L15280):**

```lm2
net\lwip\ipaddr_addr(input_cp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip4_addr.c:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L115) · [ip4_addr.h:210](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L210) · [ip4_addr.h:213](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L213)


<a id="method-capi_9a9dfc7aa76bbcda"></a>
## `ipaddr_aton`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `cp` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | IP address string to convert |
| `addr` | `@c.ip_addr_t` | conversion result is stored here |

```c
int ipaddr_aton ( const char * cp , ip_addr_t * addr )
```

**Result:** 1 on success, 0 on error

**Call shape [`ipaddr_aton`](../net.lm2#L16655):**

```lm2
net\lwip\ipaddr_aton(input_cp input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip.c:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L113) · [ip_addr.h:265](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L265)


<a id="method-capi_344b542a49ed64dd"></a>
## `ipaddr_ntoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | ip address in network order to convert |

```c
char * ipaddr_ntoa ( const ip_addr_t * addr )
```

**Result:** pointer to a global static (!) buffer that holds the ASCII
representation of addr

**Call shape [`ipaddr_ntoa`](../net.lm2#L15482):**

```lm2
net\lwip\ipaddr_ntoa(input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L70) · [ip_addr.h:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L263)


<a id="method-capi_09f3c6eb32f33055"></a>
## `ipaddr_ntoa_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | ip address in network order to convert |
| `buf` | `@char` | target buffer where the string is stored |
| `buflen` | `int` | length of buf |

```c
char * ipaddr_ntoa_r ( const ip_addr_t * addr , char * buf , int buflen )
```

**Result:** either pointer to buf which now holds the ASCII
representation of addr or NULL if buf was too small

**Call shape [`ipaddr_ntoa_r`](../net.lm2#L16810):**

```lm2
net\lwip\ipaddr_ntoa_r(input_addr input_buf input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [ip.c:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L91) · [ip_addr.h:264](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L264)


<a id="method-capi_f74ae4d18f2aadb4"></a>
## `lwip_accept`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `addr` | `c.lmx_control_extra_lwip_struct_sockaddr_b4fba88d2d` | — |
| `addrlen` | `@c.socklen_t` | — |

```c
int lwip_accept ( int s , struct sockaddr * addr , socklen_t * addrlen )
```

**Native result:** `int`.

**Call shape [`lwip_accept`](../net.lm2#L20223):**

```lm2
net\lwip\lwip_accept(input_s input_addr input_addrlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L595)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1c2ebec2a8083ac5"></a>
## `lwip_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `name` | `c.lmx_control_extra_lwip_readonly_struct_sockaddr_bf1bc37abd` | — |
| `namelen` | `c.socklen_t` | — |

```c
int lwip_bind ( int s , const struct sockaddr * name , socklen_t namelen )
```

**Native result:** `int`.

**Call shape [`lwip_bind`](../net.lm2#L20122):**

```lm2
net\lwip\lwip_bind(input_s input_name input_namelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:596](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L596)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1bf8dd8d9281e989"></a>
## `lwip_chksum_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `len` | `c.u16_t` | — |

```c
u16_t lwip_chksum_copy ( void * dst , const void * src , u16_t len )
```

Safe but slow: first call MEMCPY, then call LWIP_CHKSUM. For architectures with big caches, data might still be in cache when generating the checksum after copying.

**Native result:** `u16_t`.

**Call shape [`lwip_chksum_copy`](../net.lm2#L20377):**

```lm2
net\lwip\lwip_chksum_copy(input_dst input_src input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [inet_chksum.c:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L598) · [inet_chksum.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L77)


<a id="method-capi_2b649d850b1bc8af"></a>
## `lwip_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |

```c
int lwip_close ( int s )
```

**Native result:** `int`.

**Call shape [`lwip_close`](../net.lm2#L16392):**

```lm2
net\lwip\lwip_close(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:602](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L602)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c775303dc2512711"></a>
## `lwip_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `name` | `c.lmx_control_extra_lwip_readonly_struct_sockaddr_bf1bc37abd` | — |
| `namelen` | `c.socklen_t` | — |

```c
int lwip_connect ( int s , const struct sockaddr * name , socklen_t namelen )
```

**Native result:** `int`.

**Call shape [`lwip_connect`](../net.lm2#L20129):**

```lm2
net\lwip\lwip_connect(input_s input_name input_namelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L603)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_928f37af39f05c8d"></a>
## `lwip_cyclic_timer`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@` | unused argument |

```c
void lwip_cyclic_timer ( void * arg )
```

Timer callback function that calls cyclic->handler() and reschedules itself.

**Native result:** `void`.

**Call shape [`lwip_cyclic_timer`](../net.lm2#L20908):**

```lm2
net\lwip\lwip_cyclic_timer(input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [timeouts.c:223](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L223) · [timeouts.h:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L119)


<a id="method-capi_dff443e26cbe27f0"></a>
## `lwip_fcntl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `cmd` | `int` | — |
| `val` | `int` | — |

```c
int lwip_fcntl ( int s , int cmd , int val )
```

**Native result:** `int`.

**Call shape [`lwip_fcntl`](../net.lm2#L16416):**

```lm2
net\lwip\lwip_fcntl(input_s input_cmd input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L626)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c9bfdff3aee62e42"></a>
## `lwip_freeaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ai` | `c.lmx_control_extra_lwip_struct_addrinfo_e9334b949a` | — |

```c
void lwip_freeaddrinfo ( struct addrinfo * ai )
```

**Native result:** `void`.

**Call shape [`lwip_freeaddrinfo`](../net.lm2#L15536):**

```lm2
net\lwip\lwip_freeaddrinfo(input_ai)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netdb.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L125)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9c006489c5b24766"></a>
## `lwip_fuzz_rand`

### Arguments

No arguments.

```c
u32_t lwip_fuzz_rand ( void )
```

Use a special, reproducible version of rand() for fuzz tests?

**Native result:** `u32_t`.

**Call shape [`lwip_fuzz_rand`](../net.lm2#L20675):**

```lm2
net\lwip\lwip_fuzz_rand()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [arch.h:385](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/arch.h#L385) · [arch.h:390](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/arch.h#L390)


<a id="method-capi_1ef9855c36a9876f"></a>
## `lwip_getaddrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `nodename` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `servname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `hints` | `c.lmx_control_extra_lwip_readonly_struct_addrinfo_a5cbe893bc` | — |
| `res` | `c.lmx_control_extra_lwip_struct_addrinfo_bde75bf4e0` | — |

```c
int lwip_getaddrinfo ( const char * nodename , const char * servname , const struct addrinfo * hints , struct addrinfo * * res )
```

**Native result:** `int`.

**Call shape [`lwip_getaddrinfo`](../net.lm2#L16470):**

```lm2
net\lwip\lwip_getaddrinfo(input_nodename input_servname input_hints input_res)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netdb.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L126)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1d8db589e4f5f93e"></a>
## `lwip_gethostbyname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
struct hostent * lwip_gethostbyname ( const char * name )
```

**Native result:** `struct hostent *`.

**Call shape [`lwip_gethostbyname`](../net.lm2#L15298):**

```lm2
net\lwip\lwip_gethostbyname(input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netdb.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L122)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a3b7790af57db46f"></a>
## `lwip_gethostbyname_r`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `ret` | `c.lmx_control_extra_lwip_struct_hostent_76acaa2dc7` | — |
| `buf` | `@char` | — |
| `buflen` | `size_t` | — |
| `result` | `c.lmx_control_extra_lwip_struct_hostent_2a488b3086` | — |
| `h_errnop` | `@int` | — |

```c
int lwip_gethostbyname_r ( const char * name , struct hostent * ret , char * buf , size_t buflen , struct hostent * * result , int * h_errnop )
```

**Native result:** `int`.

**Call shape [`lwip_gethostbyname_r`](../net.lm2#L16527):**

```lm2
net\lwip\lwip_gethostbyname_r(input_name input_ret input_buf input_buflen input_result input_h_errnop)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netdb.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L123)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2955d42c79e1f5fe"></a>
## `lwip_getpeername`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `name` | `c.lmx_control_extra_lwip_struct_sockaddr_b4fba88d2d` | — |
| `namelen` | `@c.socklen_t` | — |

```c
int lwip_getpeername ( int s , struct sockaddr * name , socklen_t * namelen )
```

**Native result:** `int`.

**Call shape [`lwip_getpeername`](../net.lm2#L20236):**

```lm2
net\lwip\lwip_getpeername(input_s input_name input_namelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L598)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ab31ae92650b714"></a>
## `lwip_getsockname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `name` | `c.lmx_control_extra_lwip_struct_sockaddr_b4fba88d2d` | — |
| `namelen` | `@c.socklen_t` | — |

```c
int lwip_getsockname ( int s , struct sockaddr * name , socklen_t * namelen )
```

**Native result:** `int`.

**Call shape [`lwip_getsockname`](../net.lm2#L20243):**

```lm2
net\lwip\lwip_getsockname(input_s input_name input_namelen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:599](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L599)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5b0e353bbd618ef9"></a>
## `lwip_getsockopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `level` | `int` | — |
| `optname` | `int` | — |
| `optval` | `@` | — |
| `optlen` | `@c.socklen_t` | — |

```c
int lwip_getsockopt ( int s , int level , int optname , void * optval , socklen_t * optlen )
```

**Native result:** `int`.

**Call shape [`lwip_getsockopt`](../net.lm2#L20293):**

```lm2
net\lwip\lwip_getsockopt(input_s input_level input_optname input_optval input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:600](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L600)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d95e7e07688ff430"></a>
## `lwip_htonl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `c.u32_t` | u32_t in host byte order |

```c
u32_t lwip_htonl ( u32_t x )
```

Convert an u32_t from host- to network byte order.

**Result:** n in network byte order

**Call shape [`lwip_htonl`](../net.lm2#L16276):**

```lm2
net\lwip\lwip_htonl(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.c:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/def.c#L83) · [def.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L101)


<a id="method-capi_ca767eec311ea079"></a>
## `lwip_htons`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `c.u16_t` | u16_t in host byte order |

```c
u16_t lwip_htons ( u16_t x )
```

Convert an u16_t from host- to network byte order.

**Result:** n in network byte order

**Call shape [`lwip_htons`](../net.lm2#L16244):**

```lm2
net\lwip\lwip_htons(input_x)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.c:69](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/def.c#L69) · [def.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L96)


<a id="method-capi_fe891894cfd73e9e"></a>
## `lwip_if_indextoname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ifindex` | `unsigned` | — |
| `ifname` | `@char` | — |

```c
char * lwip_if_indextoname ( unsigned int ifindex , char * ifname )
```

**Native result:** `char *`.

**Call shape [`lwip_if_indextoname`](../net.lm2#L20612):**

```lm2
net\lwip\lwip_if_indextoname(input_ifindex input_ifname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [if_api.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/if_api.h#L56)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d280d3375f0e4b2d"></a>
## `lwip_if_nametoindex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ifname` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
unsigned int lwip_if_nametoindex ( const char * ifname )
```

**Native result:** `unsigned int`.

**Call shape [`lwip_if_nametoindex`](../net.lm2#L15289):**

```lm2
net\lwip\lwip_if_nametoindex(input_ifname)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [if_api.h:57](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/if_api.h#L57)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b7dca365e3fd5af9"></a>
## `lwip_inet_ntop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `dst` | `@char` | — |
| `size` | `c.socklen_t` | — |

```c
const char * lwip_inet_ntop ( int af , const void * src , char * dst , socklen_t size )
```

**Native result:** `const char *`.

**Call shape [`lwip_inet_ntop`](../net.lm2#L20145):**

```lm2
net\lwip\lwip_inet_ntop(input_af input_src input_dst input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:627](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L627)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a77c357e5dea907a"></a>
## `lwip_inet_pton`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `af` | `int` | — |
| `src` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `dst` | `@` | — |

```c
int lwip_inet_pton ( int af , const char * src , void * dst )
```

**Native result:** `int`.

**Call shape [`lwip_inet_pton`](../net.lm2#L20073):**

```lm2
net\lwip\lwip_inet_pton(input_af input_src input_dst)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:628](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L628)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a3848ee657db89c"></a>
## `lwip_init`

### Arguments

No arguments.

```c
void lwip_init ( void )
```

Modules initialization

**Native result:** `void`.

**Call shape [`lwip_init`](../net.lm2#L20793):**

```lm2
net\lwip\lwip_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [init.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/init.h#L93) · [init.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/init.h#L94)


<a id="method-capi_bd13573fb483e6c3"></a>
## `lwip_ioctl`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `cmd` | `c.long` | — |
| `argp` | `@` | — |

```c
int lwip_ioctl ( int s , long cmd , void * argp )
```

**Native result:** `int`.

**Call shape [`lwip_ioctl`](../net.lm2#L20257):**

```lm2
net\lwip\lwip_ioctl(input_s input_cmd input_argp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:625](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L625)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a5ff621174d189d5"></a>
## `lwip_itoa`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `result` | `@char` | — |
| `bufsize` | `size_t` | — |
| `number` | `int` | — |

```c
void lwip_itoa ( char * result , size_t bufsize , int number )
```

This can be #defined to itoa() or snprintf(result, bufsize, "%d", number) depending on your platform

**Native result:** `void`.

**Call shape [`lwip_itoa`](../net.lm2#L20582):**

```lm2
net\lwip\lwip_itoa(input_result input_bufsize input_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L132) · [def.h:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L133)


<a id="method-capi_63393506bf59c0f3"></a>
## `lwip_listen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `backlog` | `int` | — |

```c
int lwip_listen ( int s , int backlog )
```

**Native result:** `int`.

**Call shape [`lwip_listen`](../net.lm2#L16403):**

```lm2
net\lwip\lwip_listen(input_s input_backlog)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:604](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L604)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5225f3cc3b280df5"></a>
## `lwip_memcmp_consttime`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s1` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `s2` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `len` | `size_t` | — |

```c
int lwip_memcmp_consttime ( const void * s1 , const void * s2 , size_t len )
```

This could be #defined to something existing on your platform The goal of this function is to compare memory with constant runtime in order to prevent timing attacks to various parts in the stack. To do that, in contrast to memcmp(), it only returns: 0: equal != 0: not equal

**Native result:** `int`.

**Call shape [`lwip_memcmp_consttime`](../net.lm2#L17013):**

```lm2
net\lwip\lwip_memcmp_consttime(input_s1 input_s2 input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.h:152](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L152) · [def.h:159](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L159)


<a id="method-capi_78cb9f398c26a8e3"></a>
## `lwip_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fds` | `c.lmx_control_extra_lwip_struct_pollfd_d9e14947fa` | — |
| `nfds` | `c.nfds_t` | — |
| `timeout` | `int` | — |

```c
int lwip_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Native result:** `int`.

**Call shape [`lwip_poll`](../net.lm2#L19132):**

```lm2
net\lwip\lwip_poll(input_fds input_nfds input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:623](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L623)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3fce336ac426bf1"></a>
## `lwip_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `mem` | `@` | — |
| `len` | `size_t` | — |

```c
ssize_t lwip_read ( int s , void * mem , size_t len )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_read`](../net.lm2#L20307):**

```lm2
net\lwip\lwip_read(input_s input_mem input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L606)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ed9b23111ed86056"></a>
## `lwip_readv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `iov` | `c.lmx_control_extra_lwip_readonly_struct_iovec_20fbf1d5eb` | — |
| `iovcnt` | `int` | — |

```c
ssize_t lwip_readv ( int s , const struct iovec * iov , int iovcnt )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_readv`](../net.lm2#L20087):**

```lm2
net\lwip\lwip_readv(input_s input_iov input_iovcnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:607](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L607)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de7570fa72eff904"></a>
## `lwip_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `mem` | `@` | — |
| `len` | `size_t` | — |
| `flags` | `int` | — |

```c
ssize_t lwip_recv ( int s , void * mem , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_recv`](../net.lm2#L20323):**

```lm2
net\lwip\lwip_recv(input_s input_mem input_len input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:605](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L605)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_60f403675a93888a"></a>
## `lwip_recvfrom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `mem` | `@` | — |
| `len` | `size_t` | — |
| `flags` | `int` | — |
| `from` | `c.lmx_control_extra_lwip_struct_sockaddr_b4fba88d2d` | — |
| `fromlen` | `@c.socklen_t` | — |

```c
ssize_t lwip_recvfrom ( int s , void * mem , size_t len , int flags , struct sockaddr * from , socklen_t * fromlen )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_recvfrom`](../net.lm2#L20343):**

```lm2
net\lwip\lwip_recvfrom(input_s input_mem input_len input_flags input_from input_fromlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:608](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L608)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd5858bfadb63fd2"></a>
## `lwip_recvmsg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `message` | `c.lmx_control_extra_lwip_struct_msghdr_4427c58ced` | — |
| `flags` | `int` | — |

```c
ssize_t lwip_recvmsg ( int s , struct msghdr * message , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_recvmsg`](../net.lm2#L20209):**

```lm2
net\lwip\lwip_recvmsg(input_s input_message input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L610)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7a5a65fc1c4b021d"></a>
## `lwip_select`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `maxfdp1` | `int` | — |
| `readset` | `@c.fd_set` | — |
| `writeset` | `@c.fd_set` | — |
| `exceptset` | `@c.fd_set` | — |
| `timeout` | `c.lmx_control_extra_lwip_struct_timeval_747ddeb7dd` | — |

```c
int lwip_select ( int maxfdp1 , fd_set * readset , fd_set * writeset , fd_set * exceptset , struct timeval * timeout )
```

**Native result:** `int`.

**Call shape [`lwip_select`](../net.lm2#L20361):**

```lm2
net\lwip\lwip_select(input_maxfdp1 input_readset input_writeset input_exceptset input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:619](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L619)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_504f36a5299bb072"></a>
## `lwip_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `size` | `size_t` | — |
| `flags` | `int` | — |

```c
ssize_t lwip_send ( int s , const void * dataptr , size_t size , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_send`](../net.lm2#L20195):**

```lm2
net\lwip\lwip_send(input_s input_dataptr input_size input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:611](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L611)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f502b3f3d3b12b87"></a>
## `lwip_sendmsg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `message` | `c.lmx_control_extra_lwip_readonly_struct_msghdr_2a8606aae2` | — |
| `flags` | `int` | — |

```c
ssize_t lwip_sendmsg ( int s , const struct msghdr * message , int flags )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_sendmsg`](../net.lm2#L20108):**

```lm2
net\lwip\lwip_sendmsg(input_s input_message input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:612](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L612)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06429e1c8fe0a337"></a>
## `lwip_sendto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `size` | `size_t` | — |
| `flags` | `int` | — |
| `to` | `c.lmx_control_extra_lwip_readonly_struct_sockaddr_bf1bc37abd` | — |
| `tolen` | `c.socklen_t` | — |

```c
ssize_t lwip_sendto ( int s , const void * dataptr , size_t size , int flags , const struct sockaddr * to , socklen_t tolen )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_sendto`](../net.lm2#L20179):**

```lm2
net\lwip\lwip_sendto(input_s input_dataptr input_size input_flags input_to input_tolen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:613](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L613)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ae3b5af86fc8cb70"></a>
## `lwip_setsockopt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `level` | `int` | — |
| `optname` | `int` | — |
| `optval` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `optlen` | `c.socklen_t` | — |

```c
int lwip_setsockopt ( int s , int level , int optname , const void * optval , socklen_t optlen )
```

**Native result:** `int`.

**Call shape [`lwip_setsockopt`](../net.lm2#L20275):**

```lm2
net\lwip\lwip_setsockopt(input_s input_level input_optname input_optval input_optlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:601](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L601)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4258e281f542a082"></a>
## `lwip_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `how` | `int` | — |

```c
int lwip_shutdown ( int s , int how )
```

**Native result:** `int`.

**Call shape [`lwip_shutdown`](../net.lm2#L16427):**

```lm2
net\lwip\lwip_shutdown(input_s input_how)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:597](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L597)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_076d648319c28b5f"></a>
## `lwip_socket`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `domain` | `int` | — |
| `type` | `int` | — |
| `protocol` | `int` | — |

```c
int lwip_socket ( int domain , int type , int protocol )
```

**Native result:** `int`.

**Call shape [`lwip_socket`](../net.lm2#L16383):**

```lm2
net\lwip\lwip_socket(input_domain input_type input_protocol)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L615)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8ef6492aa7989f4b"></a>
## `lwip_socket_thread_cleanup`

### Arguments

No arguments.

```c
void lwip_socket_thread_cleanup ( void )
```

LWIP_NETCONN_SEM_PER_THREAD==1: destroy thread-local semaphore

**Native result:** `void`.

**Call shape [`lwip_socket_thread_cleanup`](../net.lm2#L20799):**

```lm2
net\lwip\lwip_socket_thread_cleanup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549) · [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549)


<a id="method-capi_22a2ca29edd13188"></a>
## `lwip_socket_thread_init`

### Arguments

No arguments.

```c
void lwip_socket_thread_init ( void )
```

LWIP_NETCONN_SEM_PER_THREAD==1: initialize thread-local semaphore

**Native result:** `void`.

**Call shape [`lwip_socket_thread_init`](../net.lm2#L20805):**

```lm2
net\lwip\lwip_socket_thread_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548) · [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548)


<a id="method-capi_1e67ba3633783fca"></a>
## `lwip_strerr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `err` | `c.err_t` | — |

```c
extern const char * lwip_strerr ( err_t err )
```

**Native result:** `const char *`.

**Call shape [`lwip_strerr`](../net.lm2#L15248):**

```lm2
net\lwip\lwip_strerr(input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [err.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/err.h#L104)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_94ca03ca4947524c"></a>
## `lwip_stricmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `str2` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
int lwip_stricmp ( const char * str1 , const char * str2 )
```

This can be #defined to stricmp() or strcasecmp() depending on your platform

**Native result:** `int`.

**Call shape [`lwip_stricmp`](../net.lm2#L15331):**

```lm2
net\lwip\lwip_stricmp(input_str1 input_str2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.h:140](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L140) · [def.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L141)


<a id="method-capi_77649a155705ca9a"></a>
## `lwip_strnicmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `str1` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `str2` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `len` | `size_t` | — |

```c
int lwip_strnicmp ( const char * str1 , const char * str2 , size_t len )
```

This can be #defined to strnicmp() or strncasecmp() depending on your platform

**Native result:** `int`.

**Call shape [`lwip_strnicmp`](../net.lm2#L16507):**

```lm2
net\lwip\lwip_strnicmp(input_str1 input_str2 input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L136) · [def.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L137)


<a id="method-capi_b7f012a70b2ead63"></a>
## `lwip_strnistr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `token` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `n` | `size_t` | — |

```c
char * lwip_strnistr ( const char * buffer , const char * token , size_t n )
```

This can be #defined to strnistr() depending on your platform

**Native result:** `char *`.

**Call shape [`lwip_strnistr`](../net.lm2#L16485):**

```lm2
net\lwip\lwip_strnistr(input_buffer input_token input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.h:148](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L148) · [def.h:149](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L149)


<a id="method-capi_53dca5ee3d28554f"></a>
## `lwip_strnstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buffer` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `token` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `n` | `size_t` | — |

```c
char * lwip_strnstr ( const char * buffer , const char * token , size_t n )
```

This can be #defined to strnstr() depending on your platform

**Native result:** `char *`.

**Call shape [`lwip_strnstr`](../net.lm2#L16493):**

```lm2
net\lwip\lwip_strnstr(input_buffer input_token input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [def.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L144) · [def.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L145)


<a id="method-capi_9706fc665dbc48fd"></a>
## `lwip_tcp_event`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `arg` | `@` | — |
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | — |
| `arg3` | `c.lmx_control_extra_lwip_enum_lwip_event_7182bc260b` | — |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `size` | `c.u16_t` | — |
| `err` | `c.err_t` | — |

```c
err_t lwip_tcp_event ( void * arg , struct tcp_pcb * pcb , enum lwip_event , struct pbuf * p , u16_t size , err_t err )
```

**Native result:** `err_t`.

**Call shape [`lwip_tcp_event`](../net.lm2#L20397):**

```lm2
net\lwip\lwip_tcp_event(input_arg input_pcb input_arg3 input_p input_size input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.h:402](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L402)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe2da290ed32a205"></a>
## `lwip_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `size` | `size_t` | — |

```c
ssize_t lwip_write ( int s , const void * dataptr , size_t size )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_write`](../net.lm2#L20159):**

```lm2
net\lwip\lwip_write(input_s input_dataptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:616](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L616)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_631f8ea62e29d528"></a>
## `lwip_writev`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `int` | — |
| `iov` | `c.lmx_control_extra_lwip_readonly_struct_iovec_20fbf1d5eb` | — |
| `iovcnt` | `int` | — |

```c
ssize_t lwip_writev ( int s , const struct iovec * iov , int iovcnt )
```

**Native result:** `ssize_t`.

**Call shape [`lwip_writev`](../net.lm2#L20094):**

```lm2
net\lwip\lwip_writev(input_s input_iov input_iovcnt)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sockets.h:617](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L617)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6d6a60caddff84e"></a>
## `mem_calloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `count` | `c.mem_size_t` | number of objects to allocate |
| `size` | `c.mem_size_t` | size of the objects to allocate |

```c
void * mem_calloc ( mem_size_t count , mem_size_t size )
```

Contiguously allocates enough space for count objects that are size bytes of memory each and returns a pointer to the allocated memory.

The allocated memory is filled with bytes of value zero.

**Result:** pointer to allocated memory / NULL pointer if there is an error

**Call shape [`mem_calloc`](../net.lm2#L16183):**

```lm2
net\lwip\mem_calloc(input_count input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mem.c:975](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/mem.c#L975) · [mem.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L75)


<a id="method-capi_439a7381a42e9d3b"></a>
## `mem_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@` | is the pointer as returned by a previous call to mem_malloc() |

```c
void mem_free ( void * mem )
```

**Native result:** `void`.

**Call shape [`mem_free`](../net.lm2#L20925):**

```lm2
net\lwip\mem_free(input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mem.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L76) · [mem.c:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/mem.c#L212)


<a id="method-capi_e4f0f881c014efef"></a>
## `mem_free_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `m` | `@` | — |

```c
err_t mem_free_callback ( void * m )
```

**Native result:** `err_t`.

**Call shape [`mem_free_callback`](../net.lm2#L20917):**

```lm2
net\lwip\mem_free_callback(input_m)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L97)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a865ab7c4b82827b"></a>
## `mem_init`

### Arguments

No arguments.

```c
void mem_init ( void )
```

**Native result:** `void`.

**Call shape [`mem_init`](../net.lm2#L20810):**

```lm2
net\lwip\mem_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [mem.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L72)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cbe7736a80237456"></a>
## `mem_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `size` | `c.mem_size_t` | is the minimum size of the requested block in bytes. |

```c
void * mem_malloc ( mem_size_t size )
```

**Native result:** `void *`.

**Call shape [`mem_malloc`](../net.lm2#L16192):**

```lm2
net\lwip\mem_malloc(input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mem.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L74) · [mem.c:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/mem.c#L188)


<a id="method-capi_1643c0af6b43b612"></a>
## `mem_trim`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `@` | pointer to memory allocated by mem_malloc the is to be shrunk |
| `size` | `c.mem_size_t` | required size after shrinking (needs to be smaller than or equal to the previous size) |

```c
void * mem_trim ( void * mem , mem_size_t size )
```

**Native result:** `void *`.

**Call shape [`mem_trim`](../net.lm2#L20409):**

```lm2
net\lwip\mem_trim(input_mem input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mem.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L73) · [mem.c:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/mem.c#L678) · [mem.c:679](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/lwip/src/core/mem.c#L679)


<a id="method-capi_1ee5a71cf5d3ada7"></a>
## `memp_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.memp_t` | the pool where to put mem |
| `mem` | `@` | the memp element to free |

```c
void memp_free ( memp_t type , void * mem )
```

Put an element back into its pool.

**Native result:** `void`.

**Call shape [`memp_free`](../net.lm2#L19741):**

```lm2
net\lwip\memp_free(input_type input_mem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [memp.c:413](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/memp.c#L413) · [memp.h:149](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L149)


<a id="method-capi_0752c30bcd369819"></a>
## `memp_init`

### Arguments

No arguments.

```c
void memp_init ( void )
```

Initializes lwIP built-in pools. Related functions: memp_malloc, memp_free

Carves out memp_memory into linked lists for each pool-type.

**Native result:** `void`.

**Call shape [`memp_init`](../net.lm2#L20816):**

```lm2
net\lwip\memp_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [memp.c:217](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/memp.c#L217) · [memp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L141)


<a id="method-capi_3c6ce8233a3e4a1c"></a>
## `memp_malloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.memp_t` | — |

```c
void * memp_malloc ( memp_t type )
```

**Native result:** `void *`.

**Call shape [`memp_malloc`](../net.lm2#L16202):**

```lm2
net\lwip\memp_malloc(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [memp.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c34b2a1a395fafed"></a>
## `memp_malloc_fn`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.memp_t` | — |
| `file` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `line` | `c.lmx_control_extra_lwip_readonly_int_ed3c31773f` | — |

```c
void * memp_malloc_fn ( memp_t type , const char * file , const int line )
```

**Native result:** `void *`.

**Call shape [`memp_malloc_fn`](../net.lm2#L19729):**

```lm2
net\lwip\memp_malloc_fn(input_type input_file input_line)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [memp.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L144)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_aa863d246e086e7f"></a>
## `mib2_add_arp_entry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ip` | `@c.ip4_addr_t` | — |

```c
void mib2_add_arp_entry ( struct netif * ni , ip4_addr_t * ip )
```

ARP (for atTable and ipNetToMediaTable)

**Native result:** `void`.

**Call shape [`mib2_add_arp_entry`](../net.lm2#L18252):**

```lm2
net\lwip\mib2_add_arp_entry(input_ni input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L150) · [snmp.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L151)


<a id="method-capi_5203b0521c95e3d5"></a>
## `mib2_add_ip4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void mib2_add_ip4 ( struct netif * ni )
```

IP

**Native result:** `void`.

**Call shape [`mib2_add_ip4`](../net.lm2#L15931):**

```lm2
net\lwip\mib2_add_ip4(input_ni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:158](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L158) · [snmp.h:160](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L160)


<a id="method-capi_e6d254a3a5081903"></a>
## `mib2_add_route_ip4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dflt` | `c.u8_t` | — |
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void mib2_add_route_ip4 ( u8_t dflt , struct netif * ni )
```

**Native result:** `void`.

**Call shape [`mib2_add_route_ip4`](../net.lm2#L20018):**

```lm2
net\lwip\mib2_add_route_ip4(input_dflt input_ni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L162)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_90ed24bc31f6ab2f"></a>
## `mib2_netif_added`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void mib2_netif_added ( struct netif * ni )
```

network interface

**Native result:** `void`.

**Call shape [`mib2_netif_added`](../net.lm2#L15937):**

```lm2
net\lwip\mib2_netif_added(input_ni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L145) · [snmp.h:146](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L146)


<a id="method-capi_fc288ed8a8dcc284"></a>
## `mib2_netif_removed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void mib2_netif_removed ( struct netif * ni )
```

**Native result:** `void`.

**Call shape [`mib2_netif_removed`](../net.lm2#L15942):**

```lm2
net\lwip\mib2_netif_removed(input_ni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L147)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c3224574f1cf001d"></a>
## `mib2_remove_arp_entry`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ip` | `@c.ip4_addr_t` | — |

```c
void mib2_remove_arp_entry ( struct netif * ni , ip4_addr_t * ip )
```

**Native result:** `void`.

**Call shape [`mib2_remove_arp_entry`](../net.lm2#L18258):**

```lm2
net\lwip\mib2_remove_arp_entry(input_ni input_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:152](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L152)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5933a92fa3dff48f"></a>
## `mib2_remove_ip4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void mib2_remove_ip4 ( struct netif * ni )
```

**Native result:** `void`.

**Call shape [`mib2_remove_ip4`](../net.lm2#L15947):**

```lm2
net\lwip\mib2_remove_ip4(input_ni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:161](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L161)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5d64d18566764310"></a>
## `mib2_remove_route_ip4`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dflt` | `c.u8_t` | — |
| `ni` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void mib2_remove_route_ip4 ( u8_t dflt , struct netif * ni )
```

**Native result:** `void`.

**Call shape [`mib2_remove_route_ip4`](../net.lm2#L20024):**

```lm2
net\lwip\mib2_remove_route_ip4(input_dflt input_ni)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L163)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3cb358d030f7da6"></a>
## `mib2_udp_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |

```c
void mib2_udp_bind ( struct udp_pcb * pcb )
```

UDP

**Native result:** `void`.

**Call shape [`mib2_udp_bind`](../net.lm2#L16152):**

```lm2
net\lwip\mib2_udp_bind(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:166](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L166) · [snmp.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L168)


<a id="method-capi_28ae781bea111340"></a>
## `mib2_udp_unbind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |

```c
void mib2_udp_unbind ( struct udp_pcb * pcb )
```

**Native result:** `void`.

**Call shape [`mib2_udp_unbind`](../net.lm2#L16157):**

```lm2
net\lwip\mib2_udp_unbind(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [snmp.h:169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L169)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_33f510e43b8bd59b"></a>
## `mld6_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the mld packet, p->payload pointing to the icmpv6 header |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which this packet was received |

```c
void mld6_input ( struct pbuf * p , struct netif * inp )
```

Process an input MLD message. Called by icmp6_input.

**Native result:** `void`.

**Call shape [`mld6_input`](../net.lm2#L18782):**

```lm2
net\lwip\mld6_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L220) · [mld6.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L79)


<a id="method-capi_25a4cb7da8e8634f"></a>
## `mld6_joingroup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `srcaddr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | ipv6 address (zoned) of the network interface which should join a new group. If IP6_ADDR_ANY6, join on all netifs |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the ipv6 address of the group to join (possibly but not necessarily zoned) |

```c
err_t mld6_joingroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )
```

**Result:** ERR_OK if group was joined on the netif(s), an err_t otherwise

**Call shape [`mld6_joingroup`](../net.lm2#L15463):**

```lm2
net\lwip\mld6_joingroup(input_srcaddr input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L299) · [mld6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L80)


<a id="method-capi_3f07cbc5eea1ae07"></a>
## `mld6_joingroup_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface which should join a new group. |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the ipv6 address of the group to join (possibly but not necessarily zoned) |

```c
err_t mld6_joingroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )
```

**Result:** ERR_OK if group was joined on the netif, an err_t otherwise

**Call shape [`mld6_joingroup_netif`](../net.lm2#L17826):**

```lm2
net\lwip\mld6_joingroup_netif(input_netif input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L337) · [mld6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L81)


<a id="method-capi_2e7a79f70ca23a16"></a>
## `mld6_leavegroup`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `srcaddr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | ipv6 address (zoned) of the network interface which should leave the group. If IP6_ADDR_ANY6, leave on all netifs |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the ipv6 address of the group to leave (possibly, but not necessarily zoned) |

```c
err_t mld6_leavegroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )
```

**Result:** ERR_OK if group was left on the netif(s), an err_t otherwise

**Call shape [`mld6_leavegroup`](../net.lm2#L15471):**

```lm2
net\lwip\mld6_leavegroup(input_srcaddr input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:391](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L391) · [mld6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L82)


<a id="method-capi_d8fc0866c21dde92"></a>
## `mld6_leavegroup_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface which should leave the group. |
| `groupaddr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the ipv6 address of the group to leave (possibly, but not necessarily zoned) |

```c
err_t mld6_leavegroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )
```

**Result:** ERR_OK if group was left on the netif, an err_t otherwise

**Call shape [`mld6_leavegroup_netif`](../net.lm2#L17833):**

```lm2
net\lwip\mld6_leavegroup_netif(input_netif input_groupaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:427](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L427) · [mld6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L83)


<a id="method-capi_cae7d0d9a52cc2b7"></a>
## `mld6_lookfor_group`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ifp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface for which to look |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the group ipv6 address to search for |

```c
struct mld_group * mld6_lookfor_group ( struct netif * ifp , const ip6_addr_t * addr )
```

Search for a group that is joined on a netif

**Result:** a struct mld_group* if the group has been found,
NULL if the group wasn't found.

**Call shape [`mld6_lookfor_group`](../net.lm2#L17802):**

```lm2
net\lwip\mld6_lookfor_group(input_ifp input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L135) · [mld6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L78)


<a id="method-capi_ba9da664485343fd"></a>
## `mld6_report_groups`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which report MLD memberships |

```c
void mld6_report_groups ( struct netif * netif )
```

Report MLD memberships for this interface

**Native result:** `void`.

**Call shape [`mld6_report_groups`](../net.lm2#L15872):**

```lm2
net\lwip\mld6_report_groups(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L119) · [mld6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L76)


<a id="method-capi_f7fe6660942bc19f"></a>
## `mld6_stop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which stop MLD processing |

```c
err_t mld6_stop ( struct netif * netif )
```

Stop MLD processing on interface

**Native result:** `err_t`.

**Call shape [`mld6_stop`](../net.lm2#L15778):**

```lm2
net\lwip\mld6_stop(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [mld6.c:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L90) · [mld6.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L75)


<a id="method-capi_960fc2472e5436cd"></a>
## `mld6_tmr`

### Arguments

No arguments.

```c
void mld6_tmr ( void )
```

Periodic timer for mld processing. Must be called every MLD6_TMR_INTERVAL milliseconds (100).

When a delaying member expires, a membership report is sent.

**Native result:** `void`.

**Call shape [`mld6_tmr`](../net.lm2#L20822):**

```lm2
net\lwip\mld6_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [mld6.c:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L489) · [mld6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L77)


<a id="method-capi_0077a721975b5bef"></a>
## `nd6_adjust_mld_membership`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The netif that owns the address. |
| `addr_idx` | `c.s8_t` | The index of the address. |
| `new_state` | `c.u8_t` | The new (IP6_ADDR_) state for the address. |

```c
void nd6_adjust_mld_membership ( struct netif * netif , s8_t addr_idx , u8_t new_state )
```

The state of a local IPv6 address entry is about to change. If needed, join or leave the solicited-node multicast group for the address.

**Native result:** `void`.

**Call shape [`nd6_adjust_mld_membership`](../net.lm2#L18186):**

```lm2
net\lwip\nd6_adjust_mld_membership(input_netif input_addr_idx input_new_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:2446](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2446) · [nd6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L80)


<a id="method-capi_de31049dae22e6e2"></a>
## `nd6_cleanup_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | points to a network interface |

```c
void nd6_cleanup_netif ( struct netif * netif )
```

Remove all prefix, neighbor_cache and router entries of the specified netif.

**Native result:** `void`.

**Call shape [`nd6_cleanup_netif`](../net.lm2#L15878):**

```lm2
net\lwip\nd6_cleanup_netif(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:2412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2412) · [nd6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L78)


<a id="method-capi_b4a0d16f3bf0ad06"></a>
## `nd6_clear_destination_cache`

### Arguments

No arguments.

```c
void nd6_clear_destination_cache ( void )
```

Clear the destination cache.

This operation may be necessary for consistency in the light of changing
local addresses and/or use of the gateway hook.

**Native result:** `void`.

**Call shape [`nd6_clear_destination_cache`](../net.lm2#L20828):**

```lm2
net\lwip\nd6_clear_destination_cache()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nd6.c:1647](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1647) · [nd6.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L71)


<a id="method-capi_b1a9f029ea1ca89b"></a>
## `nd6_find_route`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination IPv6 address |

```c
struct netif * nd6_find_route ( const ip6_addr_t * ip6addr )
```

Find a router-announced route to the given destination. This route may be based on an on-link prefix or a default router.

If a suitable route is found, the returned netif is guaranteed to be in a
suitable state (up, link up) to be used for packet transmission.

**Result:** the netif to use for the destination, or NULL if none found

**Call shape [`nd6_find_route`](../net.lm2#L15423):**

```lm2
net\lwip\nd6_find_route(input_ip6addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:1772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1772) · [nd6.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L72)


<a id="method-capi_dfdea0c0b621b850"></a>
## `nd6_get_destination_mtu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination address |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which the packet will be sent |

```c
u16_t nd6_get_destination_mtu ( const ip6_addr_t * ip6addr , struct netif * netif )
```

Get the Path MTU for a destination.

**Result:** the Path MTU, if known, or the netif default MTU

**Call shape [`nd6_get_destination_mtu`](../net.lm2#L16779):**

```lm2
net\lwip\nd6_get_destination_mtu(input_ip6addr input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:2332](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2332) · [nd6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L74)


<a id="method-capi_7f5410867428691d"></a>
## `nd6_get_next_hop_addr_or_queue`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | The lwIP network interface on which the IP packet will be sent. |
| `q` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | The pbuf(s) containing the IP packet to be sent. |
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | The destination IPv6 address of the packet. |
| `hwaddrp` | `c.lmx_control_extra_lwip_readonly_u8_t_f2c9deb8cd` | On success, filled with a pointer to a HW address or NULL (meaning the packet has been queued). |

```c
err_t nd6_get_next_hop_addr_or_queue ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr , const u8_t * * hwaddrp )
```

A packet is to be transmitted to a specific IPv6 destination on a specific interface. Check if we can find the hardware address of the next hop to use for the packet. If so, give the hardware address to the caller, which should use it to send the packet right away. Otherwise, enqueue the packet for later transmission while looking up the hardware address, if possible.

As such, this function returns one of three different possible results:

- ERR_OK with a non-NULL 'hwaddrp': the caller should send the packet now.
- ERR_OK with a NULL 'hwaddrp': the packet has been enqueued for later.
- not ERR_OK: something went wrong; forward the error upward in the stack.

**Result:** - ERR_OK on success, ERR_RTE if no route was found for the packet,
or ERR_MEM if low memory conditions prohibit sending the packet at all.

**Call shape [`nd6_get_next_hop_addr_or_queue`](../net.lm2#L17917):**

```lm2
net\lwip\nd6_get_next_hop_addr_or_queue(input_netif input_q input_ip6addr input_hwaddrp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:2276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2276) · [nd6.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L73)


<a id="method-capi_c243659f5a6a242d"></a>
## `nd6_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the nd packet, p->payload pointing to the icmpv6 header |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif on which this packet was received |

```c
void nd6_input ( struct pbuf * p , struct netif * inp )
```

Process an incoming neighbor discovery message

**Native result:** `void`.

**Call shape [`nd6_input`](../net.lm2#L18789):**

```lm2
net\lwip\nd6_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L335) · [nd6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L70)


<a id="method-capi_c9410607e4a10e11"></a>
## `nd6_reachability_hint`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the destination address which is know to be reachable by an upper layer protocol (TCP) |

```c
void nd6_reachability_hint ( const ip6_addr_t * ip6addr )
```

Provide the Neighbor discovery process with a hint that a destination is reachable. Called by tcp_receive when ACKs are received or sent (as per RFC). This is useful to avoid sending NS messages every 30 seconds.

**Native result:** `void`.

**Call shape [`nd6_reachability_hint`](../net.lm2#L15434):**

```lm2
net\lwip\nd6_reachability_hint(input_ip6addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:2362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2362) · [nd6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L76)


<a id="method-capi_42ce915fb24ba7f1"></a>
## `nd6_restart_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void nd6_restart_netif ( struct netif * netif )
```

Netif was added, set up, or reconnected (link up)

**Native result:** `void`.

**Call shape [`nd6_restart_netif`](../net.lm2#L15884):**

```lm2
net\lwip\nd6_restart_netif(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [nd6.c:2480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2480) · [nd6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L82)


<a id="method-capi_db79dd845028272f"></a>
## `nd6_tmr`

### Arguments

No arguments.

```c
void nd6_tmr ( void )
```

Periodic timer for Neighbor discovery functions:

- Update neighbor reachability states
- Update destination cache entries age
- Update invalidation timers of default routers and on-link prefixes
- Update lifetimes of our addresses
- Perform duplicate address detection (DAD) for our addresses
- Send router solicitations

**Native result:** `void`.

**Call shape [`nd6_tmr`](../net.lm2#L20834):**

```lm2
net\lwip\nd6_tmr()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [nd6.c:977](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L977) · [nd6.h:69](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L69)


<a id="method-capi_7bd11d13b0541704"></a>
## `netbuf_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |
| `size` | `c.u16_t` | — |

```c
void * netbuf_alloc ( struct netbuf * buf , u16_t size )
```

**Native result:** `void *`.

**Call shape [`netbuf_alloc`](../net.lm2#L17354):**

```lm2
net\lwip\netbuf_alloc(input_buf input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L76)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eca6672811c8f4e1"></a>
## `netbuf_chain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `head` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |
| `tail` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |

```c
void netbuf_chain ( struct netbuf * head , struct netbuf * tail )
```

**Native result:** `void`.

**Call shape [`netbuf_chain`](../net.lm2#L15681):**

```lm2
net\lwip\netbuf_chain(input_head input_tail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_962fee5476d1c7ff"></a>
## `netbuf_data`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |
| `dataptr` | `@@` | — |
| `len` | `@c.u16_t` | — |

```c
err_t netbuf_data ( struct netbuf * buf , void * * dataptr , u16_t * len )
```

**Native result:** `err_t`.

**Call shape [`netbuf_data`](../net.lm2#L17368):**

```lm2
net\lwip\netbuf_data(input_buf input_dataptr input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6580e29311a747d"></a>
## `netbuf_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |

```c
void netbuf_delete ( struct netbuf * buf )
```

**Native result:** `void`.

**Call shape [`netbuf_delete`](../net.lm2#L15661):**

```lm2
net\lwip\netbuf_delete(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L75)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_075ad22dedd9fce6"></a>
## `netbuf_first`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |

```c
void netbuf_first ( struct netbuf * buf )
```

**Native result:** `void`.

**Call shape [`netbuf_first`](../net.lm2#L15666):**

```lm2
net\lwip\netbuf_first(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L85)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3d15ad666277e384"></a>
## `netbuf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |

```c
void netbuf_free ( struct netbuf * buf )
```

**Native result:** `void`.

**Call shape [`netbuf_free`](../net.lm2#L15671):**

```lm2
net\lwip\netbuf_free(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f21d2c06975cb73a"></a>
## `netbuf_new`

### Arguments

No arguments.

```c
struct netbuf * netbuf_new ( void )
```

Network buffer functions:

**Native result:** `struct netbuf *`.

**Call shape [`netbuf_new`](../net.lm2#L20622):**

```lm2
net\lwip\netbuf_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netbuf.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L73) · [netbuf.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L74)


<a id="method-capi_ec275e8d8faa3d80"></a>
## `netbuf_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |

```c
s8_t netbuf_next ( struct netbuf * buf )
```

**Native result:** `s8_t`.

**Call shape [`netbuf_next`](../net.lm2#L15653):**

```lm2
net\lwip\netbuf_next(input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f685b13f3d0e5a82"></a>
## `netbuf_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `size` | `c.u16_t` | — |

```c
err_t netbuf_ref ( struct netbuf * buf , const void * dataptr , u16_t size )
```

**Native result:** `err_t`.

**Call shape [`netbuf_ref`](../net.lm2#L17342):**

```lm2
net\lwip\netbuf_ref(input_buf input_dataptr input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netbuf.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6bee189543bb6e9f"></a>
## `netconn_accept`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `new_conn` | `c.lmx_control_extra_lwip_struct_netconn_2f1762334e` | — |

```c
err_t netconn_accept ( struct netconn * conn , struct netconn * * new_conn )
```

**Native result:** `err_t`.

**Call shape [`netconn_accept`](../net.lm2#L17430):**

```lm2
net\lwip\netconn_accept(input_conn input_new_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L331) · [api.h:333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L333)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7cf620e70e3c3413"></a>
## `netconn_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `port` | `c.u16_t` | — |

```c
err_t netconn_bind ( struct netconn * conn , const ip_addr_t * addr , u16_t port )
```

**Native result:** `err_t`.

**Call shape [`netconn_bind`](../net.lm2#L17490):**

```lm2
net\lwip\netconn_bind(input_conn input_addr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:323](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L323) · [api.h:326](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L326)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2557aa88f6fe24b4"></a>
## `netconn_bind_if`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `if_idx` | `c.u8_t` | — |

```c
err_t netconn_bind_if ( struct netconn * conn , u8_t if_idx )
```

**Native result:** `err_t`.

**Call shape [`netconn_bind_if`](../net.lm2#L17578):**

```lm2
net\lwip\netconn_bind_if(input_conn input_if_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:327](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L327)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a97db2c5dcda569d"></a>
## `netconn_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |

```c
err_t netconn_close ( struct netconn * conn )
```

**Native result:** `err_t`.

**Call shape [`netconn_close`](../net.lm2#L15691):**

```lm2
net\lwip\netconn_close(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:350](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L350)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_59adbfc8da68fca5"></a>
## `netconn_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `port` | `c.u16_t` | — |

```c
err_t netconn_connect ( struct netconn * conn , const ip_addr_t * addr , u16_t port )
```

**Native result:** `err_t`.

**Call shape [`netconn_connect`](../net.lm2#L17497):**

```lm2
net\lwip\netconn_connect(input_conn input_addr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:328](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L328)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_caf2e1fc791cd7dd"></a>
## `netconn_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |

```c
err_t netconn_delete ( struct netconn * conn )
```

**Native result:** `err_t`.

**Call shape [`netconn_delete`](../net.lm2#L15696):**

```lm2
net\lwip\netconn_delete(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L315)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b6977505c64c211c"></a>
## `netconn_disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |

```c
err_t netconn_disconnect ( struct netconn * conn )
```

**Native result:** `err_t`.

**Call shape [`netconn_disconnect`](../net.lm2#L15701):**

```lm2
net\lwip\netconn_disconnect(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:329](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L329)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_014e3fec705d434c"></a>
## `netconn_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |

```c
err_t netconn_err ( struct netconn * conn )
```

**Native result:** `err_t`.

**Call shape [`netconn_err`](../net.lm2#L15706):**

```lm2
net\lwip\netconn_err(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L369)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ec0679517a7e4df3"></a>
## `netconn_getaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `addr` | `@c.ip_addr_t` | — |
| `port` | `@c.u16_t` | — |
| `local` | `c.u8_t` | — |

```c
err_t netconn_getaddr ( struct netconn * conn , ip_addr_t * addr , u16_t * port , u8_t local )
```

Get the type of a netconn (as enum netconn_type).

**Native result:** `err_t`.

**Call shape [`netconn_getaddr`](../net.lm2#L17609):**

```lm2
net\lwip\netconn_getaddr(input_conn input_addr input_port input_local)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L316) · [api.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L319)


<a id="method-capi_339aae79c03bb8cd"></a>
## `netconn_gethostbyname`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `addr` | `@c.ip_addr_t` | — |

```c
err_t netconn_gethostbyname ( const char * name , ip_addr_t * addr )
```

**Native result:** `err_t`.

**Call shape [`netconn_gethostbyname`](../net.lm2#L16666):**

```lm2
net\lwip\netconn_gethostbyname(input_name input_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:364](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L364)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_eaa14f0b84bae02e"></a>
## `netconn_gethostbyname_addrtype`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `addr` | `@c.ip_addr_t` | — |
| `dns_addrtype` | `c.u8_t` | — |

```c
err_t netconn_gethostbyname_addrtype ( const char * name , ip_addr_t * addr , u8_t dns_addrtype )
```

**Native result:** `err_t`.

**Call shape [`netconn_gethostbyname_addrtype`](../net.lm2#L16696):**

```lm2
net\lwip\netconn_gethostbyname_addrtype(input_name input_addr input_dns_addrtype)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L361)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_077b6ee95632a86f"></a>
## `netconn_join_leave_group`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `multiaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `netif_addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `join_or_leave` | `c.lmx_control_extra_lwip_enum_netconn_igmp_f9ec4105d6` | — |

```c
err_t netconn_join_leave_group ( struct netconn * conn , const ip_addr_t * multiaddr , const ip_addr_t * netif_addr , enum netconn_igmp join_or_leave )
```

**Native result:** `err_t`.

**Call shape [`netconn_join_leave_group`](../net.lm2#L17460):**

```lm2
net\lwip\netconn_join_leave_group(input_conn input_multiaddr input_netif_addr input_join_or_leave)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:354](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L354)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5ff804526499c886"></a>
## `netconn_join_leave_group_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `multiaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `if_idx` | `c.u8_t` | — |
| `join_or_leave` | `c.lmx_control_extra_lwip_enum_netconn_igmp_f9ec4105d6` | — |

```c
err_t netconn_join_leave_group_netif ( struct netconn * conn , const ip_addr_t * multiaddr , u8_t if_idx , enum netconn_igmp join_or_leave )
```

**Native result:** `err_t`.

**Call shape [`netconn_join_leave_group_netif`](../net.lm2#L17543):**

```lm2
net\lwip\netconn_join_leave_group_netif(input_conn input_multiaddr input_if_idx input_join_or_leave)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:356](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L356)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e56c5cb0804e786a"></a>
## `netconn_listen_with_backlog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `backlog` | `c.u8_t` | — |

```c
err_t netconn_listen_with_backlog ( struct netconn * conn , u8_t backlog )
```

**Native result:** `err_t`.

**Call shape [`netconn_listen_with_backlog`](../net.lm2#L17567):**

```lm2
net\lwip\netconn_listen_with_backlog(input_conn input_backlog)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:330](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L330)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d4040f04438be836"></a>
## `netconn_new_with_proto_and_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `t` | `c.lmx_control_extra_lwip_enum_netconn_type_81c6f1a97c` | `netconn_type` |
| `proto` | `c.u8_t` | — |
| `callback` | `c.netconn_callback` | — |

```c
struct netconn * netconn_new_with_proto_and_callback ( enum netconn_type t , u8_t proto , netconn_callback callback )
```

**Native result:** `struct netconn *`.

**Call shape [`netconn_new_with_proto_and_callback`](../net.lm2#L16454):**

```lm2
net\lwip\netconn_new_with_proto_and_callback(input_t input_proto input_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L307) · [api.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L312)


<a id="method-capi_e4fcdbfbfd42f9ed"></a>
## `netconn_prepare_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |

```c
err_t netconn_prepare_delete ( struct netconn * conn )
```

**Native result:** `err_t`.

**Call shape [`netconn_prepare_delete`](../net.lm2#L15711):**

```lm2
net\lwip\netconn_prepare_delete(input_conn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:314](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L314)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d8c71afae4c71ef4"></a>
## `netconn_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `new_buf` | `c.lmx_control_extra_lwip_struct_netbuf_f26a702609` | — |

```c
err_t netconn_recv ( struct netconn * conn , struct netbuf * * new_buf )
```

**Native result:** `err_t`.

**Call shape [`netconn_recv`](../net.lm2#L17412):**

```lm2
net\lwip\netconn_recv(input_conn input_new_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L334)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4f6ff7b02de6fbe5"></a>
## `netconn_recv_tcp_pbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `new_buf` | `c.lmx_control_extra_lwip_struct_pbuf_998ee02286` | — |

```c
err_t netconn_recv_tcp_pbuf ( struct netconn * conn , struct pbuf * * new_buf )
```

**Native result:** `err_t`.

**Call shape [`netconn_recv_tcp_pbuf`](../net.lm2#L17555):**

```lm2
net\lwip\netconn_recv_tcp_pbuf(input_conn input_new_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L337)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_45187cd402e08852"></a>
## `netconn_recv_tcp_pbuf_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `new_buf` | `c.lmx_control_extra_lwip_struct_pbuf_998ee02286` | — |
| `apiflags` | `c.u8_t` | — |

```c
err_t netconn_recv_tcp_pbuf_flags ( struct netconn * conn , struct pbuf * * new_buf , u8_t apiflags )
```

**Native result:** `err_t`.

**Call shape [`netconn_recv_tcp_pbuf_flags`](../net.lm2#L17444):**

```lm2
net\lwip\netconn_recv_tcp_pbuf_flags(input_conn input_new_buf input_apiflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:338](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L338)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6728fa767630c70f"></a>
## `netconn_recv_udp_raw_netbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `new_buf` | `c.lmx_control_extra_lwip_struct_netbuf_f26a702609` | — |

```c
err_t netconn_recv_udp_raw_netbuf ( struct netconn * conn , struct netbuf * * new_buf )
```

**Native result:** `err_t`.

**Call shape [`netconn_recv_udp_raw_netbuf`](../net.lm2#L17418):**

```lm2
net\lwip\netconn_recv_udp_raw_netbuf(input_conn input_new_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L335)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_39fa1bc4a67904cf"></a>
## `netconn_recv_udp_raw_netbuf_flags`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `new_buf` | `c.lmx_control_extra_lwip_struct_netbuf_f26a702609` | — |
| `apiflags` | `c.u8_t` | — |

```c
err_t netconn_recv_udp_raw_netbuf_flags ( struct netconn * conn , struct netbuf * * new_buf , u8_t apiflags )
```

**Native result:** `err_t`.

**Call shape [`netconn_recv_udp_raw_netbuf_flags`](../net.lm2#L17382):**

```lm2
net\lwip\netconn_recv_udp_raw_netbuf_flags(input_conn input_new_buf input_apiflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:336](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L336)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_270de1054b4c21a2"></a>
## `netconn_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |

```c
err_t netconn_send ( struct netconn * conn , struct netbuf * buf )
```

**Native result:** `err_t`.

**Call shape [`netconn_send`](../net.lm2#L17509):**

```lm2
net\lwip\netconn_send(input_conn input_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L342)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a7ebeb83699684f2"></a>
## `netconn_sendto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `buf` | `c.lmx_control_extra_lwip_struct_netbuf_6c32b79baf` | — |
| `addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `port` | `c.u16_t` | — |

```c
err_t netconn_sendto ( struct netconn * conn , struct netbuf * buf , const ip_addr_t * addr , u16_t port )
```

**Native result:** `err_t`.

**Call shape [`netconn_sendto`](../net.lm2#L17476):**

```lm2
net\lwip\netconn_sendto(input_conn input_buf input_addr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:340](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L340)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c40cf28fc55ce46a"></a>
## `netconn_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `shut_rx` | `c.u8_t` | — |
| `shut_tx` | `c.u8_t` | — |

```c
err_t netconn_shutdown ( struct netconn * conn , u8_t shut_rx , u8_t shut_tx )
```

**Native result:** `err_t`.

**Call shape [`netconn_shutdown`](../net.lm2#L17592):**

```lm2
net\lwip\netconn_shutdown(input_conn input_shut_rx input_shut_tx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:351](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L351)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41efdedaa1c19776"></a>
## `netconn_tcp_recvd`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `len` | `size_t` | — |

```c
err_t netconn_tcp_recvd ( struct netconn * conn , size_t len )
```

**Native result:** `err_t`.

**Call shape [`netconn_tcp_recvd`](../net.lm2#L17621):**

```lm2
net\lwip\netconn_tcp_recvd(input_conn input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:339](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L339)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_17a2a5153f434b06"></a>
## `netconn_thread_cleanup`

### Arguments

No arguments.

```c
void netconn_thread_cleanup ( void )
```

**Native result:** `void`.

**Call shape [`netconn_thread_cleanup`](../net.lm2#L20839):**

```lm2
net\lwip\netconn_thread_cleanup()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [api.h:422](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L422)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_153192d86c52bb8e"></a>
## `netconn_thread_init`

### Arguments

No arguments.

```c
void netconn_thread_init ( void )
```

**Native result:** `void`.

**Call shape [`netconn_thread_init`](../net.lm2#L20844):**

```lm2
net\lwip\netconn_thread_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [api.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L421)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d1460d09a8475405"></a>
## `netconn_write_partly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | — |
| `size` | `size_t` | — |
| `apiflags` | `c.u8_t` | — |
| `bytes_written` | `@size_t` | — |

```c
err_t netconn_write_partly ( struct netconn * conn , const void * dataptr , size_t size , u8_t apiflags , size_t * bytes_written )
```

**Native result:** `err_t`.

**Call shape [`netconn_write_partly`](../net.lm2#L17527):**

```lm2
net\lwip\netconn_write_partly(input_conn input_dataptr input_size input_apiflags input_bytes_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:343](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L343)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7677eb51815eb520"></a>
## `netconn_write_vectors_partly`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `conn` | `c.lmx_control_extra_lwip_struct_netconn_480f9c6b6d` | — |
| `vectors` | `c.lmx_control_extra_lwip_struct_netvector_38c30637f6` | — |
| `vectorcnt` | `c.u16_t` | — |
| `apiflags` | `c.u8_t` | — |
| `bytes_written` | `@size_t` | — |

```c
err_t netconn_write_vectors_partly ( struct netconn * conn , struct netvector * vectors , u16_t vectorcnt , u8_t apiflags , size_t * bytes_written )
```

**Native result:** `err_t`.

**Call shape [`netconn_write_vectors_partly`](../net.lm2#L17400):**

```lm2
net\lwip\netconn_write_vectors_partly(input_conn input_vectors input_vectorcnt input_apiflags input_bytes_written)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [api.h:345](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L345)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_35529b994836cf07"></a>
## `netif_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `netmask` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `gw` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `state` | `@` | — |
| `init` | `c.netif_init_fn` | — |
| `input` | `c.netif_input_fn` | — |

```c
struct netif * netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )
```

**Native result:** `struct netif *`.

**Call shape [`netif_add`](../net.lm2#L17664):**

```lm2
net\lwip\netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:434](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L434)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a204c6682593bc24"></a>
## `netif_add_ext_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `callback` | `@c.netif_ext_callback_t` | pointer to listener structure |
| `fn` | `c.netif_ext_callback_fn` | callback function |

```c
void netif_add_ext_callback ( netif_ext_callback_t * callback , netif_ext_callback_fn fn )
```

**Native result:** `void`.

**Call shape [`netif_add_ext_callback`](../net.lm2#L20472):**

```lm2
net\lwip\netif_add_ext_callback(input_callback input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1790](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1790) · [netif.h:679](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L679)


<a id="method-capi_158dcf23e8be74fe"></a>
## `netif_add_ip6_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | netif to add the address on |
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | address to add |
| `chosen_idx` | `@c.s8_t` | if != NULL, the chosen IPv6 address index will be stored here |

```c
err_t netif_add_ip6_address ( struct netif * netif , const ip6_addr_t * ip6addr , s8_t * chosen_idx )
```

**Native result:** `err_t`.

**Call shape [`netif_add_ip6_address`](../net.lm2#L17872):**

```lm2
net\lwip\netif_add_ip6_address(input_netif input_ip6addr input_chosen_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1610) · [netif.h:542](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L542)


<a id="method-capi_8f38614b7a99fd66"></a>
## `netif_add_noaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `state` | `@` | — |
| `init` | `c.netif_init_fn` | — |
| `input` | `c.netif_input_fn` | — |

```c
struct netif * netif_add_noaddr ( struct netif * netif , void * state , netif_init_fn init , netif_input_fn input )
```

**Native result:** `struct netif *`.

**Call shape [`netif_add_noaddr`](../net.lm2#L18240):**

```lm2
net\lwip\netif_add_noaddr(input_netif input_state input_init input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:431](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L431)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03593eb47009e65d"></a>
## `netif_alloc_client_data_id`

### Arguments

No arguments.

```c
u8_t netif_alloc_client_data_id ( void )
```

**Native result:** `u8_t`.

**Call shape [`netif_alloc_client_data_id`](../net.lm2#L20694):**

```lm2
net\lwip\netif_alloc_client_data_id()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netif.h:231](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L231)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9d7272d93c0cf265"></a>
## `netif_create_ip6_linklocal_address`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif to create the address on |
| `from_mac_48bit` | `c.u8_t` | if != 0, assume hwadr is a 48-bit MAC address (std conversion) if == 0, use hwaddr directly as interface ID |

```c
void netif_create_ip6_linklocal_address ( struct netif * netif , u8_t from_mac_48bit )
```

**Native result:** `void`.

**Call shape [`netif_create_ip6_linklocal_address`](../net.lm2#L18210):**

```lm2
net\lwip\netif_create_ip6_linklocal_address(input_netif input_from_mac_48bit)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1544](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1544) · [netif.h:541](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L541)


<a id="method-capi_f4b723c11549279b"></a>
## `netif_find`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | the name of the netif (like netif->name) plus concatenated number in ascii representation (e.g. 'en0') |

```c
struct netif * netif_find ( const char * name )
```

Returns a network interface given its name. The name is of the form "et0", where the first two letters are the "name" field in the netif structure, and the digit is in the num field in the same structure.

**Native result:** `struct netif *`.

**Call shape [`netif_find`](../net.lm2#L15310):**

```lm2
net\lwip\netif_find(input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1749](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1749) · [netif.h:444](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L444) · [netif.h:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L448)


<a id="method-capi_a0295b7154379415"></a>
## `netif_get_by_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idx` | `c.u8_t` | index of netif to find |

```c
struct netif * netif_get_by_index ( u8_t idx )
```

**Native result:** `struct netif *`.

**Call shape [`netif_get_by_index`](../net.lm2#L16306):**

```lm2
net\lwip\netif_get_by_index(input_idx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1725](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1725) · [netif.h:575](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L575)


<a id="method-capi_7b60527f0073ecca"></a>
## `netif_get_ip6_addr_match`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif to check |
| `ip6addr` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the IPv6 address to find |

```c
s8_t netif_get_ip6_addr_match ( struct netif * netif , const ip6_addr_t * ip6addr )
```

Checks if a specific local address is present on the netif and returns its index. Depending on its state, it may or may not be assigned to the interface (as per RFC terminology).

The given address may or may not be zoned (i.e., have a zone index other
than IP6_NO_ZONE). If the address is zoned, it must have the correct zone
for the given netif, or no match will be found.

**Result:** >= 0: address found, this is its index
-1: address not found on this netif

**Call shape [`netif_get_ip6_addr_match`](../net.lm2#L17847):**

```lm2
net\lwip\netif_get_ip6_addr_match(input_netif input_ip6addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1505) · [netif.h:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L540)


<a id="method-capi_feefafc097b56ff4"></a>
## `netif_get_loopif`

### Arguments

No arguments.

```c
struct netif * netif_get_loopif ( void )
```

**Native result:** `struct netif *`.

**Call shape [`netif_get_loopif`](../net.lm2#L20630):**

```lm2
net\lwip\netif_get_loopif()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netif.h:690](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L690)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4c979b25e57cf4bb"></a>
## `netif_index_to_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `idx` | `c.u8_t` | the interface index of the netif |
| `name` | `@char` | char buffer of at least NETIF_NAMESIZE bytes |

```c
char * netif_index_to_name ( u8_t idx , char * name )
```

**Native result:** `char *`.

**Call shape [`netif_index_to_name`](../net.lm2#L20048):**

```lm2
net\lwip\netif_index_to_name(input_idx input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1703](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1703) · [netif.h:574](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L574)


<a id="method-capi_5d18722e49727f89"></a>
## `netif_init`

### Arguments

No arguments.

```c
void netif_init ( void )
```

**Native result:** `void`.

**Call shape [`netif_init`](../net.lm2#L20849):**

```lm2
net\lwip\netif_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netif.h:429](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L429)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_abd89e473fe62380"></a>
## `netif_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t netif_input ( struct pbuf * p , struct netif * inp )
```

**Native result:** `err_t`.

**Call shape [`netif_input`](../net.lm2#L18751):**

```lm2
net\lwip\netif_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:529](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L529)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c8642f30d3661118"></a>
## `netif_invoke_ext_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | netif that is affected by change |
| `reason` | `c.netif_nsc_reason_t` | change reason |
| `args` | `c.lmx_control_extra_lwip_readonly_netif_ext_callback_args_t_7e2e536255` | depends on reason, see reason description |

```c
void netif_invoke_ext_callback ( struct netif * netif , netif_nsc_reason_t reason , const netif_ext_callback_args_t * args )
```

Invoke extended netif status event

**Native result:** `void`.

**Call shape [`netif_invoke_ext_callback`](../net.lm2#L18092):**

```lm2
net\lwip\netif_invoke_ext_callback(input_netif input_reason input_args)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1840](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1840) · [netif.h:681](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L681)


<a id="method-capi_83bfd2befb82d702"></a>
## `netif_ip6_addr_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `addr_idx` | `c.s8_t` | index of the IPv6 address |
| `addr6` | `c.lmx_control_extra_lwip_readonly_ip6_addr_t_4353e9f008` | the new IPv6 address |

```c
void netif_ip6_addr_set ( struct netif * netif , s8_t addr_idx , const ip6_addr_t * addr6 )
```

**Native result:** `void`.

note: call netif_ip6_addr_set_state() to set the address valid/temptative

**Call shape [`netif_ip6_addr_set`](../net.lm2#L18151):**

```lm2
net\lwip\netif_ip6_addr_set(input_netif input_addr_idx input_addr6)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1359](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1359) · [netif.h:534](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L534) · [netif.h:536](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L536)


<a id="method-capi_f165209ce296f021"></a>
## `netif_ip6_addr_set_parts`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `addr_idx` | `c.s8_t` | index of the IPv6 address |
| `i0` | `c.u32_t` | word0 of the new IPv6 address |
| `i1` | `c.u32_t` | word1 of the new IPv6 address |
| `i2` | `c.u32_t` | word2 of the new IPv6 address |
| `i3` | `c.u32_t` | word3 of the new IPv6 address |

```c
void netif_ip6_addr_set_parts ( struct netif * netif , s8_t addr_idx , u32_t i0 , u32_t i1 , u32_t i2 , u32_t i3 )
```

Change an IPv6 address of a network interface (internal version taking 4 * u32_t)

**Native result:** `void`.

**Call shape [`netif_ip6_addr_set_parts`](../net.lm2#L18171):**

```lm2
net\lwip\netif_ip6_addr_set_parts(input_netif input_addr_idx input_i0 input_i1 input_i2 input_i3)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1381](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1381) · [netif.h:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L537)


<a id="method-capi_8a800cd23640b783"></a>
## `netif_ip6_addr_set_state`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `addr_idx` | `c.s8_t` | index of the IPv6 address |
| `state` | `c.u8_t` | the new IPv6 address state |

```c
void netif_ip6_addr_set_state ( struct netif * netif , s8_t addr_idx , u8_t state )
```

**Native result:** `void`.

**Call shape [`netif_ip6_addr_set_state`](../net.lm2#L18198):**

```lm2
net\lwip\netif_ip6_addr_set_state(input_netif input_addr_idx input_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1438](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1438) · [netif.h:539](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L539)


<a id="method-capi_ffc15dab90e065ea"></a>
## `netif_loop_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the lwip network interface structure |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the (IP) packet to 'send' |

```c
err_t netif_loop_output ( struct netif * netif , struct pbuf * p )
```

**Result:** ERR_OK if the packet has been sent
ERR_MEM if the pbuf used to copy the packet couldn't be allocated

**Call shape [`netif_loop_output`](../net.lm2#L18060):**

```lm2
net\lwip\netif_loop_output(input_netif input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1107) · [netif.h:522](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L522)


<a id="method-capi_1d0923af3de69e40"></a>
## `netif_name_to_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | the name of the netif |

```c
u8_t netif_name_to_index ( const char * name )
```

**Native result:** `u8_t`.

**Call shape [`netif_name_to_index`](../net.lm2#L15319):**

```lm2
net\lwip\netif_name_to_index(input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1685](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1685) · [netif.h:573](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L573)


<a id="method-capi_f575f96bfec1aa93"></a>
## `netif_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void netif_poll ( struct netif * netif )
```

Call netif_poll() in the main loop of your application. This is to prevent reentering non-reentrant functions like tcp_input(). Packets passed to netif_loop_output() are put on a list that is passed to netif->input() by netif_poll().

**Native result:** `void`.

**Call shape [`netif_poll`](../net.lm2#L15892):**

```lm2
net\lwip\netif_poll(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1247](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1247) · [netif.h:523](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L523)


<a id="method-capi_522e0a31b7c9120b"></a>
## `netif_poll_all`

### Arguments

No arguments.

```c
void netif_poll_all ( void )
```

Calls netif_poll() for every netif on the netif_list.

**Native result:** `void`.

**Call shape [`netif_poll_all`](../net.lm2#L20855):**

```lm2
net\lwip\netif_poll_all()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [netif.c:1320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1320) · [netif.h:525](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L525)


<a id="method-capi_04871a337bcf44d4"></a>
## `netif_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to remove |

```c
void netif_remove ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`netif_remove`](../net.lm2#L15897):**

```lm2
net\lwip\netif_remove(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:759](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L759) · [netif.h:442](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L442)


<a id="method-capi_e8d72d0d47d1d530"></a>
## `netif_remove_ext_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `callback` | `@c.netif_ext_callback_t` | pointer to listener structure |

```c
void netif_remove_ext_callback ( netif_ext_callback_t * callback )
```

**Native result:** `void`.

**Call shape [`netif_remove_ext_callback`](../net.lm2#L20949):**

```lm2
net\lwip\netif_remove_ext_callback(input_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:1808](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1808) · [netif.h:680](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L680)


<a id="method-capi_f65d1973a0cb9b82"></a>
## `netif_set_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the new IP address |
| `netmask` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the new netmask |
| `gw` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the new default gateway |

```c
void netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )
```

**Native result:** `void`.

**Call shape [`netif_set_addr`](../net.lm2#L17788):**

```lm2
net\lwip\netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:670](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L670) · [netif.h:437](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L437)


<a id="method-capi_b269b28cb5e4ff12"></a>
## `netif_set_default`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the default network interface |

```c
void netif_set_default ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`netif_set_default`](../net.lm2#L15902):**

```lm2
net\lwip\netif_set_default(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:843](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L843) · [netif.h:450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L450)


<a id="method-capi_16635fd59f351bde"></a>
## `netif_set_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void netif_set_down ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`netif_set_down`](../net.lm2#L15907):**

```lm2
net\lwip\netif_set_down(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:475](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L475)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0cebaa745abd6dc5"></a>
## `netif_set_gw`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `gw` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the new default gateway |

```c
void netif_set_gw ( struct netif * netif , const ip4_addr_t * gw )
```

**Native result:** `void`.

note: call netif_set_addr() if you also want to change ip address and netmask

**Call shape [`netif_set_gw`](../net.lm2#L17972):**

```lm2
net\lwip\netif_set_gw(input_netif input_gw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L634) · [netif.h:455](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L455)


<a id="method-capi_9269998fdd5a4e05"></a>
## `netif_set_ipaddr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the new IP address |

```c
void netif_set_ipaddr ( struct netif * netif , const ip4_addr_t * ipaddr )
```

**Native result:** `void`.

note: call netif_set_addr() if you also want to change netmask and
default gateway

**Call shape [`netif_set_ipaddr`](../net.lm2#L18014):**

```lm2
net\lwip\netif_set_ipaddr(input_netif input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:512](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L512) · [netif.h:453](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L453)


<a id="method-capi_fe218f40c8657c6c"></a>
## `netif_set_link_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `link_callback` | `c.netif_status_callback_fn` | — |

```c
void netif_set_link_callback ( struct netif * netif , netif_status_callback_fn link_callback )
```

Ask if a link is up

**Native result:** `void`.

**Call shape [`netif_set_link_callback`](../net.lm2#L18104):**

```lm2
net\lwip\netif_set_link_callback(input_netif input_link_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L490) · [netif.h:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L494)


<a id="method-capi_4a43a6c6f8c6acc2"></a>
## `netif_set_link_down`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void netif_set_link_down ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`netif_set_link_down`](../net.lm2#L15912):**

```lm2
net\lwip\netif_set_link_down(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L489)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_00d2eb4c22c1f45a"></a>
## `netif_set_link_up`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void netif_set_link_up ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`netif_set_link_up`](../net.lm2#L15917):**

```lm2
net\lwip\netif_set_link_up(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L488)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44ce142747b79a91"></a>
## `netif_set_netmask`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the network interface to change |
| `netmask` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | the new netmask |

```c
void netif_set_netmask ( struct netif * netif , const ip4_addr_t * netmask )
```

**Native result:** `void`.

note: call netif_set_addr() if you also want to change ip address and
default gateway

**Call shape [`netif_set_netmask`](../net.lm2#L18024):**

```lm2
net\lwip\netif_set_netmask(input_netif input_netmask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L572) · [netif.h:454](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L454)


<a id="method-capi_7673b90c0527cf01"></a>
## `netif_set_remove_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `remove_callback` | `c.netif_status_callback_fn` | — |

```c
void netif_set_remove_callback ( struct netif * netif , netif_status_callback_fn remove_callback )
```

**Native result:** `void`.

**Call shape [`netif_set_remove_callback`](../net.lm2#L18114):**

```lm2
net\lwip\netif_set_remove_callback(input_netif input_remove_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:485](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L485)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83f5b2991594798d"></a>
## `netif_set_status_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `status_callback` | `c.netif_status_callback_fn` | — |

```c
void netif_set_status_callback ( struct netif * netif , netif_status_callback_fn status_callback )
```

**Native result:** `void`.

**Call shape [`netif_set_status_callback`](../net.lm2#L18124):**

```lm2
net\lwip\netif_set_status_callback(input_netif input_status_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L476) · [netif.h:482](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L482)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_21727c4f53e30489"></a>
## `netif_set_up`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
void netif_set_up ( struct netif * netif )
```

**Native result:** `void`.

**Call shape [`netif_set_up`](../net.lm2#L15922):**

```lm2
net\lwip\netif_set_up(input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netif.h:474](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L474)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_df342eb4b91db5a3"></a>
## `netifapi_arp_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `ethaddr` | `c.lmx_control_extra_lwip_struct_eth_addr_6a92fe8942` | — |
| `type` | `c.lmx_control_extra_lwip_enum_netifapi_arp_entry_61c46e3ea9` | — |

```c
err_t netifapi_arp_add ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr , enum netifapi_arp_entry type )
```

**Native result:** `err_t`.

**Call shape [`netifapi_arp_add`](../net.lm2#L16749):**

```lm2
net\lwip\netifapi_arp_add(input_ipaddr input_ethaddr input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L65) · [netifapi.h:66](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L66)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c1812061a00274e2"></a>
## `netifapi_arp_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `type` | `c.lmx_control_extra_lwip_enum_netifapi_arp_entry_61c46e3ea9` | — |

```c
err_t netifapi_arp_remove ( const ip4_addr_t * ipaddr , enum netifapi_arp_entry type )
```

**Native result:** `err_t`.

**Call shape [`netifapi_arp_remove`](../net.lm2#L16735):**

```lm2
net\lwip\netifapi_arp_remove(input_ipaddr input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L67) · [netifapi.h:68](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L68)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_edd96b6887cb2dd3"></a>
## `netifapi_netif_add`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `netmask` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `gw` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `state` | `@` | — |
| `init` | `c.netif_init_fn` | — |
| `input` | `c.netif_input_fn` | — |

```c
err_t netifapi_netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )
```

**Native result:** `err_t`.

**Call shape [`netifapi_netif_add`](../net.lm2#L17643):**

```lm2
net\lwip\netifapi_netif_add(input_netif input_ipaddr input_netmask input_gw input_state input_init input_input)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L71)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_613a2e0e994f9dfb"></a>
## `netifapi_netif_common`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `voidfunc` | `c.netifapi_void_fn` | — |
| `errtfunc` | `c.netifapi_errt_fn` | — |

```c
err_t netifapi_netif_common ( struct netif * netif , netifapi_void_fn voidfunc , netifapi_errt_fn errtfunc )
```

**Native result:** `err_t`.

**Call shape [`netifapi_netif_common`](../net.lm2#L18138):**

```lm2
net\lwip\netifapi_netif_common(input_netif input_voidfunc input_errtfunc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_cd9b1fd312e9f766"></a>
## `netifapi_netif_index_to_name`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `index` | `c.u8_t` | — |
| `name` | `@char` | — |

```c
err_t netifapi_netif_index_to_name ( u8_t index , char * name )
```

**Native result:** `err_t`.

**Call shape [`netifapi_netif_index_to_name`](../net.lm2#L20059):**

```lm2
net\lwip\netifapi_netif_index_to_name(input_index input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L87) · [netifapi.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L88)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d0a145bd2ffb61d9"></a>
## `netifapi_netif_name_to_index`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |
| `index` | `@c.u8_t` | — |

```c
err_t netifapi_netif_name_to_index ( const char * name , u8_t * index )
```

**Native result:** `err_t`.

**Call shape [`netifapi_netif_name_to_index`](../net.lm2#L16708):**

```lm2
net\lwip\netifapi_netif_name_to_index(input_name input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L85) · [netifapi.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L86)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_08a0c12a16e9916c"></a>
## `netifapi_netif_set_addr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `netmask` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |
| `gw` | `c.lmx_control_extra_lwip_readonly_ip4_addr_t_69fd07d6ba` | — |

```c
err_t netifapi_netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )
```

**Native result:** `err_t`.

**Call shape [`netifapi_netif_set_addr`](../net.lm2#L17774):**

```lm2
net\lwip\netifapi_netif_set_addr(input_netif input_ipaddr input_netmask input_gw)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [netifapi.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L78)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3673f12eb7816299"></a>
## `pbuf_add_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to change the header size. |
| `header_size_increment` | `size_t` | Number of bytes to increment header size which increases the size of the pbuf. New space is on the front. If header_size_increment is 0, this function does nothing and returns successful.  PBUF_ROM and PBUF_REF type buffers cannot have their sizes increased, so the call will fail. A check is made that the increase in header size does not move the payload pointer in front of the start of the buffer. |

```c
u8_t pbuf_add_header ( struct pbuf * p , size_t header_size_increment )
```

Adjusts the payload pointer to reveal headers in the payload.

Adjusts the ->payload pointer so that space for a header
appears in the pbuf payload.

The ->payload, ->tot_len and ->len fields are adjusted.

**Result:** non-zero on failure, zero on success.

**Call shape [`pbuf_add_header`](../net.lm2#L19096):**

```lm2
net\lwip\pbuf_add_header(input_p input_header_size_increment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:535](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L535) · [pbuf.h:288](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L288)


<a id="method-capi_f8a1dfc1fd2cd4bb"></a>
## `pbuf_add_header_force`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `header_size_increment` | `size_t` | — |

```c
u8_t pbuf_add_header_force ( struct pbuf * p , size_t header_size_increment )
```

Same as `pbuf_add_header` but does not check if 'header_size > 0' is allowed. This is used internally only, to allow PBUF_REF for RX.

**Native result:** `u8_t`.

**Call shape [`pbuf_add_header_force`](../net.lm2#L19104):**

```lm2
net\lwip\pbuf_add_header_force(input_p input_header_size_increment)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:561](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L561) · [pbuf.h:289](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L289)


<a id="method-capi_d27c9a6134b27af4"></a>
## `pbuf_alloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `c.pbuf_layer` | header size |
| `length` | `c.u16_t` | size of the pbuf's payload |
| `type` | `c.pbuf_type` | this parameter decides how and where the pbuf should be allocated as follows:  - PBUF_RAM: buffer memory for pbuf is allocated as one large chunk. This includes protocol headers as well. - PBUF_ROM: no buffer memory is allocated for the pbuf, even for protocol headers. Additional headers must be prepended by allocating another pbuf and chain in to the front of the ROM pbuf. It is assumed that the memory used is really similar to ROM in that it is immutable and will not be changed. Memory which is dynamic should generally not be attached to PBUF_ROM pbufs. Use PBUF_REF instead. - PBUF_REF: no buffer memory is allocated for the pbuf, even for protocol headers. It is assumed that the pbuf is only being used in a single thread. If the pbuf gets queued, then pbuf_take should be called to copy the buffer. - PBUF_POOL: the pbuf is allocated as a pbuf chain, with pbufs from the pbuf pool that is allocated during pbuf_init(). |

```c
struct pbuf * pbuf_alloc ( pbuf_layer l , u16_t length , pbuf_type type )
```

Initializes the pbuf module. This call is empty for now, but may not be in future.

**Result:** the allocated pbuf. If multiple pbufs where allocated, this
is the first pbuf of a pbuf chain.

**Call shape [`pbuf_alloc`](../net.lm2#L19780):**

```lm2
net\lwip\pbuf_alloc(input_l input_length input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:193](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L193) · [pbuf.h:272](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L272) · [pbuf.h:275](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L275)


<a id="method-capi_f608665e3e9667c2"></a>
## `pbuf_alloc_reference`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `payload` | `@` | referenced payload |
| `length` | `c.u16_t` | size of the pbuf's payload |
| `type` | `c.pbuf_type` | this parameter decides how and where the pbuf should be allocated as follows:  - PBUF_ROM: It is assumed that the memory used is really similar to ROM in that it is immutable and will not be changed. Memory which is dynamic should generally not be attached to PBUF_ROM pbufs. Use PBUF_REF instead. - PBUF_REF: It is assumed that the pbuf is only being used in a single thread. If the pbuf gets queued, then pbuf_take should be called to copy the buffer. |

```c
struct pbuf * pbuf_alloc_reference ( void * payload , u16_t length , pbuf_type type )
```

**Result:** the allocated pbuf.

**Call shape [`pbuf_alloc_reference`](../net.lm2#L20428):**

```lm2
net\lwip\pbuf_alloc_reference(input_payload input_length input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L304) · [pbuf.h:276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L276)


<a id="method-capi_57e08556a47fae8e"></a>
## `pbuf_alloced_custom`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `c.pbuf_layer` | header size |
| `length` | `c.u16_t` | size of the pbuf's payload |
| `type` | `c.pbuf_type` | type of the pbuf (only used to treat the pbuf accordingly, as this function allocates no memory) |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_custom_baaa6968bb` | pointer to the custom pbuf to initialize (already allocated) |
| `payload_mem` | `@` | pointer to the buffer that is used for payload and headers, must be at least big enough to hold 'length' plus the header size, may be NULL if set later. ATTENTION: The caller is responsible for correct alignment of this buffer!! |
| `payload_mem_len` | `c.u16_t` | the size of the 'payload_mem' buffer, must be at least big enough to hold 'length' plus the header size |

```c
struct pbuf * pbuf_alloced_custom ( pbuf_layer l , u16_t length , pbuf_type type , struct pbuf_custom * p , void * payload_mem , u16_t payload_mem_len )
```

**Native result:** `struct pbuf *`.

**Call shape [`pbuf_alloced_custom`](../net.lm2#L19804):**

```lm2
net\lwip\pbuf_alloced_custom(input_l input_length input_type input_p input_payload_mem input_payload_mem_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:347](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L347) · [pbuf.h:278](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L278)


<a id="method-capi_9a0600b62305ce72"></a>
## `pbuf_cat`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `head` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `tail` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |

```c
void pbuf_cat ( struct pbuf * head , struct pbuf * tail )
```

**Native result:** `void`.

**Call shape [`pbuf_cat`](../net.lm2#L15958):**

```lm2
net\lwip\pbuf_cat(input_head input_tail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.h:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L295)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c6538354f7bb674f"></a>
## `pbuf_chain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `head` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | head pbuf (chain) |
| `tail` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | tail pbuf (chain) |

```c
void pbuf_chain ( struct pbuf * head , struct pbuf * tail )
```

**Native result:** `void`.

note: The pbufs MUST belong to the same packet.
note: MAY NOT be called on a packet queue.

The ->tot_len fields of all pbufs of the head chain are adjusted.
The ->next field of the last pbuf of the head chain is adjusted.
The ->ref field of the first pbuf of the tail chain is adjusted.

**Call shape [`pbuf_chain`](../net.lm2#L15964):**

```lm2
net\lwip\pbuf_chain(input_head input_tail)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:882](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L882) · [pbuf.h:296](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L296)


<a id="method-capi_5e9b6def63c2017b"></a>
## `pbuf_clen`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | first pbuf of chain |

```c
u16_t pbuf_clen ( const struct pbuf * p )
```

Count number of pbufs in a chain

**Result:** the number of pbufs in a chain

**Call shape [`pbuf_clen`](../net.lm2#L15517):**

```lm2
net\lwip\pbuf_clen(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:806](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L806) · [pbuf.h:294](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L294)


<a id="method-capi_f5eb6af44d0edd77"></a>
## `pbuf_clone`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `l` | `c.pbuf_layer` | pbuf_layer of the new pbuf |
| `type` | `c.pbuf_type` | this parameter decides how and where the pbuf should be allocated (@see pbuf_alloc()) |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the source pbuf |

```c
struct pbuf * pbuf_clone ( pbuf_layer l , pbuf_type type , struct pbuf * p )
```

**Result:** a new pbuf or NULL if allocation fails

**Call shape [`pbuf_clone`](../net.lm2#L19756):**

```lm2
net\lwip\pbuf_clone(input_l input_type input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1333) · [pbuf.h:306](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L306)


<a id="method-capi_2a5185e81d1af10d"></a>
## `pbuf_coalesce`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the source pbuf |
| `layer` | `c.pbuf_layer` | pbuf_layer of the new pbuf |

```c
struct pbuf * pbuf_coalesce ( struct pbuf * p , pbuf_layer layer )
```

**Result:** a new, single pbuf (p->next is NULL)
or the old pbuf if allocation fails

**Call shape [`pbuf_coalesce`](../net.lm2#L18821):**

```lm2
net\lwip\pbuf_coalesce(input_p input_layer)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1304) · [pbuf.h:305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L305)


<a id="method-capi_5a8e5eaaa2b90886"></a>
## `pbuf_copy`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_to` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf destination of the copy |
| `p_from` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf source of the copy |

```c
err_t pbuf_copy ( struct pbuf * p_to , const struct pbuf * p_from )
```

**Result:** ERR_OK if pbuf was copied
ERR_ARG if one of the pbufs is NULL or p_to is not big
enough to hold p_from
ERR_VAL if any of the pbufs are part of a queue

**Call shape [`pbuf_copy`](../net.lm2#L18437):**

```lm2
net\lwip\pbuf_copy(input_p_to input_p_from)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:947](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L947) · [pbuf.h:298](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L298)


<a id="method-capi_fc3d521819fc1b48"></a>
## `pbuf_copy_partial`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | the pbuf from which to copy data |
| `dataptr` | `@` | the application supplied buffer |
| `len` | `c.u16_t` | length of data to copy (dataptr must be big enough). No more than buf->tot_len will be copied, irrespective of len |
| `offset` | `c.u16_t` | offset into the packet buffer from where to begin copying len bytes |

```c
u16_t pbuf_copy_partial ( const struct pbuf * p , void * dataptr , u16_t len , u16_t offset )
```

**Result:** the number of bytes copied, or 0 on failure

**Call shape [`pbuf_copy_partial`](../net.lm2#L16926):**

```lm2
net\lwip\pbuf_copy_partial(input_p input_dataptr input_len input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1048](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1048) · [pbuf.h:300](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L300)


<a id="method-capi_853cd65c1eacffcb"></a>
## `pbuf_copy_partial_pbuf`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p_to` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf destination of the copy |
| `p_from` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf source of the copy |
| `copy_len` | `c.u16_t` | number of bytes to copy |
| `offset` | `c.u16_t` | offset in destination pbuf where to copy to |

```c
err_t pbuf_copy_partial_pbuf ( struct pbuf * p_to , const struct pbuf * p_from , u16_t copy_len , u16_t offset )
```

**Result:** ERR_OK if copy_len bytes were copied
ERR_ARG if one of the pbufs is NULL or p_from is shorter than copy_len
or p_to is not big enough to hold copy_len at offset
ERR_VAL if any of the pbufs are part of a queue

**Call shape [`pbuf_copy_partial_pbuf`](../net.lm2#L18305):**

```lm2
net\lwip\pbuf_copy_partial_pbuf(input_p_to input_p_from input_copy_len input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:971](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L971) · [pbuf.h:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L299)


<a id="method-capi_38cb854d2ed0a991"></a>
## `pbuf_dechain`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to dechain |

```c
struct pbuf * pbuf_dechain ( struct pbuf * p )
```

Dechains the first pbuf from its succeeding pbufs in the chain.

Makes p->tot_len field equal to p->len.

**Result:** remainder of the pbuf chain, or NULL if it was de-allocated.

note: May not be called on a packet queue.

**Call shape [`pbuf_dechain`](../net.lm2#L15999):**

```lm2
net\lwip\pbuf_dechain(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:908](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L908) · [pbuf.h:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L297)


<a id="method-capi_175eba5d46b20ad3"></a>
## `pbuf_fill_chksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the pbuf to copy data into |
| `start_offset` | `c.u16_t` | offset of p->payload where to copy the data to |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | data to copy into the pbuf |
| `len` | `c.u16_t` | length of data to copy into the pbuf |
| `chksum` | `@c.u16_t` | pointer to the checksum which is updated |

```c
err_t pbuf_fill_chksum ( struct pbuf * p , u16_t start_offset , const void * dataptr , u16_t len , u16_t * chksum )
```

Copies data into a single pbuf (*not* into a pbuf queue!) and updates the checksum while copying

**Result:** ERR_OK if successful, another error if the data does not fit
within the (first) pbuf (no pbuf queues!)

**Call shape [`pbuf_fill_chksum`](../net.lm2#L18894):**

```lm2
net\lwip\pbuf_fill_chksum(input_p input_start_offset input_dataptr input_len input_chksum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1361) · [pbuf.h:308](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L308)


<a id="method-capi_79485116dcb034a4"></a>
## `pbuf_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | The pbuf (chain) to be dereferenced. |

```c
u8_t pbuf_free ( struct pbuf * p )
```

examples:

Assuming existing chains a->b->c with the following reference
counts, calling pbuf_free(a) results in:

1->2->3 becomes ...1->3
3->3->3 becomes 2->3->3
1->1->2 becomes ......1
2->1->1 becomes 1->1->1
1->1->1 becomes .......

**Result:** the number of pbufs that were de-allocated
from the head of the chain.

note: the reference counter of a pbuf equals the number of pointers
that refer to the pbuf (or into the pbuf).

**Call shape [`pbuf_free`](../net.lm2#L16021):**

```lm2
net\lwip\pbuf_free(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:695](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L695) · [pbuf.h:293](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L293)


<a id="method-capi_4b79651837d41363"></a>
## `pbuf_free_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |

```c
err_t pbuf_free_callback ( struct pbuf * p )
```

free pbufs or heap memory from another context without blocking

**Native result:** `err_t`.

**Call shape [`pbuf_free_callback`](../net.lm2#L15974):**

```lm2
net\lwip\pbuf_free_callback(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L95) · [tcpip.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L96)


<a id="method-capi_fa7f683291442755"></a>
## `pbuf_free_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `q` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbufs to operate on |
| `size` | `c.u16_t` | The number of bytes to remove from the beginning of the pbuf list. While size >= p->len, pbufs are freed. ATTENTION: this is the opposite direction as `pbuf_header`, but takes an u16_t not s16_t! |

```c
struct pbuf * pbuf_free_header ( struct pbuf * q , u16_t size )
```

Similar to pbuf_header(-size) but de-refs header pbufs for (size >= p->len)

**Result:** the new head pbuf

**Call shape [`pbuf_free_header`](../net.lm2#L18874):**

```lm2
net\lwip\pbuf_free_header(input_q input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:666](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L666) · [pbuf.h:291](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L291)


<a id="method-capi_74e0b0da2544998e"></a>
## `pbuf_free_ooseq`

### Arguments

No arguments.

```c
void pbuf_free_ooseq ( void )
```

Attempt to reclaim some memory from queued out-of-sequence TCP segments if we run out of pool pbufs. It's better to give priority to new packets if we're running out.

This must be done in the correct thread context therefore this function
can only be used with NO_SYS=0 and through tcpip_callback.

**Native result:** `void`.

**Call shape [`pbuf_free_ooseq`](../net.lm2#L20862):**

```lm2
net\lwip\pbuf_free_ooseq()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [pbuf.c:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L116) · [pbuf.h:259](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L259)


<a id="method-capi_f63d56856f0c5228"></a>
## `pbuf_get_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf to parse |
| `offset` | `c.u16_t` | offset into p of the byte to return |

```c
u8_t pbuf_get_at ( const struct pbuf * p , u16_t offset )
```

**Result:** byte at an offset into p OR ZERO IF 'offset' >= p->tot_len

**Call shape [`pbuf_get_at`](../net.lm2#L16874):**

```lm2
net\lwip\pbuf_get_at(input_p input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1401](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1401) · [pbuf.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L315)


<a id="method-capi_7e6686b96054e8a3"></a>
## `pbuf_get_contiguous`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | the pbuf from which to copy data |
| `buffer` | `@` | the application supplied buffer. May be NULL if the caller does not want to copy. In this case, offset + len should be checked against p->tot_len, since there's no way for the caller to know why NULL is returned. |
| `bufsize` | `size_t` | size of the application supplied buffer (when buffer is != NULL) |
| `len` | `c.u16_t` | length of data to copy (p and buffer must be big enough) |
| `offset` | `c.u16_t` | offset into the packet buffer from where to begin copying len bytes |

```c
void * pbuf_get_contiguous ( const struct pbuf * p , void * buffer , size_t bufsize , u16_t len , u16_t offset )
```

**Result:** - pointer into pbuf payload if that is already contiguous (no copy needed)
- pointer to 'buffer' if data was not contiguous and had to be copied
- NULL on error

**Call shape [`pbuf_get_contiguous`](../net.lm2#L16908):**

```lm2
net\lwip\pbuf_get_contiguous(input_p input_buffer input_bufsize input_len input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1093](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1093) · [pbuf.h:301](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L301)


<a id="method-capi_893076b6f59346b4"></a>
## `pbuf_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to change the header size. |
| `header_size` | `c.s16_t` | Number of bytes to increment header size which increases the size of the pbuf. New space is on the front. (Using a negative value decreases the header size.) If header_size_increment is 0, this function does nothing and returns successful.  PBUF_ROM and PBUF_REF type buffers cannot have their sizes increased, so the call will fail. A check is made that the increase in header size does not move the payload pointer in front of the start of the buffer. |

```c
u8_t pbuf_header ( struct pbuf * p , s16_t header_size )
```

Adjusts the payload pointer to hide or reveal headers in the payload.

Adjusts the ->payload pointer so that space for a header
(dis)appears in the pbuf payload.

The ->payload, ->tot_len and ->len fields are adjusted.

**Result:** non-zero on failure, zero on success.

**Call shape [`pbuf_header`](../net.lm2#L18839):**

```lm2
net\lwip\pbuf_header(input_p input_header_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:630](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L630) · [pbuf.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L286)


<a id="method-capi_5c1d7fd536950af0"></a>
## `pbuf_header_force`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `header_size` | `c.s16_t` | — |

```c
u8_t pbuf_header_force ( struct pbuf * p , s16_t header_size )
```

Same as pbuf_header but does not check if 'header_size > 0' is allowed. This is used internally only, to allow PBUF_REF for RX.

**Native result:** `u8_t`.

**Call shape [`pbuf_header_force`](../net.lm2#L18847):**

```lm2
net\lwip\pbuf_header_force(input_p input_header_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:656](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L656) · [pbuf.h:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L287)


<a id="method-capi_1b399559c72437f7"></a>
## `pbuf_memcmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf to compare |
| `offset` | `c.u16_t` | offset into p at which to start comparing |
| `s2` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | buffer to compare |
| `n` | `c.u16_t` | length of buffer to compare |

```c
u16_t pbuf_memcmp ( const struct pbuf * p , u16_t offset , const void * s2 , u16_t n )
```

**Result:** zero if equal, nonzero otherwise
(0xffff if p is too short, diffoffset+1 otherwise)

**Call shape [`pbuf_memcmp`](../net.lm2#L16861):**

```lm2
net\lwip\pbuf_memcmp(input_p input_offset input_s2 input_n)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1462) · [pbuf.h:318](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L318)


<a id="method-capi_8966f2ef2ab887fb"></a>
## `pbuf_memfind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf to search, maximum length is 0xFFFE since 0xFFFF is used as return value 'not found' |
| `mem` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | search for the contents of this buffer |
| `mem_len` | `c.u16_t` | length of 'mem' |
| `start_offset` | `c.u16_t` | offset into p at which to start searching |

```c
u16_t pbuf_memfind ( const struct pbuf * p , const void * mem , u16_t mem_len , u16_t start_offset )
```

**Result:** 0xFFFF if substr was not found in p or the index where it was found

**Call shape [`pbuf_memfind`](../net.lm2#L16844):**

```lm2
net\lwip\pbuf_memfind(input_p input_mem input_mem_len input_start_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1503](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1503) · [pbuf.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L319)


<a id="method-capi_25cc017e790a1539"></a>
## `pbuf_put_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to fill |
| `offset` | `c.u16_t` | offset into p of the byte to write |
| `data` | `c.u8_t` | byte to write at an offset into p |

```c
void pbuf_put_at ( struct pbuf * p , u16_t offset , u8_t data )
```

**Native result:** `void`.

**Call shape [`pbuf_put_at`](../net.lm2#L18907):**

```lm2
net\lwip\pbuf_put_at(input_p input_offset input_data)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1441](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1441) · [pbuf.h:317](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L317)


<a id="method-capi_302077756eac27ea"></a>
## `pbuf_realloc`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to shrink. |
| `size` | `c.u16_t` | desired new length of pbuf chain  Depending on the desired length, the first few pbufs in a chain might be skipped and left unchanged. The new last pbuf in the chain will be resized, and any remaining pbufs will be freed. |

```c
void pbuf_realloc ( struct pbuf * p , u16_t size )
```

**Native result:** `void`.

note: If the pbuf is ROM/REF, only the ->tot_len and ->len fields are adjusted.
note: May not be called on a packet queue.

note: Despite its name, pbuf_realloc cannot grow the size of a pbuf (chain).

**Call shape [`pbuf_realloc`](../net.lm2#L18860):**

```lm2
net\lwip\pbuf_realloc(input_p input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:387](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L387) · [pbuf.h:282](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L282)


<a id="method-capi_478c20fa9a67a479"></a>
## `pbuf_ref`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to increase reference counter of |

```c
void pbuf_ref ( struct pbuf * p )
```

**Native result:** `void`.

**Call shape [`pbuf_ref`](../net.lm2#L16041):**

```lm2
net\lwip\pbuf_ref(input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:825](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L825) · [pbuf.h:292](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L292)


<a id="method-capi_3ad1a9c7b5b5781c"></a>
## `pbuf_remove_header`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to change the header size. |
| `header_size` | `size_t` | Number of bytes to decrement header size which decreases the size of the pbuf. If header_size_decrement is 0, this function does nothing and returns successful. |

```c
u8_t pbuf_remove_header ( struct pbuf * p , size_t header_size )
```

Adjusts the payload pointer to hide headers in the payload.

Adjusts the ->payload pointer so that space for a header
disappears in the pbuf payload.

The ->payload, ->tot_len and ->len fields are adjusted.

**Result:** non-zero on failure, zero on success.

**Call shape [`pbuf_remove_header`](../net.lm2#L19118):**

```lm2
net\lwip\pbuf_remove_header(input_p input_header_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:571](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L571) · [pbuf.h:290](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L290)


<a id="method-capi_79a5301de8ad5e33"></a>
## `pbuf_skip`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `in` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | input pbuf |
| `in_offset` | `c.u16_t` | offset to skip |
| `out_offset` | `@c.u16_t` | resulting offset in the returned pbuf |

```c
struct pbuf * pbuf_skip ( struct pbuf * in , u16_t in_offset , u16_t * out_offset )
```

**Result:** the pbuf in the queue where the offset is or NULL when the offset is too high

**Call shape [`pbuf_skip`](../net.lm2#L18922):**

```lm2
net\lwip\pbuf_skip(input_in input_in_offset input_out_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1208](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1208) · [pbuf.h:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L304)


<a id="method-capi_6b24b62f7330f10c"></a>
## `pbuf_split_64k`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the pbuf queue to be split |
| `rest` | `c.lmx_control_extra_lwip_struct_pbuf_998ee02286` | pointer to store the remainder (after the first 64K) |

```c
void pbuf_split_64k ( struct pbuf * p , struct pbuf * * rest )
```

This method modifies a 'pbuf chain', so that its total length is smaller than 64K. The remainder of the original pbuf chain is stored in *rest. This function never creates new pbufs, but splits an existing chain in two parts. The tot_len of the modified packet queue will likely be smaller than 64K. 'packet queues' are not supported by this function.

**Native result:** `void`.

**Call shape [`pbuf_split_64k`](../net.lm2#L18651):**

```lm2
net\lwip\pbuf_split_64k(input_p input_rest)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1141) · [pbuf.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L312)


<a id="method-capi_7f93c6095a920279"></a>
## `pbuf_strstr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf to search, maximum length is 0xFFFE since 0xFFFF is used as return value 'not found' |
| `substr` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | string to search for in p, maximum length is 0xFFFE |

```c
u16_t pbuf_strstr ( const struct pbuf * p , const char * substr )
```

Find occurrence of substr with length substr_len in pbuf p, start at offset start_offset WARNING: in contrast to strstr(), this one does not stop at the first \0 in the pbuf/source string!

**Result:** 0xFFFF if substr was not found in p or the index where it was found

**Call shape [`pbuf_strstr`](../net.lm2#L16826):**

```lm2
net\lwip\pbuf_strstr(input_p input_substr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1531](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1531) · [pbuf.h:320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L320)


<a id="method-capi_050ea0600c0429ae"></a>
## `pbuf_take`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to fill with data |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | application supplied data buffer |
| `len` | `c.u16_t` | length of the application supplied data buffer |

```c
err_t pbuf_take ( struct pbuf * buf , const void * dataptr , u16_t len )
```

**Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

**Call shape [`pbuf_take`](../net.lm2#L18606):**

```lm2
net\lwip\pbuf_take(input_buf input_dataptr input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1224) · [pbuf.h:302](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L302)


<a id="method-capi_a1c04e49e5046863"></a>
## `pbuf_take_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `buf` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to fill with data |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | application supplied data buffer |
| `len` | `c.u16_t` | length of the application supplied data buffer |
| `offset` | `c.u16_t` | offset in pbuf where to copy dataptr to |

```c
err_t pbuf_take_at ( struct pbuf * buf , const void * dataptr , u16_t len , u16_t offset )
```

**Result:** ERR_OK if successful, ERR_MEM if the pbuf is not big enough

**Call shape [`pbuf_take_at`](../net.lm2#L18711):**

```lm2
net\lwip\pbuf_take_at(input_buf input_dataptr input_len input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1268](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1268) · [pbuf.h:303](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L303)


<a id="method-capi_a245512420a255a9"></a>
## `pbuf_try_get_at`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_readonly_struct_pbuf_0959970c9b` | pbuf to parse |
| `offset` | `c.u16_t` | offset into p of the byte to return |

```c
int pbuf_try_get_at ( const struct pbuf * p , u16_t offset )
```

**Result:** byte at an offset into p [0..0xFF] OR negative if 'offset' >= p->tot_len

**Call shape [`pbuf_try_get_at`](../net.lm2#L16886):**

```lm2
net\lwip\pbuf_try_get_at(input_p input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [pbuf.c:1420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1420) · [pbuf.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L316)


<a id="method-capi_333f6362f10f1892"></a>
## `raw_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | RAW PCB to be bound with a local address ipaddr. |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | local IP address to bind with. Use IP4_ADDR_ANY to bind to all local interfaces. |

```c
err_t raw_bind ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )
```

**Result:** lwIP error code.
- ERR_OK. Successful. No error occurred.
- ERR_USE. The specified IP address is already bound to by
another RAW PCB.

see: raw_disconnect()

**Call shape [`raw_bind`](../net.lm2#L19178):**

```lm2
net\lwip\raw_bind(input_pcb input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:205](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L205) · [raw.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L107)


<a id="method-capi_829cc4a62fcccfc0"></a>
## `raw_bind_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | RAW PCB to be bound with netif. |
| `netif` | `c.lmx_control_extra_lwip_readonly_struct_netif_1ccb58d1c3` | netif to bind to. Can be NULL. |

```c
void raw_bind_netif ( struct raw_pcb * pcb , const struct netif * netif )
```

**Native result:** `void`.

see: raw_disconnect()

**Call shape [`raw_bind_netif`](../net.lm2#L19196):**

```lm2
net\lwip\raw_bind_netif(input_pcb input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:240](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L240) · [raw.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L108)


<a id="method-capi_c68516c9b2f83226"></a>
## `raw_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | RAW PCB to be connected with remote address ipaddr and port. |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | remote IP address to connect with. |

```c
err_t raw_connect ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )
```

**Result:** lwIP error code

see: raw_disconnect() and raw_sendto()

**Call shape [`raw_connect`](../net.lm2#L19185):**

```lm2
net\lwip\raw_connect(input_pcb input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L263) · [raw.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L109)


<a id="method-capi_36434f0a4e13a5ac"></a>
## `raw_disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | the raw pcb to disconnect. |

```c
void raw_disconnect ( struct raw_pcb * pcb )
```

**Native result:** `void`.

**Call shape [`raw_disconnect`](../net.lm2#L16050):**

```lm2
net\lwip\raw_disconnect(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L297) · [raw.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L110)


<a id="method-capi_201e99688949d848"></a>
## `raw_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proto` | `c.u8_t` | the protocol number of the IPs payload (e.g. IP_PROTO_ICMP) |

```c
struct raw_pcb * raw_new ( u8_t proto )
```

The following functions is the application layer interface to the RAW code.

**Native result:** `struct raw_pcb *`.

see: raw_remove()

**Call shape [`raw_new`](../net.lm2#L16335):**

```lm2
net\lwip\raw_new(input_proto)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:584](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L584) · [raw.h:102](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L102) · [raw.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L104)


<a id="method-capi_c8802426da16a2ec"></a>
## `raw_new_ip_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.u8_t` | IP address type, see `lwip_ip_addr_type` definitions. If you want to listen to IPv4 and IPv6 (dual-stack) packets, supply `IPADDR_TYPE_ANY` as argument and bind to `IP_ANY_TYPE`. |
| `proto` | `c.u8_t` | the protocol number (next header) of the IPv6 packet payload (e.g. IP6_NEXTH_ICMP6) |

```c
struct raw_pcb * raw_new_ip_type ( u8_t type , u8_t proto )
```

**Native result:** `struct raw_pcb *`.

see: raw_remove()

**Call shape [`raw_new_ip_type`](../net.lm2#L16347):**

```lm2
net\lwip\raw_new_ip_type(input_type input_proto)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:620](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L620) · [raw.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L105)


<a id="method-capi_da251f753a81227c"></a>
## `raw_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | — |
| `recv` | `c.raw_recv_fn` | — |
| `recv_arg` | `@` | — |

```c
void raw_recv ( struct raw_pcb * pcb , raw_recv_fn recv , void * recv_arg )
```

**Native result:** `void`.

**Call shape [`raw_recv`](../net.lm2#L19221):**

```lm2
net\lwip\raw_recv(input_pcb input_recv input_recv_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L116)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_03ae4eee847a96b2"></a>
## `raw_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | RAW PCB to be removed. The PCB is removed from the list of RAW PCB's and the data structure is freed from memory. |

```c
void raw_remove ( struct raw_pcb * pcb )
```

**Native result:** `void`.

see: raw_new()

**Call shape [`raw_remove`](../net.lm2#L16056):**

```lm2
net\lwip\raw_remove(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L552) · [raw.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L106)


<a id="method-capi_e1d946b9a6b3e176"></a>
## `raw_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | the raw pcb which to send |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the IP payload to send |

```c
err_t raw_send ( struct raw_pcb * pcb , struct pbuf * p )
```

**Native result:** `err_t`.

**Call shape [`raw_send`](../net.lm2#L19208):**

```lm2
net\lwip\raw_send(input_pcb input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:538](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L538) · [raw.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L114)


<a id="method-capi_3f93291dbc7b1762"></a>
## `raw_sendto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | the raw pcb which to send |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | the IP payload to send |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | the destination address of the IP packet |

```c
err_t raw_sendto ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * ipaddr )
```

**Native result:** `err_t`.

**Call shape [`raw_sendto`](../net.lm2#L19164):**

```lm2
net\lwip\raw_sendto(input_pcb input_p input_ipaddr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L342) · [raw.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L112)


<a id="method-capi_0f60ea99136ff246"></a>
## `raw_sendto_if_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_raw_pcb_2f30cf969b` | RAW PCB used to send the data |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbufs to be sent |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | destination IP address |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif used for sending |
| `src_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | source IP address |

```c
err_t raw_sendto_if_src ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , struct netif * netif , const ip_addr_t * src_ip )
```

**Native result:** `err_t`.

**Call shape [`raw_sendto_if_src`](../net.lm2#L19150):**

```lm2
net\lwip\raw_sendto_if_src(input_pcb input_p input_dst_ip input_netif input_src_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [raw.c:407](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L407) · [raw.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L113)


<a id="method-capi_66b15e08bfe085c8"></a>
## `sio_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `devnum` | `c.u8_t` | device number |

```c
sio_fd_t sio_open ( u8_t devnum )
```

Opens a serial device for communication.

**Result:** handle to serial device if successful, NULL otherwise

**Call shape [`sio_open`](../net.lm2#L16297):**

```lm2
net\lwip\sio_open(input_devnum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:55](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L55) · [sio.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L61)


<a id="method-capi_2c783adea4619989"></a>
## `sio_read`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `c.sio_fd_t` | serial device handle |
| `data` | `@c.u8_t` | pointer to data buffer for receiving |
| `len` | `c.u32_t` | maximum length (in bytes) of data to receive |

```c
u32_t sio_read ( sio_fd_t fd , u8_t * data , u32_t len )
```

Reads from the serial device.

**Result:** number of bytes actually received - may be 0 if aborted by sio_read_abort

note: This function will block until data can be received. The blocking
can be cancelled by calling sio_read_abort().

**Call shape [`sio_read`](../net.lm2#L19836):**

```lm2
net\lwip\sio_read(input_fd input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L88) · [sio.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L99)


<a id="method-capi_2f33fe80f0a9b8be"></a>
## `sio_read_abort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `c.sio_fd_t` | serial device handle |

```c
void sio_read_abort ( sio_fd_t fd )
```

Aborts a blocking sio_read() call.

**Native result:** `void`.

**Call shape [`sio_read_abort`](../net.lm2#L16222):**

```lm2
net\lwip\sio_read_abort(input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L130) · [sio.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L135)


<a id="method-capi_979622454bff387d"></a>
## `sio_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `c.sio_fd_t` | serial device handle |

```c
u8_t sio_recv ( sio_fd_t fd )
```

Receives a single character from the serial device.

**Native result:** `u8_t`.

note: This function will block until a character is received.

**Call shape [`sio_recv`](../net.lm2#L16213):**

```lm2
net\lwip\sio_recv(input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L77) · [sio.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L84)


<a id="method-capi_eaff8901b85a15f4"></a>
## `sio_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `c` | `c.u8_t` | character to send |
| `fd` | `c.sio_fd_t` | serial device handle |

```c
void sio_send ( u8_t c , sio_fd_t fd )
```

Sends a single character to the serial device.

**Native result:** `void`.

note: This function will block until the character can be sent.

**Call shape [`sio_send`](../net.lm2#L20036):**

```lm2
net\lwip\sio_send(input_c input_fd)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L65) · [sio.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L73)


<a id="method-capi_fc5fbddaf2b36286"></a>
## `sio_tryread`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `c.sio_fd_t` | serial device handle |
| `data` | `@c.u8_t` | pointer to data buffer for receiving |
| `len` | `c.u32_t` | maximum length (in bytes) of data to receive |

```c
u32_t sio_tryread ( sio_fd_t fd , u8_t * data , u32_t len )
```

Tries to read from the serial device. Same as sio_read but returns immediately if no data is available and never blocks.

**Result:** number of bytes actually received

**Call shape [`sio_tryread`](../net.lm2#L19846):**

```lm2
net\lwip\sio_tryread(input_fd input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L103) · [sio.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L112)


<a id="method-capi_78a1036adf8bb843"></a>
## `sio_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fd` | `c.sio_fd_t` | serial device handle |
| `data` | `c.lmx_control_extra_lwip_readonly_u8_t_dc1425488c` | pointer to data to send |
| `len` | `c.u32_t` | length (in bytes) of data to send |

```c
u32_t sio_write ( sio_fd_t fd , const u8_t * data , u32_t len )
```

Writes to the serial device.

**Result:** number of bytes actually sent

note: This function will block until all data can be sent.

**Call shape [`sio_write`](../net.lm2#L19820):**

```lm2
net\lwip\sio_write(input_fd input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sio.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L116) · [sio.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L126)


<a id="method-capi_bd7f92798e4874c1"></a>
## `stats_display`

### Arguments

No arguments.

```c
void stats_display ( void )
```

Display of statistics

**Native result:** `void`.

**Call shape [`stats_display`](../net.lm2#L20868):**

```lm2
net\lwip\stats_display()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stats.h:473](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L473) · [stats.h:475](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L475)


<a id="method-capi_60e5e7a3b4cfb1e8"></a>
## `stats_display_igmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `igmp` | `c.lmx_control_extra_lwip_struct_stats_igmp_95da4d77bd` | — |
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
void stats_display_igmp ( struct stats_igmp * igmp , const char * name )
```

**Native result:** `void`.

**Call shape [`stats_display_igmp`](../net.lm2#L19232):**

```lm2
net\lwip\stats_display_igmp(input_igmp input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stats.h:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L477)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c2cc174bd8ab8bc"></a>
## `stats_display_mem`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `c.lmx_control_extra_lwip_struct_stats_mem_bf7b5ee08d` | — |
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
void stats_display_mem ( struct stats_mem * mem , const char * name )
```

**Native result:** `void`.

**Call shape [`stats_display_mem`](../net.lm2#L19243):**

```lm2
net\lwip\stats_display_mem(input_mem input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stats.h:478](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L478)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3e1c0bbbca1f3803"></a>
## `stats_display_memp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mem` | `c.lmx_control_extra_lwip_struct_stats_mem_bf7b5ee08d` | — |
| `index` | `int` | — |

```c
void stats_display_memp ( struct stats_mem * mem , int index )
```

**Native result:** `void`.

**Call shape [`stats_display_memp`](../net.lm2#L19254):**

```lm2
net\lwip\stats_display_memp(input_mem input_index)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stats.h:479](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L479)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d20c7c752dc413df"></a>
## `stats_display_proto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `proto` | `c.lmx_control_extra_lwip_struct_stats_proto_373c0baddf` | — |
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
void stats_display_proto ( struct stats_proto * proto , const char * name )
```

**Native result:** `void`.

**Call shape [`stats_display_proto`](../net.lm2#L19265):**

```lm2
net\lwip\stats_display_proto(input_proto input_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stats.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L476)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9a20318f3b938bea"></a>
## `stats_display_sys`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sys` | `c.lmx_control_extra_lwip_struct_stats_sys_31e1739809` | — |

```c
void stats_display_sys ( struct stats_sys * sys )
```

**Native result:** `void`.

**Call shape [`stats_display_sys`](../net.lm2#L16065):**

```lm2
net\lwip\stats_display_sys(input_sys)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [stats.h:480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L480)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f3748e20a5b3694e"></a>
## `stats_init`

### Arguments

No arguments.

```c
void stats_init ( void )
```

Init statistics

**Native result:** `void`.

**Call shape [`stats_init`](../net.lm2#L20874):**

```lm2
net\lwip\stats_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [stats.h:309](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L309) · [stats.h:310](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L310)


<a id="method-capi_98852c67b43f6429"></a>
## `sys_arch_mbox_fetch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | mbox to get a message from |
| `msg` | `@@` | pointer where the message is stored |
| `timeout` | `c.u32_t` | maximum time (in milliseconds) to wait for a message (0 = wait forever) |

```c
u32_t sys_arch_mbox_fetch ( sys_mbox_t * mbox , void * * msg , u32_t timeout )
```

**Result:** SYS_ARCH_TIMEOUT on timeout, any other value if a message has been received

**Call shape [`sys_arch_mbox_fetch`](../net.lm2#L20541):**

```lm2
net\lwip\sys_arch_mbox_fetch(input_mbox input_msg input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L315) · [sys.h:336](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L336)


<a id="method-capi_38419793c2274e7f"></a>
## `sys_arch_mbox_tryfetch`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | mbox to get a message from |
| `msg` | `@@` | pointer where the message is stored |

```c
u32_t sys_arch_mbox_tryfetch ( sys_mbox_t * mbox , void * * msg )
```

**Result:** 0 (milliseconds) if a message has been received
or SYS_MBOX_EMPTY if the mailbox is empty

**Call shape [`sys_arch_mbox_tryfetch`](../net.lm2#L20526):**

```lm2
net\lwip\sys_arch_mbox_tryfetch(input_mbox input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:339](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L339) · [sys.h:355](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L355)


<a id="method-capi_b01eb6845331da9e"></a>
## `sys_arch_protect`

### Arguments

No arguments.

```c
sys_prot_t sys_arch_protect ( void )
```

sys_prot_t sys_arch_protect(void)

This optional function does a "fast" critical region protection and returns
the previous protection level. This function is only called during very short
critical regions. An embedded system which supports ISR-based drivers might
want to implement this function by disabling interrupts. Task-based systems
might want to implement this by using a mutex or disabling tasking. This
function should support recursive calls from the same task or interrupt. In
other words, sys_arch_protect() could be called while already protected. In
that case the return value indicates that it is already protected.

sys_arch_protect() is only required if your port is supporting an operating
system.

**Native result:** `sys_prot_t`.

**Call shape [`sys_arch_protect`](../net.lm2#L20666):**

```lm2
net\lwip\sys_arch_protect()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sys_arch.c:772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/unix/port/sys_arch.c#L772) · [sys.h:496](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L496) · [sys.h:507](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L507)


<a id="method-capi_24ff033e527926f4"></a>
## `sys_arch_sem_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sem` | `@c.sys_sem_t` | the semaphore to wait for |
| `timeout` | `c.u32_t` | timeout in milliseconds to wait (0 = wait forever) |

```c
u32_t sys_arch_sem_wait ( sys_sem_t * sem , u32_t timeout )
```

semaphores are 1-based because RAM is initialized as 0, which would be valid

**Result:** SYS_ARCH_TIMEOUT on timeout, any other value on success

**Call shape [`sys_arch_sem_wait`](../net.lm2#L20555):**

```lm2
net\lwip\sys_arch_sem_wait(input_sem input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys_arch.c:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/test/unit/arch/sys_arch.c#L96) · [sys.h:202](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L202) · [sys.h:219](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L219)


<a id="method-capi_5e558bcc9f8ac685"></a>
## `sys_arch_unprotect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pval` | `c.sys_prot_t` | — |

```c
void sys_arch_unprotect ( sys_prot_t pval )
```

void sys_arch_unprotect(sys_prot_t pval)

This optional function does a "fast" set of critical region protection to the
value specified by pval. See the documentation for sys_arch_protect() for
more information. This function is only required if your port is supporting
an operating system.

**Native result:** `void`.

**Call shape [`sys_arch_unprotect`](../net.lm2#L16232):**

```lm2
net\lwip\sys_arch_unprotect(input_pval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys_arch.c:806](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/unix/port/sys_arch.c#L806) · [sys.h:508](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L508)


<a id="method-capi_25626c6cddee5a1d"></a>
## `sys_check_timeouts`

### Arguments

No arguments.

```c
u32_t sys_check_timeouts ( void )
```

**Native result:** `u32_t`.

**Call shape [`sys_check_timeouts`](../net.lm2#L20680):**

```lm2
net\lwip\sys_check_timeouts()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [timeouts.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L114)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70f6adfc0f1d0923"></a>
## `sys_init`

### Arguments

No arguments.

```c
void sys_init ( void )
```

**Native result:** `void`.

**Call shape [`sys_init`](../net.lm2#L20879):**

```lm2
net\lwip\sys_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [sys.h:434](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L434) · [sys.h:439](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L439)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_db6dc9cb9846d4fb"></a>
## `sys_jiffies`

### Arguments

No arguments.

```c
u32_t sys_jiffies ( void )
```

Ticks/jiffies since power up.

**Native result:** `u32_t`.

**Call form `sys_jiffies`:** application/port-owned hook requires an explicit owner implementation

Source: [sys.h:442](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L442) · [sys.h:445](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L445)


<a id="method-capi_c2f3868ad2a59d53"></a>
## `sys_mbox_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | mbox to delete |

```c
void sys_mbox_free ( sys_mbox_t * mbox )
```

**Native result:** `void`.

**Call shape [`sys_mbox_free`](../net.lm2#L20967):**

```lm2
net\lwip\sys_mbox_free(input_mbox)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L361) · [sys.h:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L369)


<a id="method-capi_f37375bafa236685"></a>
## `sys_mbox_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | pointer to the mbox to create |
| `size` | `int` | (minimum) number of messages in this mbox |

```c
err_t sys_mbox_new ( sys_mbox_t * mbox , int size )
```

**Result:** ERR_OK if successful, another err_t otherwise

**Call shape [`sys_mbox_new`](../net.lm2#L20485):**

```lm2
net\lwip\sys_mbox_new(input_mbox input_size)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:271](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L271) · [sys.h:285](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L285)


<a id="method-capi_a6990bc9af7d707d"></a>
## `sys_mbox_post`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | mbox to posts the message |
| `msg` | `@` | message to post (ATTENTION: can be NULL) |

```c
void sys_mbox_post ( sys_mbox_t * mbox , void * msg )
```

**Native result:** `void`.

**Call shape [`sys_mbox_post`](../net.lm2#L20513):**

```lm2
net\lwip\sys_mbox_post(input_mbox input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L286) · [sys.h:294](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L294)


<a id="method-capi_5afab5e4af7617e0"></a>
## `sys_mbox_set_invalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | — |

```c
void sys_mbox_set_invalid ( sys_mbox_t * mbox )
```

**Native result:** `void`.

**Call shape [`sys_mbox_set_invalid`](../net.lm2#L20972):**

```lm2
net\lwip\sys_mbox_set_invalid(input_mbox)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:382](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L382) · [sys.h:389](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L389)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1e72565c69fbb3e9"></a>
## `sys_mbox_trypost`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | mbox to posts the message |
| `msg` | `@` | message to post (ATTENTION: can be NULL) |

```c
err_t sys_mbox_trypost ( sys_mbox_t * mbox , void * msg )
```

**Native result:** `err_t`.

**Call shape [`sys_mbox_trypost`](../net.lm2#L20497):**

```lm2
net\lwip\sys_mbox_trypost(input_mbox input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L295) · [sys.h:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L304)


<a id="method-capi_cf19824a7ab09058"></a>
## `sys_mbox_trypost_fromisr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | mbox to posts the message |
| `msg` | `@` | message to post (ATTENTION: can be NULL) |

```c
err_t sys_mbox_trypost_fromisr ( sys_mbox_t * mbox , void * msg )
```

**Native result:** `err_t`.

**Call shape [`sys_mbox_trypost_fromisr`](../net.lm2#L20503):**

```lm2
net\lwip\sys_mbox_trypost_fromisr(input_mbox input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L305) · [sys.h:314](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L314)


<a id="method-capi_0d88fc9c0d0eaf71"></a>
## `sys_mbox_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mbox` | `@c.sys_mbox_t` | — |

```c
int sys_mbox_valid ( sys_mbox_t * mbox )
```

**Native result:** `int`.

**Call shape [`sys_mbox_valid`](../net.lm2#L20959):**

```lm2
net\lwip\sys_mbox_valid(input_mbox)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:372](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L372) · [sys.h:379](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L379)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_80bd15115e920c42"></a>
## `sys_msleep`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ms` | `c.u32_t` | number of milliseconds to sleep |

```c
void sys_msleep ( u32_t ms )
```

Sleep for some ms. Timeouts are NOT processed while sleeping.

**Native result:** `void`.

**Call shape [`sys_msleep`](../net.lm2#L16254):**

```lm2
net\lwip\sys_msleep(input_ms)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.c:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/sys.c#L129) · [sys.h:262](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L262) · [sys.h:266](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L266)


<a id="method-capi_49382c0187396a41"></a>
## `sys_mutex_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@c.sys_mutex_t` | the mutex to delete |

```c
void sys_mutex_free ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Call shape [`sys_mutex_free`](../net.lm2#L21001):**

```lm2
net\lwip\sys_mutex_free(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L150) · [sys.h:155](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L155)


<a id="method-capi_3a1a17bd4483e701"></a>
## `sys_mutex_lock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@c.sys_mutex_t` | the mutex to lock |

```c
void sys_mutex_lock ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Call shape [`sys_mutex_lock`](../net.lm2#L21006):**

```lm2
net\lwip\sys_mutex_lock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L138) · [sys.h:143](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L143)


<a id="method-capi_99239eb2c34ee346"></a>
## `sys_mutex_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@c.sys_mutex_t` | pointer to the mutex to create |

```c
err_t sys_mutex_new ( sys_mutex_t * mutex )
```

Create a new mutex

**Result:** ERR_OK if successful, another err_t otherwise

**Call shape [`sys_mutex_new`](../net.lm2#L20984):**

```lm2
net\lwip\sys_mutex_new(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys_arch.c:198](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/freertos/sys_arch.c#L198) · [sys.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L123) · [sys.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L137)


<a id="method-capi_52b65579d984d10b"></a>
## `sys_mutex_set_invalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@c.sys_mutex_t` | — |

```c
void sys_mutex_set_invalid ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Call shape [`sys_mutex_set_invalid`](../net.lm2#L21011):**

```lm2
net\lwip\sys_mutex_set_invalid(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:167](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L167) · [sys.h:174](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L174)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a72fac059250d58a"></a>
## `sys_mutex_unlock`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@c.sys_mutex_t` | the mutex to unlock |

```c
void sys_mutex_unlock ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Call shape [`sys_mutex_unlock`](../net.lm2#L21016):**

```lm2
net\lwip\sys_mutex_unlock(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L144) · [sys.h:149](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L149)


<a id="method-capi_209d7e1a46008e60"></a>
## `sys_mutex_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `mutex` | `@c.sys_mutex_t` | — |

```c
int sys_mutex_valid ( sys_mutex_t * mutex )
```

**Native result:** `int`.

**Call shape [`sys_mutex_valid`](../net.lm2#L20993):**

```lm2
net\lwip\sys_mutex_valid(input_mutex)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:157](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L157) · [sys.h:164](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L164)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a863350c59bb80f6"></a>
## `sys_now`

### Arguments

No arguments.

```c
u32_t sys_now ( void )
```

Time

**Native result:** `u32_t`.

**Call form `sys_now`:** application/port-owned hook requires an explicit owner implementation

Source: [sys_arch.c:734](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/unix/port/sys_arch.c#L734) · [sys.h:453](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L453) · [sys.h:461](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L461)


<a id="method-capi_fd04b7af1384e231"></a>
## `sys_restart_timeouts`

### Arguments

No arguments.

```c
void sys_restart_timeouts ( void )
```

Rebase the timeout times to the current time. This is necessary if sys_check_timeouts() hasn't been called for a long time (e.g. while saving energy) to prevent all timer functions of that period being called.

**Native result:** `void`.

**Call shape [`sys_restart_timeouts`](../net.lm2#L20886):**

```lm2
net\lwip\sys_restart_timeouts()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [timeouts.c:403](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L403) · [timeouts.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L113)


<a id="method-capi_74dac9b2ba17e33b"></a>
## `sys_sem_free`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sem` | `@c.sys_sem_t` | semaphore to delete |

```c
void sys_sem_free ( sys_sem_t * sem )
```

**Native result:** `void`.

**Call shape [`sys_sem_free`](../net.lm2#L21034):**

```lm2
net\lwip\sys_sem_free(input_sem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L220) · [sys.h:225](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L225)


<a id="method-capi_2def166d35437e7a"></a>
## `sys_sem_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sem` | `@c.sys_sem_t` | pointer to the semaphore to create |
| `count` | `c.u8_t` | initial count of the semaphore |

```c
err_t sys_sem_new ( sys_sem_t * sem , u8_t count )
```

**Result:** ERR_OK if successful, another err_t otherwise

**Call shape [`sys_sem_new`](../net.lm2#L20568):**

```lm2
net\lwip\sys_sem_new(input_sem input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:180](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L180) · [sys.h:195](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L195)


<a id="method-capi_e1d0ceb7cdca95fa"></a>
## `sys_sem_set_invalid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sem` | `@c.sys_sem_t` | — |

```c
void sys_sem_set_invalid ( sys_sem_t * sem )
```

**Native result:** `void`.

**Call shape [`sys_sem_set_invalid`](../net.lm2#L21039):**

```lm2
net\lwip\sys_sem_set_invalid(input_sem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:239](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L239) · [sys.h:246](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L246)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5053e23d837036d9"></a>
## `sys_sem_signal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sem` | `@c.sys_sem_t` | the semaphore to signal |

```c
void sys_sem_signal ( sys_sem_t * sem )
```

**Native result:** `void`.

**Call shape [`sys_sem_signal`](../net.lm2#L21044):**

```lm2
net\lwip\sys_sem_signal(input_sem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:196](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L196) · [sys.h:201](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L201)


<a id="method-capi_1d84b6040dc76b8d"></a>
## `sys_sem_valid`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sem` | `@c.sys_sem_t` | — |

```c
int sys_sem_valid ( sys_sem_t * sem )
```

**Native result:** `int`.

**Call shape [`sys_sem_valid`](../net.lm2#L21026):**

```lm2
net\lwip\sys_sem_valid(input_sem)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:229](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L229) · [sys.h:236](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L236)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6fd6419047b6e631"></a>
## `sys_thread_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | human-readable name for the thread (used for debugging purposes) |
| `thread` | `c.lwip_thread_fn` | thread-function |
| `arg` | `@` | parameter passed to 'thread' |
| `stacksize` | `int` | stack size in bytes for the new thread (may be ignored by ports) |
| `prio` | `int` | priority of the new thread (may be ignored by ports) |

```c
sys_thread_t sys_thread_new ( const char * name , lwip_thread_fn thread , void * arg , int stacksize , int prio )
```

**Native result:** `sys_thread_t`.

**Call shape [`sys_thread_new`](../net.lm2#L16570):**

```lm2
net\lwip\sys_thread_new(input_name input_thread input_arg input_stacksize input_prio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sys.h:405](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L405) · [sys.h:420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L420)


<a id="method-capi_3d6ab7288210ac79"></a>
## `sys_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msecs` | `c.u32_t` | — |
| `handler` | `c.sys_timeout_handler` | — |
| `arg` | `@` | — |

```c
void sys_timeout ( u32_t msecs , sys_timeout_handler handler , void * arg )
```

**Native result:** `void`.

**Call shape [`sys_timeout`](../net.lm2#L19956):**

```lm2
net\lwip\sys_timeout(input_msecs input_handler input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [timeouts.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L109)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e2f5a19580707ce"></a>
## `sys_timeout_debug`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msecs` | `c.u32_t` | — |
| `handler` | `c.sys_timeout_handler` | — |
| `arg` | `@` | — |
| `handler_name` | `c.lmx_control_extra_lwip_readonly_char_28424af7ca` | — |

```c
void sys_timeout_debug ( u32_t msecs , sys_timeout_handler handler , void * arg , const char * handler_name )
```

**Native result:** `void`.

**Call shape [`sys_timeout_debug`](../net.lm2#L19971):**

```lm2
net\lwip\sys_timeout_debug(input_msecs input_handler input_arg input_handler_name)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [timeouts.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L106)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3ff98232ccc4863"></a>
## `sys_timeouts_get_next_timeout`

### Arguments

No arguments.

```c
struct sys_timeo * * sys_timeouts_get_next_timeout ( void )
```

**Native result:** `struct sys_timeo * *`.

**Call shape [`sys_timeouts_get_next_timeout`](../net.lm2#L20638):**

```lm2
net\lwip\sys_timeouts_get_next_timeout()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [timeouts.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L118)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e561a089aebeabfd"></a>
## `sys_timeouts_init`

### Arguments

No arguments.

```c
void sys_timeouts_init ( void )
```

Initialize this module

**Native result:** `void`.

**Call shape [`sys_timeouts_init`](../net.lm2#L20892):**

```lm2
net\lwip\sys_timeouts_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [timeouts.c:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L263) · [timeouts.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L103)


<a id="method-capi_1c1b01f223e6cbe1"></a>
## `sys_timeouts_sleeptime`

### Arguments

No arguments.

```c
u32_t sys_timeouts_sleeptime ( void )
```

Return the time left before the next timeout is due. If no timeouts are enqueued, returns 0xffffffff

**Native result:** `u32_t`.

**Call shape [`sys_timeouts_sleeptime`](../net.lm2#L20686):**

```lm2
net\lwip\sys_timeouts_sleeptime()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [timeouts.c:427](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L427) · [timeouts.h:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L115)


<a id="method-capi_0441da45e245430f"></a>
## `sys_untimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handler` | `c.sys_timeout_handler` | callback function that would be called by the timeout |
| `arg` | `@` | callback argument that would be passed to handler |

```c
void sys_untimeout ( sys_timeout_handler handler , void * arg )
```

Go through timeout list (for this task only) and remove the first matching entry (subsequent entries remain untouched), even though the timeout has not triggered yet.

**Native result:** `void`.

**Call shape [`sys_untimeout`](../net.lm2#L19870):**

```lm2
net\lwip\sys_untimeout(input_handler input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [timeouts.c:308](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L308) · [timeouts.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L112)


<a id="method-capi_921dcc2562d70518"></a>
## `tcp_abort`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp pcb to abort |

```c
void tcp_abort ( struct tcp_pcb * pcb )
```

**Native result:** `void`.

**Call shape [`tcp_abort`](../net.lm2#L16090):**

```lm2
net\lwip\tcp_abort(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L626) · [tcp.h:466](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L466) · [tcp.h:469](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L469)


<a id="method-capi_5d2be99586b60472"></a>
## `tcp_accept`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb to set the accept callback |
| `accept` | `c.tcp_accept_fn` | callback function to call for this pcb when LISTENing connection has been connected to another host |

```c
void tcp_accept ( struct tcp_pcb * pcb , tcp_accept_fn accept )
```

**Native result:** `void`.

**Call shape [`tcp_accept`](../net.lm2#L19342):**

```lm2
net\lwip\tcp_accept(input_pcb input_accept)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2075](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2075) · [tcp.h:419](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L419)


<a id="method-capi_2fe60f7cb5be5ca6"></a>
## `tcp_arg`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb to set the callback argument |
| `arg` | `@` | void pointer argument to pass to callback functions |

```c
void tcp_arg ( struct tcp_pcb * pcb , void * arg )
```

**Native result:** `void`.

**Call shape [`tcp_arg`](../net.lm2#L19506):**

```lm2
net\lwip\tcp_arg(input_pcb input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:1986](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1986) · [tcp.h:414](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L414)


<a id="method-capi_83a063b15dbf558e"></a>
## `tcp_backlog_accepted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the connection pcb which is now fully accepted (or closed/aborted) |

```c
void tcp_backlog_accepted ( struct tcp_pcb * pcb )
```

**Native result:** `void`.

**Call shape [`tcp_backlog_accepted`](../net.lm2#L16095):**

```lm2
net\lwip\tcp_backlog_accepted(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L307) · [tcp.h:449](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L449)


<a id="method-capi_f73c96ea6e68a8de"></a>
## `tcp_backlog_delayed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the connection pcb which is not fully accepted yet |

```c
void tcp_backlog_delayed ( struct tcp_pcb * pcb )
```

**Native result:** `void`.

**Call shape [`tcp_backlog_delayed`](../net.lm2#L16100):**

```lm2
net\lwip\tcp_backlog_delayed(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:283](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L283) · [tcp.h:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L448)


<a id="method-capi_dddf693fb50c4884"></a>
## `tcp_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp_pcb to bind (no check is done whether this pcb is already bound!) |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | the local ip address to bind to (use IPx_ADDR_ANY to bind to any local address |
| `port` | `c.u16_t` | the local port to bind to |

```c
err_t tcp_bind ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Result:** ERR_USE if the port is already in use
ERR_VAL if bind failed because the PCB is not in a valid state
ERR_OK if bound

**Call shape [`tcp_bind`](../net.lm2#L19292):**

```lm2
net\lwip\tcp_bind(input_pcb input_ipaddr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:643](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L643) · [tcp.h:458](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L458)


<a id="method-capi_9542d41d1d963855"></a>
## `tcp_bind_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp_pcb to bind. |
| `netif` | `c.lmx_control_extra_lwip_readonly_struct_netif_1ccb58d1c3` | the netif to bind to. Can be NULL. |

```c
void tcp_bind_netif ( struct tcp_pcb * pcb , const struct netif * netif )
```

**Native result:** `void`.

**Call shape [`tcp_bind_netif`](../net.lm2#L19276):**

```lm2
net\lwip\tcp_bind_netif(input_pcb input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:753](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L753) · [tcp.h:460](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L460)


<a id="method-capi_79c1d9205fc4c646"></a>
## `tcp_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp_pcb to close |

```c
err_t tcp_close ( struct tcp_pcb * pcb )
```

**Result:** ERR_OK if connection has been closed
another err_t if closing failed and pcb is not freed

**Call shape [`tcp_close`](../net.lm2#L16076):**

```lm2
net\lwip\tcp_close(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L462) · [tcp.h:470](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L470)


<a id="method-capi_79d6cadf5474cbf2"></a>
## `tcp_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp_pcb used to establish the connection |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | the remote ip address to connect to |
| `port` | `c.u16_t` | the remote tcp port to connect to |
| `connected` | `c.tcp_connected_fn` | callback function to call when connected (on error, the err callback will be called) |

```c
err_t tcp_connect ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port , tcp_connected_fn connected )
```

**Result:** ERR_VAL if invalid arguments are given
ERR_OK if connect request has been sent
other err_t values if connect request couldn't be sent

**Call shape [`tcp_connect`](../net.lm2#L19330):**

```lm2
net\lwip\tcp_connect(input_pcb input_ipaddr input_port input_connected)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:1041](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1041) · [tcp.h:461](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L461)


<a id="method-capi_ee8c62a023e6f0af"></a>
## `tcp_debug_state_str`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `s` | `c.lmx_control_extra_lwip_enum_tcp_state_51134f189a` | — |

```c
const char * tcp_debug_state_str ( enum tcp_state s )
```

Flags for "apiflags" parameter in tcp_write

**Native result:** `const char *`.

**Call shape [`tcp_debug_state_str`](../net.lm2#L15268):**

```lm2
net\lwip\tcp_debug_state_str(input_s)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpbase.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpbase.h#L72) · [tcpbase.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpbase.h#L80)


<a id="method-capi_53e0eeedae030c18"></a>
## `tcp_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb to set the err callback |
| `err` | `c.tcp_err_fn` | callback function to call for this pcb when a fatal error has occurred on the connection |

```c
void tcp_err ( struct tcp_pcb * pcb , tcp_err_fn err )
```

**Native result:** `void`.

**Call shape [`tcp_err`](../net.lm2#L19353):**

```lm2
net\lwip\tcp_err(input_pcb input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2049](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2049) · [tcp.h:418](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L418)


<a id="method-capi_e0a3063fa1672ab5"></a>
## `tcp_ext_arg_alloc_id`

### Arguments

No arguments.

```c
u8_t tcp_ext_arg_alloc_id ( void )
```

for compatibility with older implementation

**Native result:** `u8_t`.

**Call shape [`tcp_ext_arg_alloc_id`](../net.lm2#L20700):**

```lm2
net\lwip\tcp_ext_arg_alloc_id()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tcp.h:484](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L484) · [tcp.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L488)


<a id="method-capi_f04e05a435d854d5"></a>
## `tcp_ext_arg_get`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_readonly_struct_tcp_pcb_bea54ac58a` | tcp_pcb for which to set the data |
| `id` | `c.u8_t` | ext_args index to set (allocated via `tcp_ext_arg_alloc_id`) |

```c
void * tcp_ext_arg_get ( const struct tcp_pcb * pcb , u8_t id )
```

**Result:** data pointer at the given index

**Call shape [`tcp_ext_arg_get`](../net.lm2#L16939):**

```lm2
net\lwip\tcp_ext_arg_get(input_pcb input_id)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2633](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2633) · [tcp.h:491](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L491)


<a id="method-capi_2cfddc7b0fb2aec2"></a>
## `tcp_ext_arg_set`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb for which to set the data |
| `id` | `c.u8_t` | ext_args index to set (allocated via `tcp_ext_arg_alloc_id`) |
| `arg` | `@` | data pointer to set |

```c
void tcp_ext_arg_set ( struct tcp_pcb * pcb , u8_t id , void * arg )
```

**Native result:** `void`.

**Call shape [`tcp_ext_arg_set`](../net.lm2#L19449):**

```lm2
net\lwip\tcp_ext_arg_set(input_pcb input_id input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2615) · [tcp.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L490)


<a id="method-capi_4c9c6a82ccf13d45"></a>
## `tcp_ext_arg_set_callbacks`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb for which to set the callback |
| `id` | `c.u8_t` | ext_args index to set (allocated via `tcp_ext_arg_alloc_id`) |
| `callbacks` | `c.lmx_control_extra_lwip_readonly_struct_tcp_ext_arg_callbacks_const_db260cd863` | callback table (const since it is referenced, not copied!) |

```c
void tcp_ext_arg_set_callbacks ( struct tcp_pcb * pcb , u8_t id , const struct tcp_ext_arg_callbacks * const callbacks )
```

**Native result:** `void`.

**Call shape [`tcp_ext_arg_set_callbacks`](../net.lm2#L19436):**

```lm2
net\lwip\tcp_ext_arg_set_callbacks(input_pcb input_id input_callbacks)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2595) · [tcp.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L489)


<a id="method-capi_b3c5bd93c93594f9"></a>
## `tcp_listen_with_backlog`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the original tcp_pcb |
| `backlog` | `c.u8_t` | the incoming connections queue limit |

```c
struct tcp_pcb * tcp_listen_with_backlog ( struct tcp_pcb * pcb , u8_t backlog )
```

**Result:** tcp_pcb used for listening, consumes less memory.

note: The original tcp_pcb is freed. This function therefore has to be
called like this:
tpcb = tcp_listen_with_backlog(tpcb, backlog);

**Call shape [`tcp_listen_with_backlog`](../net.lm2#L19412):**

```lm2
net\lwip\tcp_listen_with_backlog(input_pcb input_backlog)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:792](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L792) · [tcp.h:465](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L465)


<a id="method-capi_e7c9200156bce560"></a>
## `tcp_listen_with_backlog_and_err`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the original tcp_pcb |
| `backlog` | `c.u8_t` | the incoming connections queue limit |
| `err` | `@c.err_t` | when NULL is returned, this contains the error reason |

```c
struct tcp_pcb * tcp_listen_with_backlog_and_err ( struct tcp_pcb * pcb , u8_t backlog , err_t * err )
```

**Result:** tcp_pcb used for listening, consumes less memory.

note: The original tcp_pcb is freed. This function therefore has to be
called like this:
tpcb = tcp_listen_with_backlog_and_err(tpcb, backlog, &err);

**Call shape [`tcp_listen_with_backlog_and_err`](../net.lm2#L19464):**

```lm2
net\lwip\tcp_listen_with_backlog_and_err(input_pcb input_backlog input_err)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:832](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L832) · [tcp.h:464](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L464)


<a id="method-capi_ed342546807edecb"></a>
## `tcp_new`

### Arguments

No arguments.

```c
struct tcp_pcb * tcp_new ( void )
```

Application program's interface:

**Result:** a new tcp_pcb that initially is in state CLOSED

**Call shape [`tcp_new`](../net.lm2#L20648):**

```lm2
net\lwip\tcp_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tcp.c:1937](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1937) · [tcp.h:410](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L410) · [tcp.h:411](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L411)


<a id="method-capi_9536ed613bcc31d2"></a>
## `tcp_new_ip_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.u8_t` | IP address type, see `lwip_ip_addr_type` definitions. If you want to listen to IPv4 and IPv6 (dual-stack) connections, supply `IPADDR_TYPE_ANY` as argument and bind to `IP_ANY_TYPE`. |

```c
struct tcp_pcb * tcp_new_ip_type ( u8_t type )
```

**Result:** a new tcp_pcb that initially is in state CLOSED

**Call shape [`tcp_new_ip_type`](../net.lm2#L16358):**

```lm2
net\lwip\tcp_new_ip_type(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:1958](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1958) · [tcp.h:412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L412)


<a id="method-capi_d34d9d4475a2cdf1"></a>
## `tcp_output`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | Protocol control block for the TCP connection to send data |

```c
err_t tcp_output ( struct tcp_pcb * pcb )
```

**Result:** ERR_OK if data has been sent or nothing to send
another err_t on error

**Call shape [`tcp_output`](../net.lm2#L16082):**

```lm2
net\lwip\tcp_output(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp_out.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp_out.c#L1232) · [tcp.h:478](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L478)


<a id="method-capi_e175607d83e8ae11"></a>
## `tcp_poll`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | — |
| `poll` | `c.tcp_poll_fn` | — |
| `interval` | `c.u8_t` | — |

```c
void tcp_poll ( struct tcp_pcb * pcb , tcp_poll_fn poll , u8_t interval )
```

**Native result:** `void`.

**Call shape [`tcp_poll`](../net.lm2#L19366):**

```lm2
net\lwip\tcp_poll(input_pcb input_poll input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L421)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_121d8810588f7bc0"></a>
## `tcp_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb to set the recv callback |
| `recv` | `c.tcp_recv_fn` | callback function to call for this pcb when data is received |

```c
void tcp_recv ( struct tcp_pcb * pcb , tcp_recv_fn recv )
```

**Native result:** `void`.

**Call shape [`tcp_recv`](../net.lm2#L19377):**

```lm2
net\lwip\tcp_recv(input_pcb input_recv)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2008](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2008) · [tcp.h:416](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L416)


<a id="method-capi_f6e28d3724b87d40"></a>
## `tcp_recved`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp_pcb for which data is read |
| `len` | `c.u16_t` | the amount of bytes that have been read by the application |

```c
void tcp_recved ( struct tcp_pcb * pcb , u16_t len )
```

**Native result:** `void`.

**Call shape [`tcp_recved`](../net.lm2#L19399):**

```lm2
net\lwip\tcp_recved(input_pcb input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:962](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L962) · [tcp.h:457](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L457)


<a id="method-capi_a7bb5ac05d45f76e"></a>
## `tcp_sent`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | tcp_pcb to set the sent callback |
| `sent` | `c.tcp_sent_fn` | callback function to call for this pcb when data is successfully sent |

```c
void tcp_sent ( struct tcp_pcb * pcb , tcp_sent_fn sent )
```

**Native result:** `void`.

**Call shape [`tcp_sent`](../net.lm2#L19388):**

```lm2
net\lwip\tcp_sent(input_pcb input_sent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:2029](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2029) · [tcp.h:417](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L417)


<a id="method-capi_459e094c3f7a434c"></a>
## `tcp_setprio`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | the tcp_pcb to manipulate |
| `prio` | `c.u8_t` | new priority |

```c
void tcp_setprio ( struct tcp_pcb * pcb , u8_t prio )
```

**Native result:** `void`.

**Call shape [`tcp_setprio`](../net.lm2#L19422):**

```lm2
net\lwip\tcp_setprio(input_pcb input_prio)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:1640](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1640) · [tcp.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L476)


<a id="method-capi_3642fe0ea01851e8"></a>
## `tcp_shutdown`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | PCB to shutdown |
| `shut_rx` | `int` | shut down receive side if this is != 0 |
| `shut_tx` | `int` | shut down send side if this is != 0 |

```c
err_t tcp_shutdown ( struct tcp_pcb * pcb , int shut_rx , int shut_tx )
```

**Result:** ERR_OK if shutdown succeeded (or the PCB has already been shut down)
another err_t on error.

**Call shape [`tcp_shutdown`](../net.lm2#L19479):**

```lm2
net\lwip\tcp_shutdown(input_pcb input_shut_rx input_shut_tx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.c:501](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L501) · [tcp.h:471](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L471)


<a id="method-capi_215dd4f45f215147"></a>
## `tcp_tcp_get_tcp_addrinfo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | — |
| `local` | `int` | — |
| `addr` | `@c.ip_addr_t` | — |
| `port` | `@c.u16_t` | — |

```c
err_t tcp_tcp_get_tcp_addrinfo ( struct tcp_pcb * pcb , int local , ip_addr_t * addr , u16_t * port )
```

**Native result:** `err_t`.

**Call shape [`tcp_tcp_get_tcp_addrinfo`](../net.lm2#L19495):**

```lm2
net\lwip\tcp_tcp_get_tcp_addrinfo(input_pcb input_local input_addr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp.h:480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L480)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_200d2735f0353561"></a>
## `tcp_write`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_tcp_pcb_cfb6aea30a` | Protocol control block for the TCP connection to enqueue data for. |
| `dataptr` | `c.lmx_control_extra_lwip_readonly_void_9224366a7f` | Pointer to the data to be enqueued for sending. |
| `len` | `c.u16_t` | Data length in bytes |
| `apiflags` | `c.u8_t` | combination of following flags : - TCP_WRITE_FLAG_COPY (0x01) data will be copied into memory belonging to the stack - TCP_WRITE_FLAG_MORE (0x02) for TCP connection, PSH flag will not be set on last segment sent, |

```c
err_t tcp_write ( struct tcp_pcb * pcb , const void * dataptr , u16_t len , u8_t apiflags )
```

**Result:** ERR_OK if enqueued, another err_t on error

**Call shape [`tcp_write`](../net.lm2#L19311):**

```lm2
net\lwip\tcp_write(input_pcb input_dataptr input_len input_apiflags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcp_out.c:353](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp_out.c#L353) · [tcp.h:473](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L473)


<a id="method-capi_97c687909e454ebe"></a>
## `tcpip_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `function` | `c.tcpip_callback_fn` | — |
| `ctx` | `@` | — |

```c
err_t tcpip_callback ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `err_t`.

**Call shape [`tcpip_callback`](../net.lm2#L19882):**

```lm2
net\lwip\tcpip_callback(input_function input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L83)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7eeb8d0175e69dcc"></a>
## `tcpip_callback_wait`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `function` | `c.tcpip_callback_fn` | — |
| `ctx` | `@` | — |

```c
err_t tcpip_callback_wait ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `err_t`.

**Call shape [`tcpip_callback_wait`](../net.lm2#L19888):**

```lm2
net\lwip\tcpip_callback_wait(input_function input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L84)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b5450246626f5604"></a>
## `tcpip_callbackmsg_delete`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msg` | `c.lmx_control_extra_lwip_struct_tcpip_callback_msg_652e3c8110` | — |

```c
void tcpip_callbackmsg_delete ( struct tcpip_callback_msg * msg )
```

**Native result:** `void`.

**Call shape [`tcpip_callbackmsg_delete`](../net.lm2#L16132):**

```lm2
net\lwip\tcpip_callbackmsg_delete(input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L91)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_4ebf2366a2ed6f51"></a>
## `tcpip_callbackmsg_new`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `function` | `c.tcpip_callback_fn` | — |
| `ctx` | `@` | — |

```c
struct tcpip_callback_msg * tcpip_callbackmsg_new ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `struct tcpip_callback_msg *`.

**Call shape [`tcpip_callbackmsg_new`](../net.lm2#L19905):**

```lm2
net\lwip\tcpip_callbackmsg_new(input_function input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L85) · [tcpip.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L90)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b1664999002c8d07"></a>
## `tcpip_callbackmsg_trycallback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msg` | `c.lmx_control_extra_lwip_struct_tcpip_callback_msg_652e3c8110` | — |

```c
err_t tcpip_callbackmsg_trycallback ( struct tcpip_callback_msg * msg )
```

**Native result:** `err_t`.

**Call shape [`tcpip_callbackmsg_trycallback`](../net.lm2#L16119):**

```lm2
net\lwip\tcpip_callbackmsg_trycallback(input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L92)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c4b46606192038a3"></a>
## `tcpip_callbackmsg_trycallback_fromisr`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msg` | `c.lmx_control_extra_lwip_struct_tcpip_callback_msg_652e3c8110` | — |

```c
err_t tcpip_callbackmsg_trycallback_fromisr ( struct tcpip_callback_msg * msg )
```

**Native result:** `err_t`.

**Call shape [`tcpip_callbackmsg_trycallback_fromisr`](../net.lm2#L16124):**

```lm2
net\lwip\tcpip_callbackmsg_trycallback_fromisr(input_msg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L93)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f68dc1be4a66a60b"></a>
## `tcpip_init`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `tcpip_init_done` | `c.tcpip_init_done_fn` | — |
| `arg` | `@` | — |

```c
void tcpip_init ( tcpip_init_done_fn tcpip_init_done , void * arg )
```

**Native result:** `void`.

**Call shape [`tcpip_init`](../net.lm2#L19916):**

```lm2
net\lwip\tcpip_init(input_tcpip_init_done input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L77)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_19b3ed0674de7be7"></a>
## `tcpip_inpkt`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `input_fn` | `c.netif_input_fn` | — |

```c
err_t tcpip_inpkt ( struct pbuf * p , struct netif * inp , netif_input_fn input_fn )
```

**Native result:** `err_t`.

**Call shape [`tcpip_inpkt`](../net.lm2#L18451):**

```lm2
net\lwip\tcpip_inpkt(input_p input_inp input_input_fn)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L79)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bda3b1df7294631d"></a>
## `tcpip_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |

```c
err_t tcpip_input ( struct pbuf * p , struct netif * inp )
```

**Native result:** `err_t`.

**Call shape [`tcpip_input`](../net.lm2#L18757):**

```lm2
net\lwip\tcpip_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L80)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9859ac853f6c40cc"></a>
## `tcpip_thread_poll_one`

### Arguments

No arguments.

```c
int tcpip_thread_poll_one ( void )
```

**Native result:** `int`.

**Call shape [`tcpip_thread_poll_one`](../net.lm2#L20708):**

```lm2
net\lwip\tcpip_thread_poll_one()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [tcpip.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L105)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6f0ece683c4ee7c7"></a>
## `tcpip_timeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `msecs` | `c.u32_t` | — |
| `h` | `c.sys_timeout_handler` | — |
| `arg` | `@` | — |

```c
err_t tcpip_timeout ( u32_t msecs , sys_timeout_handler h , void * arg )
```

**Native result:** `err_t`.

**Call shape [`tcpip_timeout`](../net.lm2#L19944):**

```lm2
net\lwip\tcpip_timeout(input_msecs input_h input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L100)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_d9f2bd5d0cbf65b7"></a>
## `tcpip_try_callback`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `function` | `c.tcpip_callback_fn` | — |
| `ctx` | `@` | — |

```c
err_t tcpip_try_callback ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `err_t`.

**Call shape [`tcpip_try_callback`](../net.lm2#L19894):**

```lm2
net\lwip\tcpip_try_callback(input_function input_ctx)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L82)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_f6bca1d424d8f75a"></a>
## `tcpip_untimeout`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h` | `c.sys_timeout_handler` | — |
| `arg` | `@` | — |

```c
err_t tcpip_untimeout ( sys_timeout_handler h , void * arg )
```

**Native result:** `err_t`.

**Call shape [`tcpip_untimeout`](../net.lm2#L19858):**

```lm2
net\lwip\tcpip_untimeout(input_h input_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tcpip.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L101)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e96c949063a35562"></a>
## `udp_bind`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB to be bound with a local address ipaddr and port. |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | local IP address to bind with. Use IP_ANY_TYPE to bind to all local interfaces. |
| `port` | `c.u16_t` | local UDP port to bind with. Use 0 to automatically bind to a random port between UDP_LOCAL_PORT_RANGE_START and UDP_LOCAL_PORT_RANGE_END.  ipaddr & port are expected to be in the same byte order as in the pcb. |

```c
err_t udp_bind ( struct udp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Result:** lwIP error code.
- ERR_OK. Successful. No error occurred.
- ERR_USE. The specified ipaddr and port are already bound to by
another UDP PCB.

see: udp_disconnect()

**Call shape [`udp_bind`](../net.lm2#L19524):**

```lm2
net\lwip\udp_bind(input_pcb input_ipaddr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:914](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L914) · [udp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L122)


<a id="method-capi_18413ef7ead8d318"></a>
## `udp_bind_netif`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB to be bound. |
| `netif` | `c.lmx_control_extra_lwip_readonly_struct_netif_1ccb58d1c3` | netif to bind udp pcb to. Can be NULL. |

```c
void udp_bind_netif ( struct udp_pcb * pcb , const struct netif * netif )
```

**Native result:** `void`.

see: udp_disconnect()

**Call shape [`udp_bind_netif`](../net.lm2#L19614):**

```lm2
net\lwip\udp_bind_netif(input_pcb input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1036](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1036) · [udp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L124)


<a id="method-capi_f09cdadf09fb4ec6"></a>
## `udp_connect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB to be connected with remote address ipaddr and port. |
| `ipaddr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | remote IP address to connect with. |
| `port` | `c.u16_t` | remote UDP port to connect with. |

```c
err_t udp_connect ( struct udp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Result:** lwIP error code

ipaddr & port are expected to be in the same byte order as in the pcb.

The udp pcb is bound to a random local port if not already bound.

see: udp_disconnect()

**Call shape [`udp_connect`](../net.lm2#L19533):**

```lm2
net\lwip\udp_connect(input_pcb input_ipaddr input_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1060](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1060) · [udp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L125)


<a id="method-capi_2bf2071efba9a608"></a>
## `udp_debug_print`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `udphdr` | `c.lmx_control_extra_lwip_struct_udp_hdr_9d3e1f66b8` | pointer to the udp header in memory. |

```c
void udp_debug_print ( struct udp_hdr * udphdr )
```

Print UDP header information for debug purposes.

**Native result:** `void`.

**Call shape [`udp_debug_print`](../net.lm2#L16142):**

```lm2
net\lwip\udp_debug_print(input_udphdr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1305) · [udp.h:182](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L182)


<a id="method-capi_6c50bb06dc7e4bbf"></a>
## `udp_disconnect`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | the udp pcb to disconnect. |

```c
void udp_disconnect ( struct udp_pcb * pcb )
```

**Native result:** `void`.

**Call shape [`udp_disconnect`](../net.lm2#L16162):**

```lm2
net\lwip\udp_disconnect(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1125) · [udp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L127)


<a id="method-capi_01a3a4a6f191116d"></a>
## `udp_init`

### Arguments

No arguments.

```c
void udp_init ( void )
```

Initialize this module.

**Native result:** `void`.

**Call shape [`udp_init`](../net.lm2#L20898):**

```lm2
net\lwip\udp_init()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [udp.c:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L83) · [udp.h:165](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L165)


<a id="method-capi_f0d4ff27fdfa45a1"></a>
## `udp_input`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | pbuf to be demultiplexed to a UDP PCB (p->payload pointing to the UDP header) |
| `inp` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | network interface on which the datagram was received. |

```c
void udp_input ( struct pbuf * p , struct netif * inp )
```

The following functions are the lower layer interface to UDP.

Process an incoming UDP datagram.

Given an incoming UDP datagram (as a chain of pbufs) this function
finds a corresponding UDP PCB and hands over the pbuf to the pcbs
recv function. If no pcb is found or the datagram is incorrect, the
pbuf is freed.

**Native result:** `void`.

**Call shape [`udp_input`](../net.lm2#L18796):**

```lm2
net\lwip\udp_input(input_p input_inp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:181](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L181) · [udp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L162) · [udp.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L163)


<a id="method-capi_4392af4e2680d76b"></a>
## `udp_netif_ip_addr_changed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `old_addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | IP address of the netif before change |
| `new_addr` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | IP address of the netif after change |

```c
void udp_netif_ip_addr_changed ( const ip_addr_t * old_addr , const ip_addr_t * new_addr )
```

This function is called from netif.c when address is changed

**Native result:** `void`.

**Call shape [`udp_netif_ip_addr_changed`](../net.lm2#L15493):**

```lm2
net\lwip\udp_netif_ip_addr_changed(input_old_addr input_new_addr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1283](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1283) · [udp.h:187](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L187)


<a id="method-capi_2e8dccff359f2ffa"></a>
## `udp_new`

### Arguments

No arguments.

```c
struct udp_pcb * udp_new ( void )
```

The following functions is the application layer interface to the UDP code.

**Native result:** `struct udp_pcb *`.

**Call shape [`udp_new`](../net.lm2#L20657):**

```lm2
net\lwip\udp_new()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [udp.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L117) · [udp.h:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L119)


<a id="method-capi_f7d722e3de73a1e6"></a>
## `udp_new_ip_type`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `type` | `c.u8_t` | IP address type, see `lwip_ip_addr_type` definitions. If you want to listen to IPv4 and IPv6 (dual-stack) packets, supply `IPADDR_TYPE_ANY` as argument and bind to `IP_ANY_TYPE`. |

```c
struct udp_pcb * udp_new_ip_type ( u8_t type )
```

**Result:** The UDP PCB which was created. NULL if the PCB data structure
could not be allocated.

see: udp_remove()

**Call shape [`udp_new_ip_type`](../net.lm2#L16369):**

```lm2
net\lwip\udp_new_ip_type(input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1249](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1249) · [udp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L120)


<a id="method-capi_e558485fcdcbeccc"></a>
## `udp_recv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | the pcb for which to set the recv callback |
| `recv` | `c.udp_recv_fn` | function pointer of the callback function |
| `recv_arg` | `@` | additional argument to pass to the callback function |

```c
void udp_recv ( struct udp_pcb * pcb , udp_recv_fn recv , void * recv_arg )
```

**Native result:** `void`.

**Call shape [`udp_recv`](../net.lm2#L19715):**

```lm2
net\lwip\udp_recv(input_pcb input_recv input_recv_arg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1155](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1155) · [udp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L128)


<a id="method-capi_e8ab36ff27849b98"></a>
## `udp_remove`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB to be removed. The PCB is removed from the list of UDP PCB's and the data structure is freed from memory. |

```c
void udp_remove ( struct udp_pcb * pcb )
```

**Native result:** `void`.

see: udp_new()

**Call shape [`udp_remove`](../net.lm2#L16168):**

```lm2
net\lwip\udp_remove(input_pcb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:1176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1176) · [udp.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L121)


<a id="method-capi_fba1e764bd9b8982"></a>
## `udp_send`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB used to send the data. |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbuf's to be sent.  The datagram will be sent to the current remote_ip & remote_port stored in pcb. If the pcb is not bound to a port, it will automatically be bound to a random port. |

```c
err_t udp_send ( struct udp_pcb * pcb , struct pbuf * p )
```

**Result:** lwIP error code.
- ERR_OK. Successful. No error occurred.
- ERR_MEM. Out of memory.
- ERR_RTE. Could not find route to destination address.
- ERR_VAL. No PCB or PCB is dual-stack
- More errors could be returned by lower protocol layers.

see: udp_disconnect() udp_sendto()

**Call shape [`udp_send`](../net.lm2#L19603):**

```lm2
net\lwip\udp_send(input_pcb input_p)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L448) · [udp.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L138)


<a id="method-capi_e8cdb8831a351295"></a>
## `udp_send_chksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `have_chksum` | `c.u8_t` | — |
| `chksum` | `c.u16_t` | — |

```c
err_t udp_send_chksum ( struct udp_pcb * pcb , struct pbuf * p , u8_t have_chksum , u16_t chksum )
```

**Native result:** `err_t`.

**Call shape [`udp_send_chksum`](../net.lm2#L19587):**

```lm2
net\lwip\udp_send_chksum(input_pcb input_p input_have_chksum input_chksum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.h:148](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L148)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_12c93c42cc5730e9"></a>
## `udp_sendto`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB used to send the data. |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbuf's to be sent. |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | Destination IP address. |
| `dst_port` | `c.u16_t` | Destination UDP port.  dst_ip & dst_port are expected to be in the same byte order as in the pcb.  If the PCB already has a remote address association, it will be restored after the data is sent. |

```c
err_t udp_sendto ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port )
```

**Result:** lwIP error code (@see udp_send for possible error codes)

see: udp_disconnect() udp_send()

**Call shape [`udp_sendto`](../net.lm2#L19571):**

```lm2
net\lwip\udp_sendto(input_pcb input_p input_dst_ip input_dst_port)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:504](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L504) · [udp.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L136)


<a id="method-capi_d5b6ee42e005a972"></a>
## `udp_sendto_chksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `dst_port` | `c.u16_t` | — |
| `have_chksum` | `c.u8_t` | — |
| `chksum` | `c.u16_t` | — |

```c
err_t udp_sendto_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , u8_t have_chksum , u16_t chksum )
```

**Native result:** `err_t`.

**Call shape [`udp_sendto_chksum`](../net.lm2#L19634):**

```lm2
net\lwip\udp_sendto_chksum(input_pcb input_p input_dst_ip input_dst_port input_have_chksum input_chksum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L145)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_705dcf3a60ad77b5"></a>
## `udp_sendto_if`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | UDP PCB used to send the data. |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | chain of pbuf's to be sent. |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | Destination IP address. |
| `dst_port` | `c.u16_t` | Destination UDP port. |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | the netif used for sending.  dst_ip & dst_port are expected to be in the same byte order as in the pcb. |

```c
err_t udp_sendto_if ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif )
```

**Result:** lwIP error code (@see udp_send for possible error codes)

see: udp_disconnect() udp_send()

**Call shape [`udp_sendto_if`](../net.lm2#L19553):**

```lm2
net\lwip\udp_sendto_if(input_pcb input_p input_dst_ip input_dst_port input_netif)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L606) · [udp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L130)


<a id="method-capi_2d2902bc5ddf8dad"></a>
## `udp_sendto_if_chksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `dst_port` | `c.u16_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `have_chksum` | `c.u8_t` | — |
| `chksum` | `c.u16_t` | — |

```c
err_t udp_sendto_if_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , u8_t have_chksum , u16_t chksum )
```

Same as udp_sendto_if(), but with checksum

**Native result:** `err_t`.

**Call shape [`udp_sendto_if_chksum`](../net.lm2#L19657):**

```lm2
net\lwip\udp_sendto_if_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L634) · [udp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L141)


<a id="method-capi_114f3e69e2b9cf65"></a>
## `udp_sendto_if_src`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `dst_port` | `c.u16_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `src_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |

```c
err_t udp_sendto_if_src ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , const ip_addr_t * src_ip )
```

**Native result:** `err_t`.

**Call shape [`udp_sendto_if_src`](../net.lm2#L19677):**

```lm2
net\lwip\udp_sendto_if_src(input_pcb input_p input_dst_ip input_dst_port input_netif input_src_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.h:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L133)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e4081ea1c771b898"></a>
## `udp_sendto_if_src_chksum`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pcb` | `c.lmx_control_extra_lwip_struct_udp_pcb_1895631cae` | — |
| `p` | `c.lmx_control_extra_lwip_struct_pbuf_27494c6528` | — |
| `dst_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |
| `dst_port` | `c.u16_t` | — |
| `netif` | `c.lmx_control_extra_lwip_struct_netif_9c772b1e51` | — |
| `have_chksum` | `c.u8_t` | — |
| `chksum` | `c.u16_t` | — |
| `src_ip` | `c.lmx_control_extra_lwip_readonly_ip_addr_t_4c61b12d54` | — |

```c
err_t udp_sendto_if_src_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , u8_t have_chksum , u16_t chksum , const ip_addr_t * src_ip )
```

Same as udp_sendto_if_src(), but with checksum

**Native result:** `err_t`.

**Call shape [`udp_sendto_if_src_chksum`](../net.lm2#L19702):**

```lm2
net\lwip\udp_sendto_if_src_chksum(input_pcb input_p input_dst_ip input_dst_port input_netif input_have_chksum input_chksum input_src_ip)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [udp.c:709](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L709) · [udp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L150)
