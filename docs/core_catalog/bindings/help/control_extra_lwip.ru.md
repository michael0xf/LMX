# control_extra:lwip — справка по методам

Закреплённая версия исходников: `2.2.2 development snapshot (header 2.2.2, exact commit below)`. Лицензия: BSD-3-Clause; в необходимом ppp_impl.h также сохранено разрешительное уведомление MBSI/Global Election Systems.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

<a id="method-capi_907798970a2bc82c"></a>
## `acd_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором запускается клиент acd |
| `acd` | `struct acd *` | модуль acd, который нужно добавить в список |
| `acd_conflict_callback` | `acd_conflict_callback_t` | callback, который будет вызван, когда доступна информация о конфликте |

```c
err_t acd_add ( struct netif * netif , struct acd * acd , acd_conflict_callback_t acd_conflict_callback )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\acd_add(netif := input_netif; acd := input_acd; acd_conflict_callback := input_acd_conflict_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L107) · [acd.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L92)


<a id="method-capi_42f66d3a4f6f2ddd"></a>
## `acd_arp_reply`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс для обработки переменного тока |
| `hdr` | `struct etharp_hdr *` | Входящий packet ARP |

```c
void acd_arp_reply ( struct netif * netif , struct etharp_hdr * hdr )
```

Обрабатывает каждый входящий packet ARP, вызываемый etharp_input().

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\acd_arp_reply(netif := input_netif; hdr := input_hdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L369) · [acd.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L97)


<a id="method-capi_a0bb2cacd2331a24"></a>
## `acd_netif_ip_addr_changed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором меняется адрес |
| `old_addr` | `const ip_addr_t *` | старый IP-адрес |
| `new_addr` | `const ip_addr_t *` | новый IP-адрес |

```c
void acd_netif_ip_addr_changed ( struct netif * netif , const ip_addr_t * old_addr , const ip_addr_t * new_addr )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\acd_netif_ip_addr_changed(netif := input_netif; old_addr := input_old_addr; new_addr := input_new_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:516](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L516) · [acd.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L100)


<a id="method-capi_395fb0360b2dee01"></a>
## `acd_network_changed_link_down`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс для информирования клиентов ACD |

```c
void acd_network_changed_link_down ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\acd_network_changed_link_down(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L220) · [acd.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L99)


<a id="method-capi_2299749bf298ca43"></a>
## `acd_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, из которого нужно удалить клиент acd |
| `acd` | `struct acd *` | модуль acd нужно удалить из списка |

```c
void acd_remove ( struct netif * netif , struct acd * acd )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\acd_remove(netif := input_netif; acd := input_acd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L144) · [acd.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L94)


<a id="method-capi_d3f90e1c08523466"></a>
## `acd_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором запускается клиент acd |
| `acd` | `struct acd *` | модуль acd для начала |
| `ipaddr` | `ip4_addr_t` | IP-адрес для выполнения acd |

```c
err_t acd_start ( struct netif * netif , struct acd * acd , ip4_addr_t ipaddr )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\acd_start(netif := input_netif; acd := input_acd; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:173](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L173) · [acd.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L95)


<a id="method-capi_2eb24ef827204025"></a>
## `acd_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `acd` | `struct acd *` | модуль acd для остановки |

```c
err_t acd_stop ( struct acd * acd )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\acd_stop(acd := input_acd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [acd.c:203](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L203) · [acd.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L96)


<a id="method-capi_e1a2e1ecd5a902fc"></a>
## `acd_tmr`

### Аргументы

Без аргументов.

```c
void acd_tmr ( void )
```

Должен вызываться в цикле каждые ACD_TMR_INTERVAL миллисекунды.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\acd_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [acd.c:236](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/acd.c#L236) · [acd.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/acd.h#L98)


<a id="method-capi_167970078aaf6999"></a>
## `altcp_abort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
void altcp_abort ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_abort(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L110) · [altcp.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L113)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f020501eaabe05d"></a>
## `altcp_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `accept` | `altcp_accept_fn` | Параметр исходного C-объявления. |

```c
void altcp_accept ( struct altcp_pcb * conn , altcp_accept_fn accept )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_accept(conn := input_conn; accept := input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0f97c9adcfdb664f"></a>
## `altcp_arg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
void altcp_arg ( struct altcp_pcb * conn , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_arg(conn := input_conn; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L96)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fdadd654df4e5d43"></a>
## `altcp_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `ipaddr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t altcp_bind ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_bind(conn := input_conn; ipaddr := input_ipaddr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2dcb09b6ef6eac08"></a>
## `altcp_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
err_t altcp_close ( struct altcp_pcb * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_close(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_51a31c8238bd0213"></a>
## `altcp_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `ipaddr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t` | Параметр исходного C-объявления. |
| `connected` | `altcp_connected_fn` | Параметр исходного C-объявления. |

```c
err_t altcp_connect ( struct altcp_pcb * conn , const ip_addr_t * ipaddr , u16_t port , altcp_connected_fn connected )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_connect(conn := input_conn; ipaddr := input_ipaddr; port := input_port; connected := input_connected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_04a861666ad9b0a6"></a>
## `altcp_dbg_get_tcp_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
enum tcp_state altcp_dbg_get_tcp_state ( struct altcp_pcb * conn )
```

**Native result:** `enum tcp_state`.

**Форма вызова:**

```lm2
net\lwip\altcp_dbg_get_tcp_state(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:139](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L139)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f16ba25514e1c52c"></a>
## `altcp_err`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `err` | `altcp_err_fn` | Параметр исходного C-объявления. |

```c
void altcp_err ( struct altcp_pcb * conn , altcp_err_fn err )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_err(conn := input_conn; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7c2db486cf08a3d6"></a>
## `altcp_get_ip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `local` | `int` | Параметр исходного C-объявления. |

```c
ip_addr_t * altcp_get_ip ( struct altcp_pcb * conn , int local )
```

**Native result:** `ip_addr_t *`.

**Форма вызова:**

```lm2
net\lwip\altcp_get_ip(conn := input_conn; local := input_local)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L130)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8942f3793bee5799"></a>
## `altcp_get_port`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `local` | `int` | Параметр исходного C-объявления. |

```c
u16_t altcp_get_port ( struct altcp_pcb * conn , int local )
```

**Native result:** `u16_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_get_port(conn := input_conn; local := input_local)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L131)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2020d0728e621c37"></a>
## `altcp_get_tcp_addrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `local` | `int` | Параметр исходного C-объявления. |
| `addr` | `ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t *` | Параметр исходного C-объявления. |

```c
err_t altcp_get_tcp_addrinfo ( struct altcp_pcb * conn , int local , ip_addr_t * addr , u16_t * port )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_get_tcp_addrinfo(conn := input_conn; local := input_local; addr := input_addr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ba2dc85393650ee"></a>
## `altcp_keepalive_disable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
void altcp_keepalive_disable ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_keepalive_disable(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L134)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_79dea38efad403ff"></a>
## `altcp_keepalive_enable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `idle` | `u32_t` | Параметр исходного C-объявления. |
| `intvl` | `u32_t` | Параметр исходного C-объявления. |
| `count` | `u32_t` | Параметр исходного C-объявления. |

```c
void altcp_keepalive_enable ( struct altcp_pcb * conn , u32_t idle , u32_t intvl , u32_t count )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_keepalive_enable(conn := input_conn; idle := input_idle; intvl := input_intvl; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L135)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1680056830f5a33b"></a>
## `altcp_listen_with_backlog_and_err`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `backlog` | `u8_t` | Параметр исходного C-объявления. |
| `err` | `err_t *` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_listen_with_backlog_and_err ( struct altcp_pcb * conn , u8_t backlog , err_t * err )
```

вернуть conn для совместимости исходного кода только с callback tcp API

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_listen_with_backlog_and_err(conn := input_conn; backlog := input_backlog; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L107) · [altcp.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L108)


<a id="method-capi_5a1247b9785f4a26"></a>
## `altcp_mss`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
u16_t altcp_mss ( struct altcp_pcb * conn )
```

**Native result:** `u16_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_mss(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L120)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d8102c8048c13c5"></a>
## `altcp_nagle_disable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
void altcp_nagle_disable ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_nagle_disable(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46f0d3c5cfa264c9"></a>
## `altcp_nagle_disabled`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
int altcp_nagle_disabled ( struct altcp_pcb * conn )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\altcp_nagle_disabled(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c2bc8e6992499cee"></a>
## `altcp_nagle_enable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
void altcp_nagle_enable ( struct altcp_pcb * conn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_nagle_enable(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L124)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5bb4ba2351bcba2"></a>
## `altcp_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator` | `altcp_allocator_t *` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_new ( altcp_allocator_t * allocator )
```

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_new(allocator := input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ced041dcf99e7942"></a>
## `altcp_new_ip6`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator` | `altcp_allocator_t *` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_new_ip6 ( altcp_allocator_t * allocator )
```

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_new_ip6(allocator := input_allocator)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_96829722bed9bbcf"></a>
## `altcp_new_ip_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `allocator` | `altcp_allocator_t *` | function распределения и argument |
| `ip_type` | `u8_t` | IP версия печатной платы (`lwip_ip_addr_type`) |

```c
struct altcp_pcb * altcp_new_ip_type ( altcp_allocator_t * allocator , u8_t ip_type )
```

**Результат:** новый altcp_pcb или NULL при ошибке

**Форма вызова:**

```lm2
net\lwip\altcp_new_ip_type(allocator := input_allocator; ip_type := input_ip_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.c:179](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp.c#L179) · [altcp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L94)


<a id="method-capi_b346c0c084de2565"></a>
## `altcp_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
err_t altcp_output ( struct altcp_pcb * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_output(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_63952b9367d7a40f"></a>
## `altcp_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `poll` | `altcp_poll_fn` | Параметр исходного C-объявления. |
| `interval` | `u8_t` | Параметр исходного C-объявления. |

```c
void altcp_poll ( struct altcp_pcb * conn , altcp_poll_fn poll , u8_t interval )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_poll(conn := input_conn; poll := input_poll; interval := input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e316a7508634b75e"></a>
## `altcp_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `recv` | `altcp_recv_fn` | Параметр исходного C-объявления. |

```c
void altcp_recv ( struct altcp_pcb * conn , altcp_recv_fn recv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_recv(conn := input_conn; recv := input_recv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L98)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3f201bac1556e16"></a>
## `altcp_recved`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `len` | `u16_t` | Параметр исходного C-объявления. |

```c
void altcp_recved ( struct altcp_pcb * conn , u16_t len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_recved(conn := input_conn; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L103)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_dadb840479cc1027"></a>
## `altcp_sent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `sent` | `altcp_sent_fn` | Параметр исходного C-объявления. |

```c
void altcp_sent ( struct altcp_pcb * conn , altcp_sent_fn sent )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_sent(conn := input_conn; sent := input_sent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L99)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9bfef7abf43a54bc"></a>
## `altcp_setprio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `prio` | `u8_t` | Параметр исходного C-объявления. |

```c
void altcp_setprio ( struct altcp_pcb * conn , u8_t prio )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_setprio(conn := input_conn; prio := input_prio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cfb052e9019c2c0a"></a>
## `altcp_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `shut_rx` | `int` | Параметр исходного C-объявления. |
| `shut_tx` | `int` | Параметр исходного C-объявления. |

```c
err_t altcp_shutdown ( struct altcp_pcb * conn , int shut_rx , int shut_tx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_shutdown(conn := input_conn; shut_rx := input_shut_rx; shut_tx := input_shut_tx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L115)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1f656585165371d2"></a>
## `altcp_sndbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
u16_t altcp_sndbuf ( struct altcp_pcb * conn )
```

**Native result:** `u16_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_sndbuf(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L121)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bad06242905a6e43"></a>
## `altcp_sndqueuelen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
u16_t altcp_sndqueuelen ( struct altcp_pcb * conn )
```

**Native result:** `u16_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_sndqueuelen(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a0d65f43bbf912e9"></a>
## `altcp_tcp_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `void *` | Параметр исходного C-объявления. |
| `ip_type` | `u8_t` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_tcp_alloc ( void * arg , u8_t ip_type )
```

function allocator altcp_tcp соответствует `altcp_allocator_t` / `altcp_new`.

pointer arg не используется для TCP.

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tcp_alloc(arg := input_arg; ip_type := input_ip_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tcp.c:213](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_tcp.c#L213) · [altcp_tcp.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L61)


<a id="method-capi_49cb346d6be17ac1"></a>
## `altcp_tcp_new_ip_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip_type` | `u8_t` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_tcp_new_ip_type ( u8_t ip_type )
```

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tcp_new_ip_type(ip_type := input_ip_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tcp.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e51a3601d56b689a"></a>
## `altcp_tcp_wrap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tpcb` | `struct tcp_pcb *` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_tcp_wrap ( struct tcp_pcb * tpcb )
```

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tcp_wrap(tpcb := input_tpcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tcp.h:64](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tcp.h#L64)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ccbf318900e82b72"></a>
## `altcp_tls_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `void *` | Параметр исходного C-объявления. |
| `ip_type` | `u8_t` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_tls_alloc ( void * arg , u8_t ip_type )
```

altcp_allocator_t / `altcp_new`. 'arg'  должен содержать структуру altcp_tls_config *.

Эта стандартная function allocator создает плату altcp для TLS поверх TCP.

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_alloc(arg := input_arg; ip_type := input_ip_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_alloc.c:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_alloc.c#L77) · [altcp_tls.h:139](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L139) · [altcp_tls.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L145)


<a id="method-capi_d6f4dec4153c00cf"></a>
## `altcp_tls_config_server_add_privkey_cert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `struct altcp_tls_config *` | Параметр исходного C-объявления. |
| `privkey` | `const u8_t *` | Параметр исходного C-объявления. |
| `privkey_len` | `size_t` | Параметр исходного C-объявления. |
| `privkey_pass` | `const u8_t *` | Параметр исходного C-объявления. |
| `privkey_pass_len` | `size_t` | Параметр исходного C-объявления. |
| `cert` | `const u8_t *` | Параметр исходного C-объявления. |
| `cert_len` | `size_t` | Параметр исходного C-объявления. |

```c
err_t altcp_tls_config_server_add_privkey_cert ( struct altcp_tls_config * config , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_config_server_add_privkey_cert(config := input_config; privkey := input_privkey; privkey_len := input_privkey_len; privkey_pass := input_privkey_pass; privkey_pass_len := input_privkey_pass_len; cert := input_cert; cert_len := input_cert_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L75) · [altcp_tls.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1eda2fe7a4e9d468"></a>
## `altcp_tls_configure_alpn_protocols`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conf` | `struct altcp_tls_config *` | Параметр исходного C-объявления. |
| `protos` | `const char * *` | Параметр исходного C-объявления. |

```c
int altcp_tls_configure_alpn_protocols ( struct altcp_tls_config * conf , const char * * protos )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_configure_alpn_protocols(conf := input_conf; protos := input_protos)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L104) · [altcp_tls.h:111](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L111)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d84052a48628292d"></a>
## `altcp_tls_context`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
void * altcp_tls_context ( struct altcp_pcb * conn )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_context(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L147) · [altcp_tls.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L151)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fcefb326e4b4cf56"></a>
## `altcp_tls_create_config_client`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cert` | `const u8_t *` | Параметр исходного C-объявления. |
| `cert_len` | `size_t` | Параметр исходного C-объявления. |

```c
struct altcp_tls_config * altcp_tls_create_config_client ( const u8_t * cert , size_t cert_len )
```

**Native result:** `struct altcp_tls_config *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_create_config_client(cert := input_cert; cert_len := input_cert_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L92) · [altcp_tls.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L95)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0829e8439f9b638c"></a>
## `altcp_tls_create_config_client_2wayauth`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ca` | `const u8_t *` | Параметр исходного C-объявления. |
| `ca_len` | `size_t` | Параметр исходного C-объявления. |
| `privkey` | `const u8_t *` | Параметр исходного C-объявления. |
| `privkey_len` | `size_t` | Параметр исходного C-объявления. |
| `privkey_pass` | `const u8_t *` | Параметр исходного C-объявления. |
| `privkey_pass_len` | `size_t` | Параметр исходного C-объявления. |
| `cert` | `const u8_t *` | Параметр исходного C-объявления. |
| `cert_len` | `size_t` | Параметр исходного C-объявления. |

```c
struct altcp_tls_config * altcp_tls_create_config_client_2wayauth ( const u8_t * ca , size_t ca_len , const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

**Native result:** `struct altcp_tls_config *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_create_config_client_2wayauth(ca := input_ca; ca_len := input_ca_len; privkey := input_privkey; privkey_len := input_privkey_len; privkey_pass := input_privkey_pass; privkey_pass_len := input_privkey_pass_len; cert := input_cert; cert_len := input_cert_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L97) · [altcp_tls.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6bf686c183d2aad"></a>
## `altcp_tls_create_config_server`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cert_count` | `u8_t` | Параметр исходного C-объявления. |

```c
struct altcp_tls_config * altcp_tls_create_config_server ( u8_t cert_count )
```

**Native result:** `struct altcp_tls_config *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_create_config_server(cert_count := input_cert_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L70) · [altcp_tls.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39413472d0a59ea1"></a>
## `altcp_tls_create_config_server_privkey_cert`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `privkey` | `const u8_t *` | Параметр исходного C-объявления. |
| `privkey_len` | `size_t` | Параметр исходного C-объявления. |
| `privkey_pass` | `const u8_t *` | Параметр исходного C-объявления. |
| `privkey_pass_len` | `size_t` | Параметр исходного C-объявления. |
| `cert` | `const u8_t *` | Параметр исходного C-объявления. |
| `cert_len` | `size_t` | Параметр исходного C-объявления. |

```c
struct altcp_tls_config * altcp_tls_create_config_server_privkey_cert ( const u8_t * privkey , size_t privkey_len , const u8_t * privkey_pass , size_t privkey_pass_len , const u8_t * cert , size_t cert_len )
```

altcp_tls_config_server_add_privkey_cert)

**Native result:** `struct altcp_tls_config *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_create_config_server_privkey_cert(privkey := input_privkey; privkey_len := input_privkey_len; privkey_pass := input_privkey_pass; privkey_pass_len := input_privkey_pass_len; cert := input_cert; cert_len := input_cert_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L83) · [altcp_tls.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L88)


<a id="method-capi_d2c8dc56eaa9a276"></a>
## `altcp_tls_free_config`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conf` | `struct altcp_tls_config *` | Параметр исходного C-объявления. |

```c
void altcp_tls_free_config ( struct altcp_tls_config * conf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_free_config(conf := input_conf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L113) · [altcp_tls.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_761a3fc95ad5e325"></a>
## `altcp_tls_free_entropy`

### Аргументы

Без аргументов.

```c
void altcp_tls_free_entropy ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_free_entropy()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [altcp_tls.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L118) · [altcp_tls.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L127)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f87be717a1d614d2"></a>
## `altcp_tls_free_session`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `struct altcp_tls_session *` | Параметр исходного C-объявления. |

```c
void altcp_tls_free_session ( struct altcp_tls_session * dest )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_free_session(dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:184](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L184) · [altcp_tls.h:188](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L188)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1ba81215c310ac0"></a>
## `altcp_tls_get_session`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `dest` | `struct altcp_tls_session *` | Параметр исходного C-объявления. |

```c
err_t altcp_tls_get_session ( struct altcp_pcb * conn , struct altcp_tls_session * dest )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_get_session(conn := input_conn; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:170](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L170) · [altcp_tls.h:175](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L175)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0881a614d35461ad"></a>
## `altcp_tls_init_session`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `struct altcp_tls_session *` | Параметр исходного C-объявления. |

```c
void altcp_tls_init_session ( struct altcp_tls_session * dest )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_init_session(dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:164](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L164) · [altcp_tls.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L168)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6dab84e2a4e7cda"></a>
## `altcp_tls_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `struct altcp_tls_config *` | Параметр исходного C-объявления. |
| `ip_type` | `u8_t` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_tls_new ( struct altcp_tls_config * config , u8_t ip_type )
```

Эта стандартная function allocator создает плату altcp для TLS поверх TCP.

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_new(config := input_config; ip_type := input_ip_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_alloc.c:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/altcp_alloc.c#L58) · [altcp_tls.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L134) · [altcp_tls.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L137)


<a id="method-capi_bd7fe033d1045c6b"></a>
## `altcp_tls_set_session`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `from` | `struct altcp_tls_session *` | Параметр исходного C-объявления. |

```c
err_t altcp_tls_set_session ( struct altcp_pcb * conn , struct altcp_tls_session * from )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_set_session(conn := input_conn; from := input_from)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:177](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L177) · [altcp_tls.h:182](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L182)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_feac1cc97b36d2fd"></a>
## `altcp_tls_wrap`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `config` | `struct altcp_tls_config *` | Параметр исходного C-объявления. |
| `inner_pcb` | `struct altcp_pcb *` | Параметр исходного C-объявления. |

```c
struct altcp_pcb * altcp_tls_wrap ( struct altcp_tls_config * config , struct altcp_pcb * inner_pcb )
```

**Native result:** `struct altcp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\altcp_tls_wrap(config := input_config; inner_pcb := input_inner_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp_tls.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L129) · [altcp_tls.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp_tls.h#L132)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f11f601de3e57b6c"></a>
## `altcp_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct altcp_pcb *` | Параметр исходного C-объявления. |
| `dataptr` | `const void *` | Параметр исходного C-объявления. |
| `len` | `u16_t` | Параметр исходного C-объявления. |
| `apiflags` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t altcp_write ( struct altcp_pcb * conn , const void * dataptr , u16_t len , u8_t apiflags )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\altcp_write(conn := input_conn; dataptr := input_dataptr; len := input_len; apiflags := input_apiflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [altcp.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/altcp.h#L117)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f1e41b6874cf469f"></a>
## `autoip_accept_packet`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `addr` | `const ip4_addr_t *` | Параметр исходного C-объявления. |

```c
u8_t autoip_accept_packet ( struct netif * netif , const ip4_addr_t * addr )
```

для внутреннего использования lwIP с помощью ip4.c

**Native result:** `u8_t`.

**Форма вызова:**

```lm2
net\lwip\autoip_accept_packet(netif := input_netif; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L79) · [autoip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L80)


<a id="method-capi_f66c684f6afeff86"></a>
## `autoip_network_changed_link_down`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void autoip_network_changed_link_down ( struct netif * netif )
```

Обработать возможное изменение конфигурации сети: соединение отключено.

Если настроен адрес AutoIP и AutoIP взаимодействует с DHCP, остановите модуль autoip. Когда ссылка поднимается, мы не хотим, чтобы модуль autoip запускался снова. DHCP при необходимости инициирует autoip.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\autoip_network_changed_link_down(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L315) · [autoip.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L76)


<a id="method-capi_ab92322c56f6b8b1"></a>
## `autoip_network_changed_link_up`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void autoip_network_changed_link_up ( struct netif * netif )
```

Обработать возможное изменение конфигурации сети: подключиться

Если настроен адрес AutoIP и AutoIP не взаимодействует с DHCP, начните поиск предыдущего адреса.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\autoip_network_changed_link_up(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L295) · [autoip.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L75)


<a id="method-capi_9f86d64a069be10a"></a>
## `autoip_remove_struct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, для которого нужно установить структуру autoip |

```c
void autoip_remove_struct ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\autoip_remove_struct(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L112) · [autoip.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L72)


<a id="method-capi_2a52ae5f6d71607f"></a>
## `autoip_set_struct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, для которого нужно установить структуру autoip |
| `autoip` | `struct autoip *` | (неинициализированная) структура autoip, выделенная приложением |

```c
void autoip_set_struct ( struct netif * netif , struct autoip * autoip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\autoip_set_struct(netif := input_netif; autoip := input_autoip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L89) · [autoip.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L71)


<a id="method-capi_118617fdabd5d75e"></a>
## `autoip_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором запускается клиент AutoIP |

```c
err_t autoip_start ( struct netif * netif )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\autoip_start(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:237](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L237) · [autoip.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L73)


<a id="method-capi_4ef8ea9ffeb8a5cb"></a>
## `autoip_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором останавливается клиент AutoIP |

```c
err_t autoip_stop ( struct netif * netif )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\autoip_stop(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L334) · [autoip.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L74)


<a id="method-capi_0973d5e144689de5"></a>
## `autoip_supplied_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | нетиф для проверки |

```c
u8_t autoip_supplied_address ( struct netif * netif )
```

проверьте, предоставил ли AutoIP netif->ip_addr

**Результат:** 1, если AutoIP предоставил netif->ip_addr (в противном случае укажите BOUND),
0

**Форма вызова:**

```lm2
net\lwip\autoip_supplied_address(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [autoip.c:356](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/autoip.c#L356) · [autoip.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/autoip.h#L77)


<a id="method-capi_e2da781a28557e8b"></a>
## `dhcp6_cleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, из которого нужно удалить структуру DHCP |

```c
void dhcp6_cleanup ( struct netif * netif )
```

Удалите структуру dhcp6, ранее установленную в netif, с помощью dhcp6_set_struct().

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_cleanup(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.c:197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L197) · [dhcp6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L77) · [dhcp6.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L79)


<a id="method-capi_f613129591c2b502"></a>
## `dhcp6_disable`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void dhcp6_disable ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_disable(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0a74f7ca5b43eb03"></a>
## `dhcp6_enable_stateful`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t dhcp6_enable_stateful ( struct netif * netif )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_enable_stateful(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.c:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L287) · [dhcp6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L81)


<a id="method-capi_a796aa71c1db6222"></a>
## `dhcp6_enable_stateless`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t dhcp6_enable_stateless ( struct netif * netif )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_enable_stateless(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_46104737c1e4af67"></a>
## `dhcp6_nd6_ra_trigger`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `managed_addr_config` | `u8_t` | Параметр исходного C-объявления. |
| `other_config` | `u8_t` | Параметр исходного C-объявления. |

```c
void dhcp6_nd6_ra_trigger ( struct netif * netif , u8_t managed_addr_config , u8_t other_config )
```

Эта function вызывается из модуля nd6 при получении сообщения RA. Она запускает запросы DHCPv6 (если включено).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_nd6_ra_trigger(netif := input_netif; managed_addr_config := input_managed_addr_config; other_config := input_other_config)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.c:582](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L582) · [dhcp6.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L87)


<a id="method-capi_c68fb5f378c3c7a5"></a>
## `dhcp6_set_ntp_servers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `num_ntp_servers` | `u8_t` | Параметр исходного C-объявления. |
| `ntp_server_addrs` | `const ip_addr_t *` | Параметр исходного C-объявления. |

```c
extern void dhcp6_set_ntp_servers ( u8_t num_ntp_servers , const ip_addr_t * ntp_server_addrs )
```

Эта function должна существовать, иначе говоря, для добавления предлагаемых серверов NTP в движок NTP (или SNTP). См. LWIP_DHCP6_MAX_NTP_SERVERS.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_set_ntp_servers(num_ntp_servers := input_num_ntp_servers; ntp_server_addrs := input_ntp_server_addrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L90) · [dhcp6.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L93)


<a id="method-capi_6a6878cced9053f1"></a>
## `dhcp6_set_struct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, для которого нужно установить структуру DHCP |
| `dhcp6` | `struct dhcp6 *` | (неинициализированная) структура dhcp6, выделенная приложением |

```c
void dhcp6_set_struct ( struct netif * netif , struct dhcp6 * dhcp6 )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_set_struct(netif := input_netif; dhcp6 := input_dhcp6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp6.c:176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L176) · [dhcp6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L76)


<a id="method-capi_e3c73f8aa70b0479"></a>
## `dhcp6_tmr`

### Аргументы

Без аргументов.

```c
void dhcp6_tmr ( void )
```

Обработка timeout DHCPv6 (эта function должна вызываться каждые 500 мс, см. `DHCP6_TIMER_MSECS`).

Ожидается, что сервер DHCPv6 ответит в течение короткого периода времени.
Этот таймер проверяет, истекло ли время ожидания ожидания запроса DHCPv6.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp6_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dhcp6.c:791](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/dhcp6.c#L791) · [dhcp6.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp6.h#L85)


<a id="method-capi_ed5e0240268671df"></a>
## `dhcp_cleanup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, из которого нужно удалить структуру DHCP |

```c
void dhcp_cleanup ( struct netif * netif )
```

Удалите структуру dhcp, ранее установленную в netif, с помощью dhcp_set_struct().

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_cleanup(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L772) · [dhcp.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L123) · [dhcp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L125)


<a id="method-capi_a53b589669814bf8"></a>
## `dhcp_coarse_tmr`

### Аргументы

Без аргументов.

```c
void dhcp_coarse_tmr ( void )
```

звонить каждую минуту

Таймер DHCP, который проверяет timeout продления/перепривязки аренды.
Должен вызываться раз в минуту (см. `DHCP_COARSE_TIMER_SECS`).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_coarse_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dhcp.c:505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L505) · [dhcp.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L135) · [dhcp.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L136)


<a id="method-capi_eacd092dbb91bfee"></a>
## `dhcp_fine_tmr`

### Аргументы

Без аргументов.

```c
void dhcp_fine_tmr ( void )
```

звонить каждые полсекунды

Обработка timeout транзакции DHCP (эта function должна вызываться каждые 500 мс, см. `DHCP_FINE_TIMER_MSECS`).

Ожидается, что сервер DHCP ответит в течение короткого периода времени.
Этот таймер проверяет, истекло ли timeout ожидающего запроса DHCP.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_fine_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dhcp.c:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L540) · [dhcp.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L137) · [dhcp.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L138)


<a id="method-capi_fe9b04d40546e076"></a>
## `dhcp_inform`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Сетевой интерфейс lwIP |

```c
void dhcp_inform ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_inform(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:884](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L884) · [dhcp.h:131](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L131)


<a id="method-capi_f2e1406464ca804f"></a>
## `dhcp_network_changed_link_up`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void dhcp_network_changed_link_up ( struct netif * netif )
```

Обработайте возможные изменения в конфигурации сети.

При этом происходит переход в состояние REBOOTING, чтобы убедиться, что текущий привязанный адрес все еще действителен.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_network_changed_link_up(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:933](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L933) · [dhcp.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L132)


<a id="method-capi_3e14345f8bf765d1"></a>
## `dhcp_release`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t dhcp_release ( struct netif * netif )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\dhcp_release(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L128)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd411715f7345edd"></a>
## `dhcp_release_and_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс |

```c
void dhcp_release_and_stop ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_release_and_stop(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:1319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1319) · [dhcp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L130)


<a id="method-capi_2fb3ee10a85a5f64"></a>
## `dhcp_renew`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, который должен продлить аренду |

```c
err_t dhcp_renew ( struct netif * netif )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\dhcp_renew(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:1151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1151) · [dhcp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L127)


<a id="method-capi_07d1c8f1ff2654e2"></a>
## `dhcp_set_ntp_servers`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `num_ntp_servers` | `u8_t` | Параметр исходного C-объявления. |
| `ntp_server_addrs` | `const ip4_addr_t *` | Параметр исходного C-объявления. |

```c
extern void dhcp_set_ntp_servers ( u8_t num_ntp_servers , const ip4_addr_t * ntp_server_addrs )
```

Эта function должна существовать, иначе говоря, для добавления предлагаемых серверов NTP в движок NTP (или SNTP). См. LWIP_DHCP_MAX_NTP_SERVERS.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_set_ntp_servers(num_ntp_servers := input_num_ntp_servers; ntp_server_addrs := input_ntp_server_addrs)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L141) · [dhcp.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L144)


<a id="method-capi_60c2f2e62bf4f5a9"></a>
## `dhcp_set_struct`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, для которого нужно установить структуру DHCP |
| `dhcp` | `struct dhcp *` | (неинициализированная) структура DHCP, выделенная приложением |

```c
void dhcp_set_struct ( struct netif * netif , struct dhcp * dhcp )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_set_struct(netif := input_netif; dhcp := input_dhcp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:748](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L748) · [dhcp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L122)


<a id="method-capi_6894b861e4d9b024"></a>
## `dhcp_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Сетевой интерфейс lwIP |

```c
err_t dhcp_start ( struct netif * netif )
```

**Результат:** error code lwIP
- ERR_OK - Нет ошибки
- ERR_MEM - Недостаточно memory

**Форма вызова:**

```lm2
net\lwip\dhcp_start(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:793](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L793) · [dhcp.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L126)


<a id="method-capi_bcf8de7c1f1bd33e"></a>
## `dhcp_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void dhcp_stop ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dhcp_stop(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.h:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L129)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_93dbb5f406e9aa92"></a>
## `dhcp_supplied_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `const struct netif *` | нетиф для проверки |

```c
u8_t dhcp_supplied_address ( const struct netif * netif )
```

проверьте, предоставил ли DHCP netif->ip_addr

**Результат:** 1, если DHCP предоставил netif->ip_addr (в противном случае указывается BOUND или RENEWING),
0

**Форма вызова:**

```lm2
net\lwip\dhcp_supplied_address(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dhcp.c:1993](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/dhcp.c#L1993) · [dhcp.h:134](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dhcp.h#L134)


<a id="method-capi_e4f7865d3416b5a8"></a>
## `dns_gethostbyname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hostname` | `const char *` | имя хоста, которое должно быть запрошено |
| `addr` | `ip_addr_t *` | pointer на ip_addr_t, где хранить адрес, если он уже кэширован в dns_table (действителен только в том случае, если возвращается ERR_OK!) |
| `found` | `dns_found_callback` | callback, которая будет вызываться в случае успеха, сбоя или timeout (только если возвращается ERR_INPROGRESS!) |
| `callback_arg` | `void *` | argument для передачи в callback |

```c
err_t dns_gethostbyname ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg )
```

**Результат:** код возврата err_t.

**Форма вызова:**

```lm2
net\lwip\dns_gethostbyname(hostname := input_hostname; addr := input_addr; found := input_found; callback_arg := input_callback_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:1528](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L1528) · [dns.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L109)


<a id="method-capi_5cff9e259752b40c"></a>
## `dns_gethostbyname_addrtype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hostname` | `const char *` | имя хоста, которое должно быть запрошено |
| `addr` | `ip_addr_t *` | pointer на ip_addr_t, где хранить адрес, если он уже кэширован в dns_table (действителен только в том случае, если возвращается ERR_OK!) |
| `found` | `dns_found_callback` | callback, которая будет вызываться в случае успеха, сбоя или timeout (только если возвращается ERR_INPROGRESS!) |
| `callback_arg` | `void *` | argument для передачи в callback |
| `dns_addrtype` | `u8_t` | - LWIP_DNS_ADDRTYPE_IPV4_IPV6: сначала попробуйте разрешить IPv4, попробуйте IPv6, если не удается только IPv4. - LWIP_DNS_ADDRTYPE_IPV6_IPV4: сначала попробуйте разрешить IPv6, попробуйте IPv4, если не удается, только IPv6. - LWIP_DNS_ADDRTYPE_IPV4: попробуйте разрешить только IPv4. - LWIP_DNS_ADDRTYPE_IPV6: попробуйте разрешить только IPv6. |

```c
err_t dns_gethostbyname_addrtype ( const char * hostname , ip_addr_t * addr , dns_found_callback found , void * callback_arg , u8_t dns_addrtype )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\dns_gethostbyname_addrtype(hostname := input_hostname; addr := input_addr; found := input_found; callback_arg := input_callback_arg; dns_addrtype := input_dns_addrtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:1555](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L1555) · [dns.h:111](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L111)


<a id="method-capi_4e688b14f5cd2869"></a>
## `dns_getserver`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `numdns` | `u8_t` | index сервера DNS |

```c
const ip_addr_t * dns_getserver ( u8_t numdns )
```

**Результат:** IP адрес индексируемого сервера DNS или "ip_addr_any", если сервер DNS не настроен.

**Форма вызова:**

```lm2
net\lwip\dns_getserver(numdns := input_numdns)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:372](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L372) · [dns.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L108)


<a id="method-capi_f83a60215cff8134"></a>
## `dns_init`

### Аргументы

Без аргументов.

```c
void dns_init ( void )
```

Инициализируйте преобразователь: настройте плату UDP и настройте сервер по умолчанию (если установлен DNS_SERVER_ADDRESS).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dns_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dns.c:310](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L310) · [dns.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L105)


<a id="method-capi_c76984ec56aba2ed"></a>
## `dns_local_addhost`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hostname` | `const char *` | имя хоста новой записи |
| `addr` | `const ip_addr_t *` | IP адрес новой записи |

```c
err_t dns_local_addhost ( const char * hostname , const ip_addr_t * addr )
```

**Результат:** ERR_OK в случае успеха или ERR_MEM в случае ошибки memory.

**Форма вызова:**

```lm2
net\lwip\dns_local_addhost(hostname := input_hostname; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:567](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L567) · [dns.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L121)


<a id="method-capi_d73eb5cd155531fe"></a>
## `dns_local_iterate`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `iterator_fn` | `dns_found_callback` | function, которая вызывается для каждой записи в локальном списке хостов |
| `iterator_arg` | `void *` | Третий argument передан в iterator_fn |

```c
size_t dns_local_iterate ( dns_found_callback iterator_fn , void * iterator_arg )
```

**Результат:** количество записей в локальном списке хостов

**Форма вызова:**

```lm2
net\lwip\dns_local_iterate(iterator_fn := input_iterator_fn; iterator_arg := input_iterator_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:431](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L431) · [dns.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L117)


<a id="method-capi_8a623c2847d3d3d0"></a>
## `dns_local_lookup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hostname` | `const char *` | Имя хоста для поиска в локальном списке хостов |
| `addr` | `ip_addr_t *` | первый адрес IP для имени хоста в локальном списке хостов или IPADDR_NONE, если он не найден. |
| `dns_addrtype` | `u8_t` | - LWIP_DNS_ADDRTYPE_IPV4_IPV6: попробуйте разрешить IPv4 (внимание: здесь нет резервного варианта!) - LWIP_DNS_ADDRTYPE_IPV6_IPV4: попробуйте разрешить IPv6 (внимание: здесь нет резервного варианта!) - LWIP_DNS_ADDRTYPE_IPV4: попробуйте разрешить только IPv4. - LWIP_DNS_ADDRTYPE_IPV6: попробуйте разрешить только IPv6. |

```c
err_t dns_local_lookup ( const char * hostname , ip_addr_t * addr , u8_t dns_addrtype )
```

**Результат:** ERR_OK, если найден, ERR_ARG, если не найден.

**Форма вызова:**

```lm2
net\lwip\dns_local_lookup(hostname := input_hostname; addr := input_addr; dns_addrtype := input_dns_addrtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:463](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L463) · [dns.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L118)


<a id="method-capi_61c881fe49451eb9"></a>
## `dns_local_removehost`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `hostname` | `const char *` | имя хоста, записи которого должны быть удалены из локального списка хостов |
| `addr` | `const ip_addr_t *` | адрес, для которого записи должны быть удалены из локального списка хостов |

```c
int dns_local_removehost ( const char * hostname , const ip_addr_t * addr )
```

**Результат:** количество удаленных записей

**Форма вызова:**

```lm2
net\lwip\dns_local_removehost(hostname := input_hostname; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:530](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L530) · [dns.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L120)


<a id="method-capi_c4338fdbe8a7070d"></a>
## `dns_setserver`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `numdns` | `u8_t` | index устанавливаемого сервера DNS должен быть < DNS_MAX_SERVERS |
| `dnsserver` | `const ip_addr_t *` | IP адрес сервера DNS для установки |

```c
void dns_setserver ( u8_t numdns , const ip_addr_t * dnsserver )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dns_setserver(numdns := input_numdns; dnsserver := input_dnsserver)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [dns.c:353](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L353) · [dns.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L107)


<a id="method-capi_5c79c682a6d16b91"></a>
## `dns_tmr`

### Аргументы

Без аргументов.

```c
void dns_tmr ( void )
```

Таймер клиента преобразователя DNS обрабатывает повторные попытки и timeout и должен вызываться каждые миллисекунды DNS_TMR_INTERVAL (по умолчанию каждую секунду).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\dns_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [dns.c:390](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/dns.c#L390) · [dns.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/dns.h#L106)


<a id="method-capi_3e31f01f279eae09"></a>
## `err_to_errno`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `err_t` | Параметр исходного C-объявления. |

```c
int err_to_errno ( err_t err )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\err_to_errno(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [err.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/err.h#L110)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_312aaa78ceaf49e7"></a>
## `etharp_acd_announce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс lwip, на который следует отправить запрос |
| `ipaddr` | `const ip4_addr_t *` | адрес IP для объявления |

```c
err_t etharp_acd_announce ( struct netif * netif , const ip4_addr_t * ipaddr )
```

Отправьте packet запроса ARP, объявляющий ipaddr. Используется для отправки сообщений объявлений для обнаружения конфликта адресов.

**Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

**Форма вызова:**

```lm2
net\lwip\etharp_acd_announce(netif := input_netif; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1232) · [etharp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L93)


<a id="method-capi_c351bfc9cf71538d"></a>
## `etharp_acd_probe`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс lwip, на который следует отправить запрос |
| `ipaddr` | `const ip4_addr_t *` | адрес IP для проверки |

```c
err_t etharp_acd_probe ( struct netif * netif , const ip4_addr_t * ipaddr )
```

Отправьте packet запроса ARP для проверки ipaddr. Используется для отправки тестовых сообщений для обнаружения конфликта адресов.

**Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

**Форма вызова:**

```lm2
net\lwip\etharp_acd_probe(netif := input_netif; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:1214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1214) · [etharp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L92)


<a id="method-capi_8f2d4eb2ab8a59ca"></a>
## `etharp_add_static_entry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ipaddr` | `const ip4_addr_t *` | IP адрес для новой статической записи |
| `ethaddr` | `struct eth_addr *` | сетевой адрес для новой статической записи |

```c
err_t etharp_add_static_entry ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr )
```

Добавьте новую статическую запись в таблицу ARP. Если запись для указанного адреса IP существует, эта запись перезаписывается. Если packet поставлены в очередь по указанному адресу IP, они отправляются.

**Результат:** См. return value etharp_add_static_entry.

**Форма вызова:**

```lm2
net\lwip\etharp_add_static_entry(ipaddr := input_ipaddr; ethaddr := input_ethaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:495](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L495) · [etharp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L97)


<a id="method-capi_0ef08da96bd50972"></a>
## `etharp_cleanup_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | указывает на сетевой интерфейс |

```c
void etharp_cleanup_netif ( struct netif * netif )
```

Для сетевых интерфейсов Ethernet мы можем захотеть отправить "gratuitous ARP"; это packet ARP, отправленный узлом для того, чтобы заставить другие узлы спонтанно обновить запись в своем cache ARP. Из RFC 3220 "IP Mobility Support for IPv4"  раздела 4.6.

Удалите все записи таблицы ARP указанного netif.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\etharp_cleanup_netif(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:554](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L554) · [etharp.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L84) · [etharp.h:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L89)


<a id="method-capi_c3f08dbfcdbfa5b9"></a>
## `etharp_find_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | указывает на index интерфейса |
| `ipaddr` | `const ip4_addr_t *` | указывает на index адреса (сетевой порядок) IP |
| `eth_ret` | `struct eth_addr * *` | указывает на возврат pointer |
| `ip_ret` | `const ip4_addr_t * *` | указывает на возврат pointer |

```c
ssize_t etharp_find_addr ( struct netif * netif , const ip4_addr_t * ipaddr , struct eth_addr * * eth_ret , const ip4_addr_t * * ip_ret )
```

Находит (стабильную) пару адресов Ethernet/IP из таблицы ARP, используя интерфейс и index адреса IP.

**Результат:** index таблицы, если найден, -1 в противном случае

обратите внимание: address в таблице ARP указаны в сетевом порядке!

**Форма вызова:**

```lm2
net\lwip\etharp_find_addr(netif := input_netif; ipaddr := input_ipaddr; eth_ret := input_eth_ret; ip_ret := input_ip_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L572) · [etharp.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L78)


<a id="method-capi_40aea94f9effbf16"></a>
## `etharp_get_entry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `i` | `size_t` | номер записи от 0 до ARP_TABLE_SIZE |
| `ipaddr` | `ip4_addr_t * *` | return value: адрес IP |
| `netif` | `struct netif * *` | return value: указывает на интерфейс |
| `eth_ret` | `struct eth_addr * *` | return value: адрес ETH |

```c
int etharp_get_entry ( size_t i , ip4_addr_t * * ipaddr , struct netif * * netif , struct eth_addr * * eth_ret )
```

Возможность перебора стабильных записей таблицы ARP.

**Результат:** 1 для действительного index, 0 в противном случае.

**Форма вызова:**

```lm2
net\lwip\etharp_get_entry(i := input_i; ipaddr := input_ipaddr; netif := input_netif; eth_ret := input_eth_ret)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L603) · [etharp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L80)


<a id="method-capi_4e88d873d0be72e8"></a>
## `etharp_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet ARP, пришедший на netif. Освобождается этой function. |
| `netif` | `struct netif *` | Сетевой интерфейс lwIP, на который прибыл packet pbuf ARP. |

```c
void etharp_input ( struct pbuf * p , struct netif * netif )
```

Отвечает на запросы ARP к нам. После того как ARP ответит нам, добавьте запись в cache для отправки packet IP, находящихся в очереди. Обновляет cache с помощью отслеживаемых пар адресов.

Должен вызываться для входящих packet ARP. Эта function освобождает pbuf в argument.

**Native result:** `void`.

см.: pbuf_free()

**Форма вызова:**

```lm2
net\lwip\etharp_input(p := input_p; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:629](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L629) · [etharp.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L101)


<a id="method-capi_9899343a133ddb9c"></a>
## `etharp_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Сетевой интерфейс lwIP, на который будет отправлен packet IP. |
| `q` | `struct pbuf *` | Pbuf(ы), содержащие packet IP для отправки. |
| `ipaddr` | `const ip4_addr_t *` | IP адрес назначения packet. |

```c
err_t etharp_output ( struct netif * netif , struct pbuf * q , const ip4_addr_t * ipaddr )
```

Определите и заполните заголовок адреса Ethernet для исходящего packet IP.

Для многоадресной и широковещательной рассылки IP выбираются соответствующие address Ethernet, и packet передается по каналу.

Для одноадресных address packet передается в etharp_query(). В случае, если address IP находится за пределами локальной сети, используется address IP шлюза.

**Результат:** - ERR_RTE Нет маршрута к месту назначения (нет шлюза к внешним сетям) или type возвращаемого значения etharp_query() или ethernet_output().

**Форма вызова:**

```lm2
net\lwip\etharp_output(netif := input_netif; q := input_q; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:773](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L773) · [etharp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L81)


<a id="method-capi_cc883c437a424632"></a>
## `etharp_query`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Сетевой интерфейс lwIP, на котором необходимо запрашивать ipaddr. |
| `ipaddr` | `const ip4_addr_t *` | Адрес IP, который необходимо разрешить. |
| `q` | `struct pbuf *` | Если это не NULL, pbuf должен быть доставлен по адресу IP. q не освобождается этой function. |

```c
err_t etharp_query ( struct netif * netif , const ip4_addr_t * ipaddr , struct pbuf * q )
```

Отправьте запрос ARP для данного адреса IP и/или поставьте packet в queue.

Если адрес IP еще не был в cache, добавляется ожидающая запись в cache ARP и для данного адреса отправляется запрос ARP. packet ставится в очередь на этой записи.

Если адрес IP уже находился в cache, для данного адреса отправляется новый запрос ARP. packet ставится в очередь на этой записи.

Если адрес IP уже был стабилен в cache и передан packet, он отправляется напрямую, а запрос ARP не отправляется.

Если адрес IP уже стабилен в cache и packet не передан, отправляется запрос ARP.

**Результат:** - ERR_BUF Не удалось освободить место для заголовка Ethernet.
- ERR_MEM Аппаратный адрес неизвестен, и больше нет доступных записей ARP для запроса адреса или постановки packet в queue.
- ERR_MEM Не удалось поставить packet в queue из-за нехватки memory.
- ERR_RTE Нет маршрута до пункта назначения (нет шлюза во внешние сети).
- ERR_ARG Указан неодноадресный адрес, он не появится в cache ARP.

примечание: q должен быть только packet ONE, а не queue packet!

**Форма вызова:**

```lm2
net\lwip\etharp_query(netif := input_netif; ipaddr := input_ipaddr; q := input_q)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:900](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L900) · [etharp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L82)


<a id="method-capi_e50fe97fdd682966"></a>
## `etharp_remove_static_entry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ipaddr` | `const ip4_addr_t *` | IP адрес статической записи, которую нужно удалить. |

```c
err_t etharp_remove_static_entry ( const ip4_addr_t * ipaddr )
```

Удалите статическую запись из таблицы ARP, добавленную ранее с помощью вызова etharp_add_static_entry.

**Результат:** ERR_OK: запись удалена ERR_MEM: запись не найдена ERR_ARG: запись была не статической, а динамической

**Форма вызова:**

```lm2
net\lwip\etharp_remove_static_entry(ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:521](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L521) · [etharp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L98)


<a id="method-capi_70f8b298ed8e449f"></a>
## `etharp_request`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс lwip, на который следует отправить запрос |
| `ipaddr` | `const ip4_addr_t *` | адрес IP, по которому можно запросить |

```c
err_t etharp_request ( struct netif * netif , const ip4_addr_t * ipaddr )
```

Отправьте packet запроса ARP с запросом ipaddr.

**Результат:** ERR_OK, если запрос отправлен. ERR_MEM, если packet ARP не может быть выделен другим packet err_t в случае сбоя.

**Форма вызова:**

```lm2
net\lwip\etharp_request(netif := input_netif; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [etharp.c:1197](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L1197) · [etharp.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L83)


<a id="method-capi_4f239176f94d27ee"></a>
## `etharp_tmr`

### Аргументы

Без аргументов.

```c
void etharp_tmr ( void )
```

Очищает просроченные записи в таблице ARP.

Эту function следует вызывать каждые миллисекунды ARP_TMR_INTERVAL (секунды 1), чтобы истечь записи в таблице ARP.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\etharp_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [etharp.c:191](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/etharp.c#L191) · [etharp.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/etharp.h#L77)


<a id="method-capi_29bf98ae91968c32"></a>
## `ethip6_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Сетевой интерфейс lwIP, на который будет отправлен packet IP. |
| `q` | `struct pbuf *` | Pbuf(ы), содержащие packet IP для отправки. |
| `ip6addr` | `const ip6_addr_t *` | IP адрес назначения packet. |

```c
err_t ethip6_output ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr )
```

Определите и заполните заголовок адреса Ethernet для исходящего packet IPv6.

Для многоадресной рассылки IPv6 выбираются соответствующие address Ethernet, и packet передается по каналу.

Для одноадресных address спросите модуль ND6, что делать. Это либо позволит нам отправить packet сразу, либо поставить его в queue на потом, если не произойдет ошибка.

произвольные address

**Результат:** - ERR_OK или return value `nd6_get_next_hop_addr_or_queue`.

**Форма вызова:**

```lm2
net\lwip\ethip6_output(netif := input_netif; q := input_q; ip6addr := input_ip6addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ethip6.c:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ethip6.c#L59) · [ethip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ethip6.h#L60)


<a id="method-capi_8008d92d81012e1e"></a>
## `fcntl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `cmd` | `int` | Параметр исходного C-объявления. |
| `varargs` | `...` | Параметр исходного C-объявления. |

Дополнительные аргументы variadic; требуется конкретная native specialization.

```c
int fcntl ( int s , int cmd , ... )
```

Это помогает анализаторам кода/завершению кода, поскольку у него отсутствуют function COMPAT, как определено

**Native result:** `int`.

**Форма вызова:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

Источник: [sockets.h:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L552) · [sockets.h:588](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L588)


<a id="method-capi_e0f7e133891d07de"></a>
## `icmp6_dest_unreach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должен быть отправлен 'unreachable', p->payload, указывающая на заголовок IPv6 |
| `c` | `enum icmp6_dur_code` | Код ICMPv6 для недостижимого type |

```c
void icmp6_dest_unreach ( struct pbuf * p , enum icmp6_dur_code c )
```

Отправьте packet icmpv6 «пункт назначения недоступен».

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp6_dest_unreach(p := input_p; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp6.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L209) · [icmp6.h:57](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L57)


<a id="method-capi_1dbae10803df6da4"></a>
## `icmp6_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet mld, p->payload, указывающая на заголовок icmpv6 |
| `inp` | `struct netif *` | нетиф, на котором был получен этот packet |

```c
void icmp6_input ( struct pbuf * p , struct netif * inp )
```

Обработать входное сообщение ICMPv6. Вызывается ip6_input.

Будет генерировать ответ на эхо-запросы. Остальные сообщения перенаправляются на nd6_input или mld6_input.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp6_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp6.c:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L73) · [icmp6.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L56)


<a id="method-capi_6acc2670d11c5589"></a>
## `icmp6_packet_too_big`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должен быть отправлен «слишком большой packet», p->payload, указывающая на заголовок IPv6 |
| `mtu` | `u32_t` | максимальное значение mtu, которое мы можем принять |

```c
void icmp6_packet_too_big ( struct pbuf * p , u32_t mtu )
```

Отправьте packet icmpv6 «слишком большой».

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp6_packet_too_big(p := input_p; mtu := input_mtu)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp6.c:225](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L225) · [icmp6.h:58](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L58)


<a id="method-capi_96278acbbd4cf6d3"></a>
## `icmp6_param_problem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должна быть отправлена «проблема с параметрами», p->payload, указывающая на заголовок IP |
| `c` | `enum icmp6_pp_code` | Код ICMPv6 для type проблемы с параметрами |
| `pointer` | `const void *` | pointer на byte, в котором находится parameter |

```c
void icmp6_param_problem ( struct pbuf * p , enum icmp6_pp_code c , const void * pointer )
```

Отправьте packet icmpv6 «проблема с parameter».

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны, а вычисленное offset будет неправильным (рассчитано по ip6_current_header()).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp6_param_problem(p := input_p; c := input_c; pointer := input_pointer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp6.c:279](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L279) · [icmp6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L62)


<a id="method-capi_4cae3309a27a2b12"></a>
## `icmp6_time_exceeded`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должно быть отправлено «превышение времени», p->payload, указывающая на заголовок IPv6 |
| `c` | `enum icmp6_te_code` | Код ICMPv6 для type превышения времени |

```c
void icmp6_time_exceeded ( struct pbuf * p , enum icmp6_te_code c )
```

Отправьте packet icmpv6 «время превышено».

Эту function необходимо использовать только в прямом ответе на packet, который принимается прямо сейчас. В противном случае адресные зоны будут потеряны.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp6_time_exceeded(p := input_p; c := input_c)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp6.c:241](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L241) · [icmp6.h:59](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L59)


<a id="method-capi_76bca386e9de63b9"></a>
## `icmp6_time_exceeded_with_addrs`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должно быть отправлено «превышение времени», p->payload, указывающая на заголовок IPv6 |
| `c` | `enum icmp6_te_code` | Код ICMPv6 для type превышения времени |
| `src_addr` | `const ip6_addr_t *` | исходный адрес исходного packet с информацией о зоне |
| `dest_addr` | `const ip6_addr_t *` | адрес назначения исходного packet с информацией о зоне |

```c
void icmp6_time_exceeded_with_addrs ( struct pbuf * p , enum icmp6_te_code c , const ip6_addr_t * src_addr , const ip6_addr_t * dest_addr )
```

Отправьте packet icmpv6 «превышено время» с явными address источника и назначения.

Эту function можно использовать для отправки ответа через некоторое время после получения packet, для которого предназначен этот ответ. Предоставленные address источника и назначения используются в первую очередь для сохранения информации об их зоне.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp6_time_exceeded_with_addrs(p := input_p; c := input_c; src_addr := input_src_addr; dest_addr := input_dest_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp6.c:257](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/icmp6.c#L257) · [icmp6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp6.h#L60)


<a id="method-capi_69f73d57ce8bb236"></a>
## `icmp_dest_unreach`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должен быть отправлен 'unreachable', p->payload, указывающая на заголовок IP |
| `t` | `enum icmp_dur_type` | type packet 'unreachable' |

```c
void icmp_dest_unreach ( struct pbuf * p , enum icmp_dur_type t )
```

Отправьте packet icmp «пункт назначения недоступен», вызываемый из ip_input(), если протокол транспортного уровня неизвестен, и из udp_input(), если локальный порт не привязан.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp_dest_unreach(p := input_p; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L299) · [icmp.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L81)


<a id="method-capi_c30869c7733ea0ba"></a>
## `icmp_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet эхо-запроса icmp, p->payload, указывающая на заголовок icmp |
| `inp` | `struct netif *` | нетиф, на котором был получен этот packet |

```c
void icmp_input ( struct pbuf * p , struct netif * inp )
```

Обрабатывает входные packet ICMP, вызываемые из ip_input().

В настоящее время обрабатывает только эхо-запросы icmp и отправляет эхо-ответ.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L70) · [icmp.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L80)


<a id="method-capi_266640a1ab188ae2"></a>
## `icmp_time_exceeded`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | входной packet, для которого должно быть отправлено «превышение времени», p->payload, указывающая на заголовок IP |
| `t` | `enum icmp_te_type` | type packet «превышено время» |

```c
void icmp_time_exceeded ( struct pbuf * p , enum icmp_te_type t )
```

Отправьте packet «превышено время», вызываемый из ip_forward(), если TTL равен 0.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\icmp_time_exceeded(p := input_p; t := input_t)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [icmp.c:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/icmp.c#L316) · [icmp.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/icmp.h#L82)


<a id="method-capi_28edd3dfacc9e0c6"></a>
## `igmp_init`

### Аргументы

Без аргументов.

```c
void igmp_init ( void )
```

Прототипы

Инициализируйте модуль IGMP.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\igmp_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [igmp.c:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L110) · [igmp.h:89](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L89) · [igmp.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L90)


<a id="method-capi_b2ae3fa1da364186"></a>
## `igmp_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | получен packet igmp, p->payload указывает на заголовок igmp |
| `inp` | `struct netif *` | сетевой интерфейс, на котором был получен packet |
| `dest` | `const ip4_addr_t *` | IP-адрес назначения packet igmp |

```c
void igmp_input ( struct pbuf * p , struct netif * inp , const ip4_addr_t * dest )
```

Вызывается из ip_input(), если получен новый packet IGMP.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\igmp_input(p := input_p; inp := input_inp; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L315) · [igmp.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L95)


<a id="method-capi_68f997ba96dc24b0"></a>
## `igmp_joingroup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ifaddr` | `const ip4_addr_t *` | IP-адрес сетевого интерфейса, который должен присоединиться к новой группе |
| `groupaddr` | `const ip4_addr_t *` | IP-адрес группы, к которой присоединиться |

```c
err_t igmp_joingroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена к сети, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\igmp_joingroup(ifaddr := input_ifaddr; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:440](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L440) · [igmp.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L96)


<a id="method-capi_063946f401726412"></a>
## `igmp_joingroup_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, который должен присоединиться к новой группе |
| `groupaddr` | `const ip4_addr_t *` | IP-адрес группы, к которой присоединиться |

```c
err_t igmp_joingroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена по сети, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\igmp_joingroup_netif(netif := input_netif; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L476) · [igmp.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L97)


<a id="method-capi_1c5b0b76a00cc19a"></a>
## `igmp_leavegroup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ifaddr` | `const ip4_addr_t *` | ip адрес сетевого интерфейса, который должен выйти из группы |
| `groupaddr` | `const ip4_addr_t *` | ip адрес группы, которую оставить |

```c
err_t igmp_leavegroup ( const ip4_addr_t * ifaddr , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в сети, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\igmp_leavegroup(ifaddr := input_ifaddr; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L537) · [igmp.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L98)


<a id="method-capi_8ad03bc7770b955a"></a>
## `igmp_leavegroup_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, который должен выйти из группы |
| `groupaddr` | `const ip4_addr_t *` | ip адрес группы, которую оставить |

```c
err_t igmp_leavegroup_netif ( struct netif * netif , const ip4_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в нетифе, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\igmp_leavegroup_netif(netif := input_netif; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L572) · [igmp.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L99)


<a id="method-capi_54f1c6edf2a1cf79"></a>
## `igmp_lookfor_group`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ifp` | `struct netif *` | сетевой интерфейс, который нужно искать |
| `addr` | `const ip4_addr_t *` | IP-адрес группы для поиска |

```c
struct igmp_group * igmp_lookfor_group ( struct netif * ifp , const ip4_addr_t * addr )
```

Найдите группу в списке групп igmp netif.

**Результат:** структура igmp_group*, если группа найдена, NULL, если группа не найдена.

**Форма вызова:**

```lm2
net\lwip\igmp_lookfor_group(ifp := input_ifp; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L209) · [igmp.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L94)


<a id="method-capi_089bfc5f1e0f49b2"></a>
## `igmp_report_groups`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором сообщается о членстве в IGMP |

```c
void igmp_report_groups ( struct netif * netif )
```

Сообщить о членстве в IGMP для этого интерфейса

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\igmp_report_groups(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:186](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L186) · [igmp.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L93)


<a id="method-capi_bc87f0e253f3b8aa"></a>
## `igmp_start`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором запускается обработка IGMP |

```c
err_t igmp_start ( struct netif * netif )
```

Запустить обработку IGMP на интерфейсе.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\igmp_start(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L122) · [igmp.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L91)


<a id="method-capi_f602e99b05a8741b"></a>
## `igmp_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором останавливается обработка IGMP |

```c
err_t igmp_stop ( struct netif * netif )
```

Остановить обработку IGMP на интерфейсе.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\igmp_stop(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [igmp.c:154](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L154) · [igmp.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L92)


<a id="method-capi_d92ef356058a4a25"></a>
## `igmp_tmr`

### Аргументы

Без аргументов.

```c
void igmp_tmr ( void )
```

function таймера igmp (как для NO_SYS=1 , так и для =0) должна вызываться каждые миллисекунды IGMP_TMR_INTERVAL (по умолчанию 100 мс).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\igmp_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [igmp.c:636](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/igmp.c#L636) · [igmp.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/igmp.h#L100)


<a id="method-capi_222715dbd9a83724"></a>
## `inet_chksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dataptr` | `const void *` | начало buffer для расчета контрольной суммы (alignment не требуется) |
| `len` | `u16_t` | длина buffer для вычисления контрольной суммы |

```c
u16_t inet_chksum ( const void * dataptr , u16_t len )
```

inet_chksum:

Вычисляет контрольную сумму Интернета по участку memory. Используется в основном для IP и ICMP.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\inet_chksum(dataptr := input_dataptr; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:544](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L544) · [inet_chksum.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L74)


<a id="method-capi_4b69b2d2b7f21107"></a>
## `inet_chksum_pbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbuf, над которой должна быть рассчитана контрольная сумма |

```c
u16_t inet_chksum_pbuf ( struct pbuf * p )
```

Вычислить контрольную сумму по цепочке pbufs (без псевдозаголовка, очень похоже на inet_chksum, используются только pbufs).

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\inet_chksum_pbuf(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:560](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L560) · [inet_chksum.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L75)


<a id="method-capi_6821539add3ce2d7"></a>
## `inet_chksum_pseudo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `src` | `const ip4_addr_t *` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const ip4_addr_t *` | Параметр исходного C-объявления. |

```c
u16_t inet_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip4_addr_t * src , const ip4_addr_t * dest )
```

inet_chksum_pseudo:

Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
Ожидается, что address IP будут располагаться в сетевом byte order.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\inet_chksum_pseudo(p := input_p; proto := input_proto; proto_len := input_proto_len; src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L297) · [inet_chksum.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L81)


<a id="method-capi_9ad56bd0a17e1c4e"></a>
## `inet_chksum_pseudo_partial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `chksum_len` | `u16_t` | Параметр исходного C-объявления. |
| `src` | `const ip4_addr_t *` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const ip4_addr_t *` | Параметр исходного C-объявления. |

```c
u16_t inet_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip4_addr_t * src , const ip4_addr_t * dest )
```

inet_chksum_pseudo_partial:

Вычисляет псевдоинтернет-контрольную сумму IPv4, используемую TCP и UDP для цепочки pbuf.
Ожидается, что address IP будут располагаться в сетевом byte order.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\inet_chksum_pseudo_partial(p := input_p; proto := input_proto; proto_len := input_proto_len; chksum_len := input_chksum_len; src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:443](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L443) · [inet_chksum.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L83)


<a id="method-capi_b3727d2e819510fd"></a>
## `ip4_addr_isbroadcast_u32`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `u32_t` | адрес для проверки |
| `netif` | `const struct netif *` | сетевой интерфейс, по которому проверяется адрес |

```c
u8_t ip4_addr_isbroadcast_u32 ( u32_t addr , const struct netif * netif )
```

Определите, является ли адрес широковещательным адресом на сетевом интерфейсе.

**Результат:** возвращает ненулевое значение, если адрес является широковещательным адресом

устарел: переименован в ip4_addr_eq.

**Форма вызова:**

```lm2
net\lwip\ip4_addr_isbroadcast_u32(addr := input_addr; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_addr.c:50](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L50) · [ip4_addr.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L150) · [ip4_addr.h:160](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L160)


<a id="method-capi_d07e10ad3700a329"></a>
## `ip4_addr_netmask_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netmask` | `u32_t` | проверяемая сетевая маска IPv4 (в порядке сетевых byte!) |

```c
u8_t ip4_addr_netmask_valid ( u32_t netmask )
```

Проверяет, действительна ли сетевая маска (начиная с единиц, затем только с нулей)

**Результат:** 1, если сетевая маска действительна, 0, если нет.

**Форма вызова:**

```lm2
net\lwip\ip4_addr_netmask_valid(netmask := input_netmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_addr.c:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L87) · [ip4_addr.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L163)


<a id="method-capi_db738985f2d4f373"></a>
## `ip4_debug_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet IP, p->payload, указывающая на заголовок IP |

```c
void ip4_debug_print ( struct pbuf * p )
```

Распечатайте заголовок IP с помощью LWIP_DEBUGF.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\ip4_debug_print(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:1133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1133) · [ip4.h:98](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L98)


<a id="method-capi_e46bbe349bd69fea"></a>
## `ip4_frag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | ip-packet для отправки |
| `netif` | `struct netif *` | нетиф, на который отправить |
| `dest` | `const ip4_addr_t *` | IP-адрес назначения, на который отправить |

```c
err_t ip4_frag ( struct pbuf * p , struct netif * netif , const ip4_addr_t * dest )
```

Фрагментируйте датаграмму IP, если она слишком велика для netif.

Разрежьте datagram на куски размером MTU и отправьте их по порядку, указав PBUF_REFs в p.

**Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\ip4_frag(p := input_p; netif := input_netif; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_frag.c:729](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L729) · [ip4_frag.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L91)


<a id="method-capi_be0731e205be0833"></a>
## `ip4_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | полученный packet IP (p->payload указывает на заголовок IP) |
| `inp` | `struct netif *` | нетиф, на котором был получен этот packet |

```c
err_t ip4_input ( struct pbuf * p , struct netif * inp )
```

Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IP. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере, превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip_forward). Контрольная сумма IP всегда проверяется.

Наконец, packet отправляется function ввода протокола верхнего уровня.

**Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

**Форма вызова:**

```lm2
net\lwip\ip4_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:445](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L445) · [ip4.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L71)


<a id="method-capi_c38e663f33522f55"></a>
## `ip4_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IP, а p->payload указывает на этот заголовок IP) |
| `src` | `const ip4_addr_t *` | адрес источника IP для отправки (если src == IP4_ADDR_ANY, в качестве адреса источника используется адрес IP netif, используемый для отправки) |
| `dest` | `const ip4_addr_t *` | адрес назначения IP для отправки packet |
| `ttl` | `u8_t` | значение TTL, которое необходимо установить в заголовке IP. |
| `tos` | `u8_t` | значение TOS, которое необходимо установить в заголовке IP. |
| `proto` | `u8_t` | PROTOCOL должен быть установлен в заголовке IP. |

```c
err_t ip4_output ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto )
```

Простой интерфейс к ip_output_if. Он находит исходящий сетевой интерфейс и вызывает ip_output_if для выполнения фактической работы.

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова:**

```lm2
net\lwip\ip4_output(p := input_p; src := input_src; dest := input_dest; ttl := input_ttl; tos := input_tos; proto := input_proto)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:1054](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1054) · [ip4.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L72)


<a id="method-capi_317a2ab6699536d7"></a>
## `ip4_output_hinted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IP, а p->payload указывает на этот заголовок IP) |
| `src` | `const ip4_addr_t *` | адрес источника IP для отправки (если src == IP4_ADDR_ANY, в качестве адреса источника используется адрес IP netif, используемый для отправки) |
| `dest` | `const ip4_addr_t *` | адрес назначения IP для отправки packet |
| `ttl` | `u8_t` | значение TTL, которое необходимо установить в заголовке IP. |
| `tos` | `u8_t` | значение TOS, которое необходимо установить в заголовке IP. |
| `proto` | `u8_t` | PROTOCOL должен быть установлен в заголовке IP. |
| `netif_hint` | `struct netif_hint *` | pointer подсказки вывода netif установлен в netif->hint перед вызовом ip_output_if() |

```c
err_t ip4_output_hinted ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif_hint * netif_hint )
```

Подобен ip_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip_output_if.

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова:**

```lm2
net\lwip\ip4_output_hinted(p := input_p; src := input_src; dest := input_dest; ttl := input_ttl; tos := input_tos; proto := input_proto; netif_hint := input_netif_hint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:1090](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L1090) · [ip4.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L79)


<a id="method-capi_8551d02f3f812191"></a>
## `ip4_output_if`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IP, а p->payload указывает на этот заголовок IP) |
| `src` | `const ip4_addr_t *` | адрес источника IP для отправки (если src == IP4_ADDR_ANY, в качестве адреса источника используется адрес IP netif, используемый для отправки) |
| `dest` | `const ip4_addr_t *` | адрес назначения IP для отправки packet |
| `ttl` | `u8_t` | значение TTL, которое необходимо установить в заголовке IP. |
| `tos` | `u8_t` | значение TOS, которое необходимо установить в заголовке IP. |
| `proto` | `u8_t` | PROTOCOL должен быть установлен в заголовке IP. |
| `netif` | `struct netif *` | netif, на который отправить этот packet |

```c
err_t ip4_output_if ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )
```

Отправляет packet IP на сетевой интерфейс. Эта function создает заголовок IP и вычисляет контрольную сумму заголовка IP. Если исходный адрес IP равен NULL, то в качестве исходного адреса заполняется адрес IP исходящего сетевого интерфейса. Если адресом назначения IP является LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IP, и p->payload указывает на него вместо данных.

**Результат:** ERR_OK, если packet был отправлен OK
ERR_BUF if p недостаточно места для IP/LINK headers возвращает ошибки, возвращаемые netif->output

примечание: ip_id: RFC791  «некоторые хосты могут просто использовать уникальные идентификаторы независимо от места назначения»

**Форма вызова:**

```lm2
net\lwip\ip4_output_if(p := input_p; src := input_src; dest := input_dest; ttl := input_ttl; tos := input_tos; proto := input_proto; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:795](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L795) · [ip4.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L74)


<a id="method-capi_5d266a91bb1b358f"></a>
## `ip4_output_if_opt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `src` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `dest` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `ttl` | `u8_t` | Параметр исходного C-объявления. |
| `tos` | `u8_t` | Параметр исходного C-объявления. |
| `proto` | `u8_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `ip_options` | `void *` | Параметр исходного C-объявления. |
| `optlen` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t ip4_output_if_opt ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )
```

То же, что ip_output_if(), но с возможностью включения опций IP:

@ param ip_options pointer на параметры IP, скопированный в заголовок IP @ param optlen длина ip_options

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\ip4_output_if_opt(p := input_p; src := input_src; dest := input_dest; ttl := input_ttl; tos := input_tos; proto := input_proto; netif := input_netif; ip_options := input_ip_options; optlen := input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:829](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L829) · [ip4.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L83)


<a id="method-capi_000111d1f01c4315"></a>
## `ip4_output_if_opt_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `src` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `dest` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `ttl` | `u8_t` | Параметр исходного C-объявления. |
| `tos` | `u8_t` | Параметр исходного C-объявления. |
| `proto` | `u8_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `ip_options` | `void *` | Параметр исходного C-объявления. |
| `optlen` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t ip4_output_if_opt_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif , void * ip_options , u16_t optlen )
```

То же, что и ip_output_if_opt(), но адрес 'src' не заменяется адресом netif, если это 'any'.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\ip4_output_if_opt_src(p := input_p; src := input_src; dest := input_dest; ttl := input_ttl; tos := input_tos; proto := input_proto; netif := input_netif; ip_options := input_ip_options; optlen := input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:869](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L869) · [ip4.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L86)


<a id="method-capi_390703fed9889b96"></a>
## `ip4_output_if_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `src` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `dest` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `ttl` | `u8_t` | Параметр исходного C-объявления. |
| `tos` | `u8_t` | Параметр исходного C-объявления. |
| `proto` | `u8_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t ip4_output_if_src ( struct pbuf * p , const ip4_addr_t * src , const ip4_addr_t * dest , u8_t ttl , u8_t tos , u8_t proto , struct netif * netif )
```

То же, что и ip_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\ip4_output_if_src(p := input_p; src := input_src; dest := input_dest; ttl := input_ttl; tos := input_tos; proto := input_proto; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:856](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L856) · [ip4.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L76)


<a id="method-capi_469e5363547d7fd6"></a>
## `ip4_reass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | указывает на цепочку pbuf фрагмента |

```c
struct pbuf * ip4_reass ( struct pbuf * p )
```

Собирает входящие фрагменты IP в datagram IP.

**Результат:** NULL, если сборка неполная, ? иначе

**Форма вызова:**

```lm2
net\lwip\ip4_reass(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_frag.c:498](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L498) · [ip4_frag.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L72)


<a id="method-capi_16d7d9553fafaa51"></a>
## `ip4_route`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dest` | `const ip4_addr_t *` | адрес назначения IP, по которому найти маршрут |

```c
struct netif * ip4_route ( const ip4_addr_t * dest )
```

Находит соответствующий сетевой интерфейс для данного адреса IP. Он ищет список сетевых интерфейсов линейно. Соответствие обнаруживается, если замаскированный адрес IP сетевого интерфейса равен замаскированному адресу IP, указанному function.

**Результат:** нетиф, по которому отправить, чтобы достичь места назначения

**Форма вызова:**

```lm2
net\lwip\ip4_route(dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:142](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L142) · [ip4.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L65)


<a id="method-capi_1a66d6533ad6d85b"></a>
## `ip4_route_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `dest` | `const ip4_addr_t *` | Параметр исходного C-объявления. |

```c
struct netif * ip4_route_src ( const ip4_addr_t * src , const ip4_addr_t * dest )
```

Маршрутизация IPv4 на основе источника должна быть полностью реализована в LWIP_HOOK_IP4_ROUTE_SRC(). Эта function предоставляет только parameter.

**Native result:** `struct netif *`.

**Форма вызова:**

```lm2
net\lwip\ip4_route_src(src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.c:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4.c#L124) · [ip4.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L67)


<a id="method-capi_69cefb56b8280869"></a>
## `ip4_set_default_multicast_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `default_multicast_netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void ip4_set_default_multicast_netif ( struct netif * default_multicast_netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\ip4_set_default_multicast_netif(default_multicast_netif := input_default_multicast_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0810ebfd7bd991e2"></a>
## `ip4addr_aton`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cp` | `const char *` | Адрес IP в представлении ascii (например, "127.0.0.1") |
| `addr` | `ip4_addr_t *` | pointer, для которого следует сохранить IP-адрес в сетевом порядке |

```c
int ip4addr_aton ( const char * cp , ip4_addr_t * addr )
```

Проверьте, является ли "cp" допустимым ascii-представлением интернет-адреса, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет. Это заменяет inet_addr, return value которого не позволяет отличить ошибку от локального широковещательного адреса.

**Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

**Форма вызова:**

```lm2
net\lwip\ip4addr_aton(cp := input_cp; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_addr.c:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L133) · [ip4_addr.h:214](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L214)


<a id="method-capi_02c15d2561ad512e"></a>
## `ip4addr_ntoa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const ip4_addr_t *` | IP-адрес в сети для конвертации |

```c
char * ip4addr_ntoa ( const ip4_addr_t * addr )
```

возвращает ptr в статический buffer; не реентерабельный!

Преобразуйте числовой адрес IP в десятичное представление ASCII, разделенное точками.
возвращает ptr в статический buffer; не реентерабельный!

**Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

**Форма вызова:**

```lm2
net\lwip\ip4addr_ntoa(addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_addr.c:260](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L260) · [ip4_addr.h:215](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L215) · [ip4_addr.h:216](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L216)


<a id="method-capi_af029e02368b0c3a"></a>
## `ip4addr_ntoa_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const ip4_addr_t *` | IP-адрес в сети для конвертации |
| `buf` | `char *` | целевой buffer, в котором хранится string |
| `buflen` | `int` | длина буфа |

```c
char * ip4addr_ntoa_r ( const ip4_addr_t * addr , char * buf , int buflen )
```

То же, что ip4addr_ntoa, но реентерабельно, поскольку используется buffer, предоставленный пользователем.

**Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

**Форма вызова:**

```lm2
net\lwip\ip4addr_ntoa_r(addr := input_addr; buf := input_buf; buflen := input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_addr.c:275](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L275) · [ip4_addr.h:217](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L217)


<a id="method-capi_e385a4a49b4694fc"></a>
## `ip6_chksum_pseudo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ipv6/следующий заголовок (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина payload ipv6 (используется для контрольной суммы псевдозаголовка) |
| `src` | `const ip6_addr_t *` | исходный IPv6-адрес (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения (используется для контрольной суммы псевдозаголовка) |

```c
u16_t ip6_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip6_addr_t * src , const ip6_addr_t * dest )
```

Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\ip6_chksum_pseudo(p := input_p; proto := input_proto; proto_len := input_proto_len; src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L331) · [inet_chksum.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L88)


<a id="method-capi_ed5b1a38749aa87e"></a>
## `ip6_chksum_pseudo_partial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ipv6/следующий заголовок (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина payload ipv6 (используется для контрольной суммы псевдозаголовка) |
| `chksum_len` | `u16_t` | количество byte payload, используемых для вычисления контрольной суммы |
| `src` | `const ip6_addr_t *` | исходный IPv6-адрес (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения (используется для контрольной суммы псевдозаголовка) |

```c
u16_t ip6_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip6_addr_t * src , const ip6_addr_t * dest )
```

Вычисляет контрольную сумму с помощью псевдозаголовка IPv6, используемого TCP и UDP для цепочки pbuf. Ожидается, что address IPv6 будут располагаться в сетевом byte order. Будет вычисляться только для части payload.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\ip6_chksum_pseudo_partial(p := input_p; proto := input_proto; proto_len := input_proto_len; chksum_len := input_chksum_len; src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L477) · [inet_chksum.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L90)


<a id="method-capi_aba3b774e28f0bb9"></a>
## `ip6_debug_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet IPv6, p->payload, указывающая на заголовок IPv6 |

```c
void ip6_debug_print ( struct pbuf * p )
```

Распечатайте заголовок IPv6, используя LWIP_DEBUGF.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\ip6_debug_print(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:1450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1450) · [ip6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L81)


<a id="method-capi_8cd9e199051e4723"></a>
## `ip6_frag`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet ipv6 для отправки |
| `netif` | `struct netif *` | нетиф, на который отправить |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения, на который отправлять |

```c
err_t ip6_frag ( struct pbuf * p , struct netif * netif , const ip6_addr_t * dest )
```

Фрагментируйте датаграмму IPv6, если она слишком велика для netif или пути MTU.

Разрежьте datagram на куски размером MTU и отправьте их по порядку, указав PBUF_REFs в p.

**Результат:** ERR_OK в случае успешной отправки, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\ip6_frag(p := input_p; netif := input_netif; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6_frag.c:723](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L723) · [ip6_frag.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L145)


<a id="method-capi_fd1ca293dde9fbe9"></a>
## `ip6_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | полученный packet IPv6 (p->payload указывает на заголовок IPv6) |
| `inp` | `struct netif *` | нетиф, на котором был получен этот packet |

```c
err_t ip6_input ( struct pbuf * p , struct netif * inp )
```

Эта function вызывается драйвером устройства сетевого интерфейса при получении packet IPv6. function выполняет базовые проверки заголовка IP, такие как размер packet, по крайней мере превышающий размер заголовка и т. д. Если packet предназначался не для нас, packet пересылается (с использованием ip6_forward).

Наконец, packet отправляется function ввода протокола верхнего уровня.

**Результат:** ERR_OK, если packet был обработан (может вернуть ERR_*, если он не был обработан, но в настоящее время всегда возвращает ERR_OK)

**Форма вызова:**

```lm2
net\lwip\ip6_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L494) · [ip6.h:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L62)


<a id="method-capi_c92bbe67cd0c77ae"></a>
## `ip6_options_add_hbh_ra`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet, к которому мы добавим заголовок опций |
| `nexth` | `u8_t` | следующий номер протокола заголовка (например, IP6_NEXTH_ICMP6) |
| `value` | `u8_t` | значение данных опции оповещения маршрутизатора (например, IP6_ROUTER_ALERT_VALUE_MLD) |

```c
err_t ip6_options_add_hbh_ra ( struct pbuf * p , u8_t nexth , u8_t value )
```

Добавьте заголовок параметров шаг за шагом с опцией оповещения маршрутизатора и дополнением.

Используется MLD при отправке отчета/сообщения о завершении прослушивателя многоадресной рассылки.

**Результат:** ERR_OK, если был добавлен пошаговый заголовок, ERR_* в противном случае.

**Форма вызова:**

```lm2
net\lwip\ip6_options_add_hbh_ra(p := input_p; nexth := input_nexth; value := input_value)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:1395](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1395) · [ip6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L74)


<a id="method-capi_0593b55f40901873"></a>
## `ip6_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IPv6, а p->payload указывает на этот заголовок IPv6) |
| `src` | `const ip6_addr_t *` | исходный IPv6-адрес для отправки (если src == IP6_ADDR_ANY, адрес IP netif выбирается и используется в качестве исходного адреса. если в качестве источника используется src == NULL, IP6_ADDR_ANY ) |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения для отправки packet |
| `hl` | `u8_t` | значение Hop Limit, которое должно быть установлено в заголовке IPv6 |
| `tc` | `u8_t` | значение class трафика, которое необходимо установить в заголовке IPv6. |
| `nexth` | `u8_t` | Следующий заголовок должен быть установлен в заголовке IPv6. |

```c
err_t ip6_output ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth )
```

Простой интерфейс к ip6_output_if. Он находит исходящий сетевой интерфейс и вызывает ip6_output_if для выполнения фактической работы.

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова:**

```lm2
net\lwip\ip6_output(p := input_p; src := input_src; dest := input_dest; hl := input_hl; tc := input_tc; nexth := input_nexth)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:1273](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1273) · [ip6.h:63](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L63)


<a id="method-capi_d457ca01e73ccf10"></a>
## `ip6_output_hinted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IPv6, а p->payload указывает на этот заголовок IPv6) |
| `src` | `const ip6_addr_t *` | исходный IPv6-адрес для отправки (если src == IP6_ADDR_ANY, адрес IP netif выбирается и используется в качестве исходного адреса. если в качестве источника используется src == NULL, IP6_ADDR_ANY ) |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения для отправки packet |
| `hl` | `u8_t` | значение Hop Limit, которое должно быть установлено в заголовке IPv6 |
| `tc` | `u8_t` | значение class трафика, которое необходимо установить в заголовке IPv6. |
| `nexth` | `u8_t` | Следующий заголовок должен быть установлен в заголовке IPv6. |
| `netif_hint` | `struct netif_hint *` | pointer подсказки вывода netif установлен в netif->hint перед вызовом ip_output_if() |

```c
err_t ip6_output_hinted ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif_hint * netif_hint )
```

Подобен ip6_output, но принимает pointer addr_hint, который передается в netif->addr_hint перед вызовом ip6_output_if.

**Результат:** ERR_RTE, если маршрут не найден, см. ip_output_if() для получения дополнительных return value.

**Форма вызова:**

```lm2
net\lwip\ip6_output_hinted(p := input_p; src := input_src; dest := input_dest; hl := input_hl; tc := input_tc; nexth := input_nexth; netif_hint := input_netif_hint)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:1331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1331) · [ip6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L70)


<a id="method-capi_1c9e7fb201a0de14"></a>
## `ip6_output_if`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet для отправки (p->payload указывает на данные, например, заголовок следующего протокола; если dest == LWIP_IP_HDRINCL, p уже включает заголовок IPv6, а p->payload указывает на этот заголовок IPv6) |
| `src` | `const ip6_addr_t *` | исходный IPv6-адрес для отправки (если src == IP6_ADDR_ANY, адрес IP netif выбирается и используется в качестве исходного адреса. если в качестве источника используется src == NULL, IP6_ADDR_ANY ) (возможно, src неправильно зонирован) |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения для отправки packet (возможно, неправильно зонирован) |
| `hl` | `u8_t` | значение Hop Limit, которое должно быть установлено в заголовке IPv6 |
| `tc` | `u8_t` | значение class трафика, которое необходимо установить в заголовке IPv6. |
| `nexth` | `u8_t` | Следующий заголовок должен быть установлен в заголовке IPv6. |
| `netif` | `struct netif *` | netif, на который отправить этот packet |

```c
err_t ip6_output_if ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )
```

Отправляет packet IPv6 на сетевой интерфейс. Эта function создает заголовок IPv6. Если исходный IPv6-адрес — NULL, в качестве источника используется IPv6-адрес "ANY" (обычно во время запуска сети). Если исходный IPv6-адрес IP6_ADDR_ANY, в качестве исходного адреса заполняется наиболее подходящий IPv6-адрес исходящего сетевого интерфейса. Если IPv6-адрес назначения — LWIP_IP_HDRINCL, предполагается, что p уже включает заголовок IPv6, и p->payload указывает на него вместо данных.

**Результат:** ERR_OK, если packet был отправлен OK
ERR_BUF if p недостаточно места для заголовков IPv6/LINK, возвращает ошибки, возвращаемые netif->output_ip6

**Форма вызова:**

```lm2
net\lwip\ip6_output_if(p := input_p; src := input_src; dest := input_dest; hl := input_hl; tc := input_tc; nexth := input_nexth; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:1123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1123) · [ip6.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L65)


<a id="method-capi_82120e17a4ac46d7"></a>
## `ip6_output_if_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `src` | `const ip6_addr_t *` | Параметр исходного C-объявления. |
| `dest` | `const ip6_addr_t *` | Параметр исходного C-объявления. |
| `hl` | `u8_t` | Параметр исходного C-объявления. |
| `tc` | `u8_t` | Параметр исходного C-объявления. |
| `nexth` | `u8_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t ip6_output_if_src ( struct pbuf * p , const ip6_addr_t * src , const ip6_addr_t * dest , u8_t hl , u8_t tc , u8_t nexth , struct netif * netif )
```

То же, что и ip6_output_if(), но адрес 'src' не заменяется адресом netif, если это 'any'.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\ip6_output_if_src(p := input_p; src := input_src; dest := input_dest; hl := input_hl; tc := input_tc; nexth := input_nexth; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:1169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L1169) · [ip6.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L67)


<a id="method-capi_9cff27c3aeb9afe2"></a>
## `ip6_reass`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | указывает на заголовок фрагмента IPv6. |

```c
struct pbuf * ip6_reass ( struct pbuf * p )
```

Собирает входящие фрагменты IPv6 в datagram IPv6.

**Результат:** NULL, если сборка не завершена, pbuf указывает на заголовок IPv6, если сборка завершена.

**Форма вызова:**

```lm2
net\lwip\ip6_reass(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6_frag.c:266](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_frag.c#L266) · [ip6_frag.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L126)


<a id="method-capi_3fe6644bf6f03c60"></a>
## `ip6_reass_tmr`

### Аргументы

Без аргументов.

```c
void ip6_reass_tmr ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\ip6_reass_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ip6_frag.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_frag.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ad155e1d9b9d3264"></a>
## `ip6_route`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `src` | `const ip6_addr_t *` | исходный IPv6-адрес, если известен |
| `dest` | `const ip6_addr_t *` | IPv6-адрес назначения, для которого нужно найти маршрут |

```c
struct netif * ip6_route ( const ip6_addr_t * src , const ip6_addr_t * dest )
```

Находит соответствующий сетевой интерфейс для данного адреса IPv6. Он пытается выбрать netif, следуя последовательности эвристик: 1) если есть только netif 1, вернуть его 2) если пункт назначения является зональным адресом, сопоставить его зону с netif 3), если адрес источника или назначения является адресом с ограниченной областью, сопоставить зону адреса источника (если установлен) или адрес (если нет) в netif 4) пытается сопоставить подсеть назначения с настроенным адресом 5) пытается найти маршрут, объявленный маршрутизатором 6) пытается сопоставить (незаданный) адрес источника с netif 7) возвращает netif по умолчанию, если настроено

Обратите внимание, что каждый из двух указанных address может быть правильно зонирован, а может и не быть.

**Результат:** нетиф, по которому отправить, чтобы достичь места назначения

**Форма вызова:**

```lm2
net\lwip\ip6_route(src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L67) · [ip6.h:60](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L60)


<a id="method-capi_30e35ffc503bc459"></a>
## `ip6_select_source_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, на который отправить packet |
| `dest` | `const ip6_addr_t *` | пункт назначения, которого мы пытаемся достичь (возможно, он неправильно зонирован) |

```c
const ip_addr_t * ip6_select_source_address ( struct netif * netif , const ip6_addr_t * dest )
```

**Результат:** наиболее подходящий адрес источника или NULL, если подходящий адрес источника не найден.

**Форма вызова:**

```lm2
net\lwip\ip6_select_source_address(netif := input_netif; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6.c:257](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6.c#L257) · [ip6.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6.h#L61)


<a id="method-capi_ac074ebf4a5a8a4e"></a>
## `ip6addr_aton`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cp` | `const char *` | IPv6-адрес в представлении ascii (например, "FF01::1") |
| `addr` | `ip6_addr_t *` | pointer, для которого следует сохранить IP-адрес в сетевом порядке |

```c
int ip6addr_aton ( const char * cp , ip6_addr_t * addr )
```

Проверьте, является ли "cp" допустимым ascii-представлением адреса IPv6, и преобразуйте его в двоичный адрес. Возвращает 1, если адрес действителен, и 0, если нет.

**Результат:** 1, если cp можно преобразовать в addr, 0 в случае ошибки

**Форма вызова:**

```lm2
net\lwip\ip6addr_aton(cp := input_cp; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6_addr.c:62](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L62) · [ip6_addr.h:359](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L359)


<a id="method-capi_fbb2e1839d1607d5"></a>
## `ip6addr_ntoa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const ip6_addr_t *` | ip6 address в network byte order для преобразования. |

```c
char * ip6addr_ntoa ( const ip6_addr_t * addr )
```

возвращает ptr в статический buffer; не реентерабельный!

Преобразуйте числовой адрес IPv6 в представление ASCII.
возвращает ptr в статический buffer; не реентерабельный!

**Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

**Форма вызова:**

```lm2
net\lwip\ip6addr_ntoa(addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6_addr.c:209](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L209) · [ip6_addr.h:360](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L360) · [ip6_addr.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L361)


<a id="method-capi_592b33c7fe421852"></a>
## `ip6addr_ntoa_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const ip6_addr_t *` | ip6 address в network byte order для преобразования. |
| `buf` | `char *` | целевой buffer, в котором хранится string |
| `buflen` | `int` | длина буфа |

```c
char * ip6addr_ntoa_r ( const ip6_addr_t * addr , char * buf , int buflen )
```

То же, что ipaddr_ntoa, но реентерабельно, поскольку используется buffer, предоставляемый пользователем.

**Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

**Форма вызова:**

```lm2
net\lwip\ip6addr_ntoa_r(addr := input_addr; buf := input_buf; buflen := input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip6_addr.c:224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/ip6_addr.c#L224) · [ip6_addr.h:362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip6_addr.h#L362)


<a id="method-capi_7a55dff495418bef"></a>
## `ip_chksum_pseudo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `src` | `const ip_addr_t *` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const ip_addr_t *` | Параметр исходного C-объявления. |

```c
u16_t ip_chksum_pseudo ( struct pbuf * p , u8_t proto , u16_t proto_len , const ip_addr_t * src , const ip_addr_t * dest )
```

ip_chksum_pseudo:

Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.
Ожидается, что address IP будут располагаться в сетевом byte order.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\ip_chksum_pseudo(p := input_p; proto := input_proto; proto_len := input_proto_len; src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:366](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L366) · [inet_chksum.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L95)


<a id="method-capi_6955220926bd153e"></a>
## `ip_chksum_pseudo_partial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | цепочка pbufs, над которой должна быть рассчитана контрольная сумма (часть данных IP) |
| `proto` | `u8_t` | протокол ip (используется для контрольной суммы псевдозаголовка) |
| `proto_len` | `u16_t` | длина части данных IP (используется для контрольной суммы псевдозаголовка) |
| `chksum_len` | `u16_t` | Параметр исходного C-объявления. |
| `src` | `const ip_addr_t *` | IP-адрес источника (используется для контрольной суммы псевдозаголовка) |
| `dest` | `const ip_addr_t *` | Параметр исходного C-объявления. |

```c
u16_t ip_chksum_pseudo_partial ( struct pbuf * p , u8_t proto , u16_t proto_len , u16_t chksum_len , const ip_addr_t * src , const ip_addr_t * dest )
```

ip_chksum_pseudo_partial:

Вычисляет псевдоинтернет-контрольную сумму IPv4 или IPv6, используемую TCP и UDP для цепочки pbuf.

**Результат:** контрольная сумма (как u16_t) сохраняется непосредственно в заголовке протокола.

**Форма вызова:**

```lm2
net\lwip\ip_chksum_pseudo_partial(p := input_p; proto := input_proto; proto_len := input_proto_len; chksum_len := input_chksum_len; src := input_src; dest := input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:514](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L514) · [inet_chksum.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L97)


<a id="method-capi_45f60131d2b8f63d"></a>
## `ip_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `inp` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t ip_input ( struct pbuf * p , struct netif * inp )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\ip_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip.h#L286)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e72cdd4c95e04778"></a>
## `ip_reass_init`

### Аргументы

Без аргументов.

```c
void ip_reass_init ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\ip_reass_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ip4_frag.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L70)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08cd8ecac67f1ac8"></a>
## `ip_reass_tmr`

### Аргументы

Без аргументов.

```c
void ip_reass_tmr ( void )
```

Соберите базовую function таймера для NO_SYS == 0  и 1 (!).

Должен вызываться каждую 1000 мс (определяется IP_TMR_INTERVAL).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\ip_reass_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [ip4_frag.c:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_frag.c#L121) · [ip4_frag.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_frag.h#L71)


<a id="method-capi_8c66d3294d16a594"></a>
## `ipaddr_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cp` | `const char *` | Адрес IP в представлении ascii (например, "127.0.0.1") |

```c
u32_t ipaddr_addr ( const char * cp )
```

Для обратной совместимости

Процедура интерпретации интернет-адресов Ascii.
Возвращаемое значение находится в сетевом порядке.

**Результат:** IP-адрес в порядке сети

**Форма вызова:**

```lm2
net\lwip\ipaddr_addr(cp := input_cp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip4_addr.c:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv4/ip4_addr.c#L115) · [ip4_addr.h:210](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L210) · [ip4_addr.h:213](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip4_addr.h#L213)


<a id="method-capi_9a9dfc7aa76bbcda"></a>
## `ipaddr_aton`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `cp` | `const char *` | string адреса IP для преобразования |
| `addr` | `ip_addr_t *` | результат конвертации сохраняется здесь |

```c
int ipaddr_aton ( const char * cp , ip_addr_t * addr )
```

**Результат:** 1 в случае успеха, 0 в случае ошибки.

**Форма вызова:**

```lm2
net\lwip\ipaddr_aton(cp := input_cp; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip.c:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L113) · [ip_addr.h:265](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L265)


<a id="method-capi_344b542a49ed64dd"></a>
## `ipaddr_ntoa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const ip_addr_t *` | IP-адрес в сети для конвертации |

```c
char * ipaddr_ntoa ( const ip_addr_t * addr )
```

**Результат:** pointer на глобальный статический (!) buffer, содержащий представление ASCII адреса addr.

**Форма вызова:**

```lm2
net\lwip\ipaddr_ntoa(addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip.c:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L70) · [ip_addr.h:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L263)


<a id="method-capi_09f3c6eb32f33055"></a>
## `ipaddr_ntoa_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `addr` | `const ip_addr_t *` | IP-адрес в сети для конвертации |
| `buf` | `char *` | целевой buffer, в котором хранится string |
| `buflen` | `int` | длина буфа |

```c
char * ipaddr_ntoa_r ( const ip_addr_t * addr , char * buf , int buflen )
```

**Результат:** либо pointer на buf, который теперь содержит ASCII-представление addr, либо NULL, если buf был слишком мал.

**Форма вызова:**

```lm2
net\lwip\ipaddr_ntoa_r(addr := input_addr; buf := input_buf; buflen := input_buflen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [ip.c:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ip.c#L91) · [ip_addr.h:264](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/ip_addr.h#L264)


<a id="method-capi_f74ae4d18f2aadb4"></a>
## `lwip_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `addr` | `struct sockaddr *` | Параметр исходного C-объявления. |
| `addrlen` | `socklen_t *` | Параметр исходного C-объявления. |

```c
int lwip_accept ( int s , struct sockaddr * addr , socklen_t * addrlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_accept(s := input_s; addr := input_addr; addrlen := input_addrlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L595)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1c2ebec2a8083ac5"></a>
## `lwip_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `name` | `const struct sockaddr *` | Параметр исходного C-объявления. |
| `namelen` | `socklen_t` | Параметр исходного C-объявления. |

```c
int lwip_bind ( int s , const struct sockaddr * name , socklen_t namelen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_bind(s := input_s; name := input_name; namelen := input_namelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:596](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L596)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1bf8dd8d9281e989"></a>
## `lwip_chksum_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dst` | `void *` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `len` | `u16_t` | Параметр исходного C-объявления. |

```c
u16_t lwip_chksum_copy ( void * dst , const void * src , u16_t len )
```

Безопасно, но медленно: сначала позвоните MEMCPY, затем позвоните LWIP_CHKSUM. В архитектурах с большими cache данные могут все еще находиться в cache при формировании контрольной суммы после копирования.

**Native result:** `u16_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_chksum_copy(dst := input_dst; src := input_src; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [inet_chksum.c:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/inet_chksum.c#L598) · [inet_chksum.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/inet_chksum.h#L77)


<a id="method-capi_2b649d850b1bc8af"></a>
## `lwip_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |

```c
int lwip_close ( int s )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_close(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:602](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L602)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c775303dc2512711"></a>
## `lwip_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `name` | `const struct sockaddr *` | Параметр исходного C-объявления. |
| `namelen` | `socklen_t` | Параметр исходного C-объявления. |

```c
int lwip_connect ( int s , const struct sockaddr * name , socklen_t namelen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_connect(s := input_s; name := input_name; namelen := input_namelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:603](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L603)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_928f37af39f05c8d"></a>
## `lwip_cyclic_timer`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `void *` | неиспользованный argument |

```c
void lwip_cyclic_timer ( void * arg )
```

callback таймера, которая вызывает cycl->handler() и перепланирует себя.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\lwip_cyclic_timer(arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [timeouts.c:223](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L223) · [timeouts.h:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L119)


<a id="method-capi_dff443e26cbe27f0"></a>
## `lwip_fcntl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `cmd` | `int` | Параметр исходного C-объявления. |
| `val` | `int` | Параметр исходного C-объявления. |

```c
int lwip_fcntl ( int s , int cmd , int val )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_fcntl(s := input_s; cmd := input_cmd; val := input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L626)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c9bfdff3aee62e42"></a>
## `lwip_freeaddrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ai` | `struct addrinfo *` | Параметр исходного C-объявления. |

```c
void lwip_freeaddrinfo ( struct addrinfo * ai )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\lwip_freeaddrinfo(ai := input_ai)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netdb.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L125)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9c006489c5b24766"></a>
## `lwip_fuzz_rand`

### Аргументы

Без аргументов.

```c
u32_t lwip_fuzz_rand ( void )
```

Использовать специальную воспроизводимую версию rand() для нечетких тестов?

**Native result:** `u32_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_fuzz_rand()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [arch.h:385](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/arch.h#L385) · [arch.h:390](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/arch.h#L390)


<a id="method-capi_1ef9855c36a9876f"></a>
## `lwip_getaddrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `nodename` | `const char *` | Параметр исходного C-объявления. |
| `servname` | `const char *` | Параметр исходного C-объявления. |
| `hints` | `const struct addrinfo *` | Параметр исходного C-объявления. |
| `res` | `struct addrinfo * *` | Параметр исходного C-объявления. |

```c
int lwip_getaddrinfo ( const char * nodename , const char * servname , const struct addrinfo * hints , struct addrinfo * * res )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_getaddrinfo(nodename := input_nodename; servname := input_servname; hints := input_hints; res := input_res)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netdb.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L126)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1d8db589e4f5f93e"></a>
## `lwip_gethostbyname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
struct hostent * lwip_gethostbyname ( const char * name )
```

**Native result:** `struct hostent *`.

**Форма вызова:**

```lm2
net\lwip\lwip_gethostbyname(name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netdb.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L122)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a3b7790af57db46f"></a>
## `lwip_gethostbyname_r`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `ret` | `struct hostent *` | Параметр исходного C-объявления. |
| `buf` | `char *` | Параметр исходного C-объявления. |
| `buflen` | `size_t` | Параметр исходного C-объявления. |
| `result` | `struct hostent * *` | Параметр исходного C-объявления. |
| `h_errnop` | `int *` | Параметр исходного C-объявления. |

```c
int lwip_gethostbyname_r ( const char * name , struct hostent * ret , char * buf , size_t buflen , struct hostent * * result , int * h_errnop )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_gethostbyname_r(name := input_name; ret := input_ret; buf := input_buf; buflen := input_buflen; result := input_result; h_errnop := input_h_errnop)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netdb.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netdb.h#L123)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2955d42c79e1f5fe"></a>
## `lwip_getpeername`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `name` | `struct sockaddr *` | Параметр исходного C-объявления. |
| `namelen` | `socklen_t *` | Параметр исходного C-объявления. |

```c
int lwip_getpeername ( int s , struct sockaddr * name , socklen_t * namelen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_getpeername(s := input_s; name := input_name; namelen := input_namelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:598](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L598)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ab31ae92650b714"></a>
## `lwip_getsockname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `name` | `struct sockaddr *` | Параметр исходного C-объявления. |
| `namelen` | `socklen_t *` | Параметр исходного C-объявления. |

```c
int lwip_getsockname ( int s , struct sockaddr * name , socklen_t * namelen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_getsockname(s := input_s; name := input_name; namelen := input_namelen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:599](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L599)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5b0e353bbd618ef9"></a>
## `lwip_getsockopt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `optname` | `int` | Параметр исходного C-объявления. |
| `optval` | `void *` | Параметр исходного C-объявления. |
| `optlen` | `socklen_t *` | Параметр исходного C-объявления. |

```c
int lwip_getsockopt ( int s , int level , int optname , void * optval , socklen_t * optlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_getsockopt(s := input_s; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:600](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L600)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d95e7e07688ff430"></a>
## `lwip_htonl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `u32_t` | u32_t в byte order хоста |

```c
u32_t lwip_htonl ( u32_t x )
```

Преобразуйте u32_t из хостового в сетевой byte order.

**Результат:** n в сетевом byte order

**Форма вызова:**

```lm2
net\lwip\lwip_htonl(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.c:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/def.c#L83) · [def.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L101)


<a id="method-capi_ca767eec311ea079"></a>
## `lwip_htons`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `x` | `u16_t` | u16_t в byte order хоста |

```c
u16_t lwip_htons ( u16_t x )
```

Преобразуйте u16_t из хостового в сетевой byte order.

**Результат:** n в сетевом byte order

**Форма вызова:**

```lm2
net\lwip\lwip_htons(x := input_x)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.c:69](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/def.c#L69) · [def.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L96)


<a id="method-capi_fe891894cfd73e9e"></a>
## `lwip_if_indextoname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ifindex` | `unsigned int` | Параметр исходного C-объявления. |
| `ifname` | `char *` | Параметр исходного C-объявления. |

```c
char * lwip_if_indextoname ( unsigned int ifindex , char * ifname )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
net\lwip\lwip_if_indextoname(ifindex := input_ifindex; ifname := input_ifname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [if_api.h:56](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/if_api.h#L56)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d280d3375f0e4b2d"></a>
## `lwip_if_nametoindex`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ifname` | `const char *` | Параметр исходного C-объявления. |

```c
unsigned int lwip_if_nametoindex ( const char * ifname )
```

**Native result:** `unsigned int`.

**Форма вызова:**

```lm2
net\lwip\lwip_if_nametoindex(ifname := input_ifname)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [if_api.h:57](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/if_api.h#L57)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b7dca365e3fd5af9"></a>
## `lwip_inet_ntop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `af` | `int` | Параметр исходного C-объявления. |
| `src` | `const void *` | Параметр исходного C-объявления. |
| `dst` | `char *` | Параметр исходного C-объявления. |
| `size` | `socklen_t` | Параметр исходного C-объявления. |

```c
const char * lwip_inet_ntop ( int af , const void * src , char * dst , socklen_t size )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\lwip\lwip_inet_ntop(af := input_af; src := input_src; dst := input_dst; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:627](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L627)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a77c357e5dea907a"></a>
## `lwip_inet_pton`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `af` | `int` | Параметр исходного C-объявления. |
| `src` | `const char *` | Параметр исходного C-объявления. |
| `dst` | `void *` | Параметр исходного C-объявления. |

```c
int lwip_inet_pton ( int af , const char * src , void * dst )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_inet_pton(af := input_af; src := input_src; dst := input_dst)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:628](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L628)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a3848ee657db89c"></a>
## `lwip_init`

### Аргументы

Без аргументов.

```c
void lwip_init ( void )
```

Инициализация модулей

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\lwip_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [init.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/init.h#L93) · [init.h:94](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/init.h#L94)


<a id="method-capi_bd13573fb483e6c3"></a>
## `lwip_ioctl`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `cmd` | `long` | Параметр исходного C-объявления. |
| `argp` | `void *` | Параметр исходного C-объявления. |

```c
int lwip_ioctl ( int s , long cmd , void * argp )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_ioctl(s := input_s; cmd := input_cmd; argp := input_argp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:625](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L625)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a5ff621174d189d5"></a>
## `lwip_itoa`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `result` | `char *` | Параметр исходного C-объявления. |
| `bufsize` | `size_t` | Параметр исходного C-объявления. |
| `number` | `int` | Параметр исходного C-объявления. |

```c
void lwip_itoa ( char * result , size_t bufsize , int number )
```

Это может быть #определено для itoa() или snprintf(result, bufsize, "%d", Number) в зависимости от вашей платформы.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\lwip_itoa(result := input_result; bufsize := input_bufsize; number := input_number)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.h:132](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L132) · [def.h:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L133)


<a id="method-capi_63393506bf59c0f3"></a>
## `lwip_listen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `backlog` | `int` | Параметр исходного C-объявления. |

```c
int lwip_listen ( int s , int backlog )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_listen(s := input_s; backlog := input_backlog)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:604](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L604)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5225f3cc3b280df5"></a>
## `lwip_memcmp_consttime`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s1` | `const void *` | Параметр исходного C-объявления. |
| `s2` | `const void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int lwip_memcmp_consttime ( const void * s1 , const void * s2 , size_t len )
```

Это может быть #определено для чего-то, существующего на вашей платформе. Цель этой function — сравнить memory с постоянным временем выполнения, чтобы предотвратить атаки по времени на различные части stack. Для этого, в отличие от memcmp(), она возвращает только: 0: равно!= 0: не равно.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_memcmp_consttime(s1 := input_s1; s2 := input_s2; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.h:152](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L152) · [def.h:159](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L159)


<a id="method-capi_78cb9f398c26a8e3"></a>
## `lwip_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fds` | `struct pollfd *` | Параметр исходного C-объявления. |
| `nfds` | `nfds_t` | Параметр исходного C-объявления. |
| `timeout` | `int` | Параметр исходного C-объявления. |

```c
int lwip_poll ( struct pollfd * fds , nfds_t nfds , int timeout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:623](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L623)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3fce336ac426bf1"></a>
## `lwip_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `mem` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
ssize_t lwip_read ( int s , void * mem , size_t len )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_read(s := input_s; mem := input_mem; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L606)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ed9b23111ed86056"></a>
## `lwip_readv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `iov` | `const struct iovec *` | Параметр исходного C-объявления. |
| `iovcnt` | `int` | Параметр исходного C-объявления. |

```c
ssize_t lwip_readv ( int s , const struct iovec * iov , int iovcnt )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_readv(s := input_s; iov := input_iov; iovcnt := input_iovcnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:607](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L607)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_de7570fa72eff904"></a>
## `lwip_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `mem` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
ssize_t lwip_recv ( int s , void * mem , size_t len , int flags )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_recv(s := input_s; mem := input_mem; len := input_len; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:605](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L605)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_60f403675a93888a"></a>
## `lwip_recvfrom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `mem` | `void *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |
| `from` | `struct sockaddr *` | Параметр исходного C-объявления. |
| `fromlen` | `socklen_t *` | Параметр исходного C-объявления. |

```c
ssize_t lwip_recvfrom ( int s , void * mem , size_t len , int flags , struct sockaddr * from , socklen_t * fromlen )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_recvfrom(s := input_s; mem := input_mem; len := input_len; flags := input_flags; from := input_from; fromlen := input_fromlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:608](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L608)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd5858bfadb63fd2"></a>
## `lwip_recvmsg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `message` | `struct msghdr *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
ssize_t lwip_recvmsg ( int s , struct msghdr * message , int flags )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_recvmsg(s := input_s; message := input_message; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L610)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7a5a65fc1c4b021d"></a>
## `lwip_select`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `maxfdp1` | `int` | Параметр исходного C-объявления. |
| `readset` | `fd_set *` | Параметр исходного C-объявления. |
| `writeset` | `fd_set *` | Параметр исходного C-объявления. |
| `exceptset` | `fd_set *` | Параметр исходного C-объявления. |
| `timeout` | `struct timeval *` | Параметр исходного C-объявления. |

```c
int lwip_select ( int maxfdp1 , fd_set * readset , fd_set * writeset , fd_set * exceptset , struct timeval * timeout )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_select(maxfdp1 := input_maxfdp1; readset := input_readset; writeset := input_writeset; exceptset := input_exceptset; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:619](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L619)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_504f36a5299bb072"></a>
## `lwip_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `dataptr` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
ssize_t lwip_send ( int s , const void * dataptr , size_t size , int flags )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_send(s := input_s; dataptr := input_dataptr; size := input_size; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:611](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L611)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f502b3f3d3b12b87"></a>
## `lwip_sendmsg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `message` | `const struct msghdr *` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |

```c
ssize_t lwip_sendmsg ( int s , const struct msghdr * message , int flags )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_sendmsg(s := input_s; message := input_message; flags := input_flags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:612](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L612)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_06429e1c8fe0a337"></a>
## `lwip_sendto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `dataptr` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `flags` | `int` | Параметр исходного C-объявления. |
| `to` | `const struct sockaddr *` | Параметр исходного C-объявления. |
| `tolen` | `socklen_t` | Параметр исходного C-объявления. |

```c
ssize_t lwip_sendto ( int s , const void * dataptr , size_t size , int flags , const struct sockaddr * to , socklen_t tolen )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_sendto(s := input_s; dataptr := input_dataptr; size := input_size; flags := input_flags; to := input_to; tolen := input_tolen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:613](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L613)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ae3b5af86fc8cb70"></a>
## `lwip_setsockopt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `level` | `int` | Параметр исходного C-объявления. |
| `optname` | `int` | Параметр исходного C-объявления. |
| `optval` | `const void *` | Параметр исходного C-объявления. |
| `optlen` | `socklen_t` | Параметр исходного C-объявления. |

```c
int lwip_setsockopt ( int s , int level , int optname , const void * optval , socklen_t optlen )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_setsockopt(s := input_s; level := input_level; optname := input_optname; optval := input_optval; optlen := input_optlen)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:601](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L601)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4258e281f542a082"></a>
## `lwip_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `how` | `int` | Параметр исходного C-объявления. |

```c
int lwip_shutdown ( int s , int how )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_shutdown(s := input_s; how := input_how)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:597](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L597)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_076d648319c28b5f"></a>
## `lwip_socket`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `domain` | `int` | Параметр исходного C-объявления. |
| `type` | `int` | Параметр исходного C-объявления. |
| `protocol` | `int` | Параметр исходного C-объявления. |

```c
int lwip_socket ( int domain , int type , int protocol )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_socket(domain := input_domain; type := input_type; protocol := input_protocol)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L615)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_8ef6492aa7989f4b"></a>
## `lwip_socket_thread_cleanup`

### Аргументы

Без аргументов.

```c
void lwip_socket_thread_cleanup ( void )
```

LWIP_NETCONN_SEM_PER_THREAD==1: уничтожить локальный semaphore thread

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\lwip_socket_thread_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549) · [sockets.h:549](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L549)


<a id="method-capi_22a2ca29edd13188"></a>
## `lwip_socket_thread_init`

### Аргументы

Без аргументов.

```c
void lwip_socket_thread_init ( void )
```

LWIP_NETCONN_SEM_PER_THREAD==1: Инициализация локального semaphore thread

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\lwip_socket_thread_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548) · [sockets.h:548](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L548)


<a id="method-capi_1e67ba3633783fca"></a>
## `lwip_strerr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `err` | `err_t` | Параметр исходного C-объявления. |

```c
extern const char * lwip_strerr ( err_t err )
```

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\lwip\lwip_strerr(err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [err.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/err.h#L104)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_94ca03ca4947524c"></a>
## `lwip_stricmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str1` | `const char *` | Параметр исходного C-объявления. |
| `str2` | `const char *` | Параметр исходного C-объявления. |

```c
int lwip_stricmp ( const char * str1 , const char * str2 )
```

Это может быть #определено для stricmp() или strcasecmp() в зависимости от вашей платформы.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_stricmp(str1 := input_str1; str2 := input_str2)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.h:140](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L140) · [def.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L141)


<a id="method-capi_77649a155705ca9a"></a>
## `lwip_strnicmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `str1` | `const char *` | Параметр исходного C-объявления. |
| `str2` | `const char *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
int lwip_strnicmp ( const char * str1 , const char * str2 , size_t len )
```

Это может быть #определено для strnicmp() или strncasecmp() в зависимости от вашей платформы.

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\lwip_strnicmp(str1 := input_str1; str2 := input_str2; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L136) · [def.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L137)


<a id="method-capi_b7f012a70b2ead63"></a>
## `lwip_strnistr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `token` | `const char *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
char * lwip_strnistr ( const char * buffer , const char * token , size_t n )
```

Это может быть #определено для strnistr() в зависимости от вашей платформы.

**Native result:** `char *`.

**Форма вызова:**

```lm2
net\lwip\lwip_strnistr(buffer := input_buffer; token := input_token; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.h:148](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L148) · [def.h:149](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L149)


<a id="method-capi_53dca5ee3d28554f"></a>
## `lwip_strnstr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buffer` | `const char *` | Параметр исходного C-объявления. |
| `token` | `const char *` | Параметр исходного C-объявления. |
| `n` | `size_t` | Параметр исходного C-объявления. |

```c
char * lwip_strnstr ( const char * buffer , const char * token , size_t n )
```

Это может быть #определено для strnstr() в зависимости от вашей платформы.

**Native result:** `char *`.

**Форма вызова:**

```lm2
net\lwip\lwip_strnstr(buffer := input_buffer; token := input_token; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [def.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L144) · [def.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/def.h#L145)


<a id="method-capi_9706fc665dbc48fd"></a>
## `lwip_tcp_event`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `arg` | `void *` | Параметр исходного C-объявления. |
| `pcb` | `struct tcp_pcb *` | Параметр исходного C-объявления. |
| `arg3` | `enum lwip_event` | Параметр исходного C-объявления. |
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `size` | `u16_t` | Параметр исходного C-объявления. |
| `err` | `err_t` | Параметр исходного C-объявления. |

```c
err_t lwip_tcp_event ( void * arg , struct tcp_pcb * pcb , enum lwip_event , struct pbuf * p , u16_t size , err_t err )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_tcp_event(arg := input_arg; pcb := input_pcb; arg3 := input_arg3; p := input_p; size := input_size; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.h:402](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L402)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_fe2da290ed32a205"></a>
## `lwip_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `dataptr` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |

```c
ssize_t lwip_write ( int s , const void * dataptr , size_t size )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_write(s := input_s; dataptr := input_dataptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:616](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L616)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_631f8ea62e29d528"></a>
## `lwip_writev`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `int` | Параметр исходного C-объявления. |
| `iov` | `const struct iovec *` | Параметр исходного C-объявления. |
| `iovcnt` | `int` | Параметр исходного C-объявления. |

```c
ssize_t lwip_writev ( int s , const struct iovec * iov , int iovcnt )
```

**Native result:** `ssize_t`.

**Форма вызова:**

```lm2
net\lwip\lwip_writev(s := input_s; iov := input_iov; iovcnt := input_iovcnt)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sockets.h:617](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sockets.h#L617)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6d6a60caddff84e"></a>
## `mem_calloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `count` | `mem_size_t` | количество object для размещения |
| `size` | `mem_size_t` | размер object для выделения |

```c
void * mem_calloc ( mem_size_t count , mem_size_t size )
```

Непрерывно выделяет достаточно места для object-счетчиков, размер каждого из которых составляет byte memory, и возвращает pointer на выделенную memory.

Выделенная memory заполняется byte нулевого значения.

**Результат:** pointer на выделенную memory/pointer NULL в случае ошибки

**Форма вызова:**

```lm2
net\lwip\mem_calloc(count := input_count; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mem.c:975](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/mem.c#L975) · [mem.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L75)


<a id="method-capi_439a7381a42e9d3b"></a>
## `mem_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mem` | `void *` | Параметр исходного C-объявления. |

```c
void mem_free ( void * mem )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mem_free(mem := input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mem.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4f0f881c014efef"></a>
## `mem_free_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `m` | `void *` | Параметр исходного C-объявления. |

```c
err_t mem_free_callback ( void * m )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\mem_free_callback(m := input_m)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:97](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L97)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a865ab7c4b82827b"></a>
## `mem_init`

### Аргументы

Без аргументов.

```c
void mem_init ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mem_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mem.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L72)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cbe7736a80237456"></a>
## `mem_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `size` | `mem_size_t` | Параметр исходного C-объявления. |

```c
void * mem_malloc ( mem_size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
net\lwip\mem_malloc(size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mem.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L74)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1643c0af6b43b612"></a>
## `mem_trim`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mem` | `void *` | Параметр исходного C-объявления. |
| `size` | `mem_size_t` | Параметр исходного C-объявления. |

```c
void * mem_trim ( void * mem , mem_size_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
net\lwip\mem_trim(mem := input_mem; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mem.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mem.h#L73)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1ee5a71cf5d3ada7"></a>
## `memp_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `memp_t` | бассейн, куда положить память |
| `mem` | `void *` | элемент memp для освобождения |

```c
void memp_free ( memp_t type , void * mem )
```

Поместите элемент обратно в его пул.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\memp_free(type := input_type; mem := input_mem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [memp.c:413](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/memp.c#L413) · [memp.h:149](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L149)


<a id="method-capi_0752c30bcd369819"></a>
## `memp_init`

### Аргументы

Без аргументов.

```c
void memp_init ( void )
```

Инициализирует встроенные пулы lwIP. Связанные function: memp_malloc, memp_free

Вырезает memp_memory в связанные списки для каждого type пула.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\memp_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [memp.c:217](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/memp.c#L217) · [memp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L141)


<a id="method-capi_3c6ce8233a3e4a1c"></a>
## `memp_malloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `memp_t` | Параметр исходного C-объявления. |

```c
void * memp_malloc ( memp_t type )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
net\lwip\memp_malloc(type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [memp.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c34b2a1a395fafed"></a>
## `memp_malloc_fn`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `memp_t` | Параметр исходного C-объявления. |
| `file` | `const char *` | Параметр исходного C-объявления. |
| `line` | `const int` | Параметр исходного C-объявления. |

```c
void * memp_malloc_fn ( memp_t type , const char * file , const int line )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
net\lwip\memp_malloc_fn(type := input_type; file := input_file; line := input_line)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [memp.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/memp.h#L144)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_aa863d246e086e7f"></a>
## `mib2_add_arp_entry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ni` | `struct netif *` | Параметр исходного C-объявления. |
| `ip` | `ip4_addr_t *` | Параметр исходного C-объявления. |

```c
void mib2_add_arp_entry ( struct netif * ni , ip4_addr_t * ip )
```

ARP (для atTable и ipNetToMediaTable)

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_add_arp_entry(ni := input_ni; ip := input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L150) · [snmp.h:151](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L151)


<a id="method-capi_5203b0521c95e3d5"></a>
## `mib2_add_ip4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ni` | `struct netif *` | Параметр исходного C-объявления. |

```c
void mib2_add_ip4 ( struct netif * ni )
```

IP

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_add_ip4(ni := input_ni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:158](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L158) · [snmp.h:160](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L160)


<a id="method-capi_e6d254a3a5081903"></a>
## `mib2_add_route_ip4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dflt` | `u8_t` | Параметр исходного C-объявления. |
| `ni` | `struct netif *` | Параметр исходного C-объявления. |

```c
void mib2_add_route_ip4 ( u8_t dflt , struct netif * ni )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_add_route_ip4(dflt := input_dflt; ni := input_ni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L162)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_90ed24bc31f6ab2f"></a>
## `mib2_netif_added`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ni` | `struct netif *` | Параметр исходного C-объявления. |

```c
void mib2_netif_added ( struct netif * ni )
```

сетевой интерфейс

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_netif_added(ni := input_ni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L145) · [snmp.h:146](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L146)


<a id="method-capi_fc288ed8a8dcc284"></a>
## `mib2_netif_removed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ni` | `struct netif *` | Параметр исходного C-объявления. |

```c
void mib2_netif_removed ( struct netif * ni )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_netif_removed(ni := input_ni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:147](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L147)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c3224574f1cf001d"></a>
## `mib2_remove_arp_entry`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ni` | `struct netif *` | Параметр исходного C-объявления. |
| `ip` | `ip4_addr_t *` | Параметр исходного C-объявления. |

```c
void mib2_remove_arp_entry ( struct netif * ni , ip4_addr_t * ip )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_remove_arp_entry(ni := input_ni; ip := input_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:152](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L152)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5933a92fa3dff48f"></a>
## `mib2_remove_ip4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ni` | `struct netif *` | Параметр исходного C-объявления. |

```c
void mib2_remove_ip4 ( struct netif * ni )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_remove_ip4(ni := input_ni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:161](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L161)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5d64d18566764310"></a>
## `mib2_remove_route_ip4`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `dflt` | `u8_t` | Параметр исходного C-объявления. |
| `ni` | `struct netif *` | Параметр исходного C-объявления. |

```c
void mib2_remove_route_ip4 ( u8_t dflt , struct netif * ni )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_remove_route_ip4(dflt := input_dflt; ni := input_ni)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L163)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3cb358d030f7da6"></a>
## `mib2_udp_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |

```c
void mib2_udp_bind ( struct udp_pcb * pcb )
```

UDP

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_udp_bind(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:166](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L166) · [snmp.h:168](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L168)


<a id="method-capi_28ae781bea111340"></a>
## `mib2_udp_unbind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |

```c
void mib2_udp_unbind ( struct udp_pcb * pcb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mib2_udp_unbind(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [snmp.h:169](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/snmp.h#L169)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_33f510e43b8bd59b"></a>
## `mld6_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | packet mld, p->payload, указывающая на заголовок icmpv6 |
| `inp` | `struct netif *` | нетиф, на котором был получен этот packet |

```c
void mld6_input ( struct pbuf * p , struct netif * inp )
```

Обработать входное сообщение MLD. Вызывается icmp6_input.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mld6_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L220) · [mld6.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L79)


<a id="method-capi_25a4cb7da8e8634f"></a>
## `mld6_joingroup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `srcaddr` | `const ip6_addr_t *` | ipv6-адрес (зонированный) сетевого интерфейса, который должен присоединиться к новой группе. Если IP6_ADDR_ANY6, присоединяйтесь ко всем нетифам. |
| `groupaddr` | `const ip6_addr_t *` | IPv6-адрес группы, к которой нужно присоединиться (возможно, но не обязательно зонированной) |

```c
err_t mld6_joingroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена к сети, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\mld6_joingroup(srcaddr := input_srcaddr; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L299) · [mld6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L80)


<a id="method-capi_3f07cbc5eea1ae07"></a>
## `mld6_joingroup_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, который должен присоединиться к новой группе. |
| `groupaddr` | `const ip6_addr_t *` | IPv6-адрес группы, к которой нужно присоединиться (возможно, но не обязательно зонированной) |

```c
err_t mld6_joingroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа была присоединена по сети, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\mld6_joingroup_netif(netif := input_netif; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L337) · [mld6.h:81](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L81)


<a id="method-capi_2e7a79f70ca23a16"></a>
## `mld6_leavegroup`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `srcaddr` | `const ip6_addr_t *` | ipv6-адрес (зонированный) сетевого интерфейса, который должен выйти из группы. Если IP6_ADDR_ANY6, оставить на всех нетифах |
| `groupaddr` | `const ip6_addr_t *` | ipv6-адрес группы, которую нужно покинуть (возможно, но не обязательно зонированной) |

```c
err_t mld6_leavegroup ( const ip6_addr_t * srcaddr , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в сети, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\mld6_leavegroup(srcaddr := input_srcaddr; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:391](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L391) · [mld6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L82)


<a id="method-capi_d8fc0866c21dde92"></a>
## `mld6_leavegroup_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, который должен выйти из группы. |
| `groupaddr` | `const ip6_addr_t *` | ipv6-адрес группы, которую нужно покинуть (возможно, но не обязательно зонированной) |

```c
err_t mld6_leavegroup_netif ( struct netif * netif , const ip6_addr_t * groupaddr )
```

**Результат:** ERR_OK, если группа осталась в нетифе, err_t в противном случае.

**Форма вызова:**

```lm2
net\lwip\mld6_leavegroup_netif(netif := input_netif; groupaddr := input_groupaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:427](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L427) · [mld6.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L83)


<a id="method-capi_cae7d0d9a52cc2b7"></a>
## `mld6_lookfor_group`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ifp` | `struct netif *` | сетевой интерфейс, который нужно искать |
| `addr` | `const ip6_addr_t *` | групповой IPv6-адрес для поиска |

```c
struct mld_group * mld6_lookfor_group ( struct netif * ifp , const ip6_addr_t * addr )
```

Найдите группу, к которой присоединились в нетифе.

**Результат:** структура mld_group*, если группа найдена, NULL, если группа не найдена.

**Форма вызова:**

```lm2
net\lwip\mld6_lookfor_group(ifp := input_ifp; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L135) · [mld6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L78)


<a id="method-capi_ba9da664485343fd"></a>
## `mld6_report_groups`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором сообщается о членстве в MLD |

```c
void mld6_report_groups ( struct netif * netif )
```

Сообщить о членстве в MLD для этого интерфейса

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mld6_report_groups(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L119) · [mld6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L76)


<a id="method-capi_f7fe6660942bc19f"></a>
## `mld6_stop`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, на котором останавливается обработка MLD |

```c
err_t mld6_stop ( struct netif * netif )
```

Остановить обработку MLD на интерфейсе.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\mld6_stop(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [mld6.c:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L90) · [mld6.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L75)


<a id="method-capi_960fc2472e5436cd"></a>
## `mld6_tmr`

### Аргументы

Без аргументов.

```c
void mld6_tmr ( void )
```

Периодический таймер для обработки MLD. Должен вызываться каждые MLD6_TMR_INTERVAL миллисекунды (100).

Когда срок действия member, задерживающего членство, истекает, отправляется отчет о членстве.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\mld6_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [mld6.c:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/mld6.c#L489) · [mld6.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/mld6.h#L77)


<a id="method-capi_0077a721975b5bef"></a>
## `nd6_adjust_mld_membership`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Нетиф, которому принадлежит адрес. |
| `addr_idx` | `s8_t` | index адреса. |
| `new_state` | `u8_t` | Новое состояние адреса (IP6_ADDR_). |

```c
void nd6_adjust_mld_membership ( struct netif * netif , s8_t addr_idx , u8_t new_state )
```

Состояние записи локального адреса IPv6 скоро изменится. При необходимости присоединитесь к группе многоадресной рассылки запрошенного узла для данного адреса или покиньте ее.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_adjust_mld_membership(netif := input_netif; addr_idx := input_addr_idx; new_state := input_new_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:2446](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2446) · [nd6.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L80)


<a id="method-capi_de31049dae22e6e2"></a>
## `nd6_cleanup_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | указывает на сетевой интерфейс |

```c
void nd6_cleanup_netif ( struct netif * netif )
```

Удалите все префиксы, neighbor_cache и записи маршрутизатора указанного netif.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_cleanup_netif(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:2412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2412) · [nd6.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L78)


<a id="method-capi_b4a0d16f3bf0ad06"></a>
## `nd6_clear_destination_cache`

### Аргументы

Без аргументов.

```c
void nd6_clear_destination_cache ( void )
```

Очистите cache назначения.

Эта операция может потребоваться для обеспечения согласованности в свете изменения локальных address и/или использования перехватчика шлюза.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_clear_destination_cache()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nd6.c:1647](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1647) · [nd6.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L71)


<a id="method-capi_b1a9f029ea1ca89b"></a>
## `nd6_find_route`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip6addr` | `const ip6_addr_t *` | IPv6-адрес назначения |

```c
struct netif * nd6_find_route ( const ip6_addr_t * ip6addr )
```

Найдите объявленный маршрутизатором маршрут до заданного пункта назначения. Этот маршрут может основываться на префиксе on-link или маршрутизаторе по умолчанию.

Если подходящий маршрут найден, возвращаемый netif гарантированно будет в подходящем состоянии (работает, установлено соединение) для использования для передачи packet.

**Результат:** netif, который будет использоваться для назначения, или NULL, если ничего не найдено.

**Форма вызова:**

```lm2
net\lwip\nd6_find_route(ip6addr := input_ip6addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:1772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L1772) · [nd6.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L72)


<a id="method-capi_dfdea0c0b621b850"></a>
## `nd6_get_destination_mtu`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip6addr` | `const ip6_addr_t *` | адрес назначения |
| `netif` | `struct netif *` | netif, на который будет отправлен packet |

```c
u16_t nd6_get_destination_mtu ( const ip6_addr_t * ip6addr , struct netif * netif )
```

Получите путь MTU для пункта назначения.

**Результат:** Путь MTU, если он известен, или MTU по умолчанию для netif.

**Форма вызова:**

```lm2
net\lwip\nd6_get_destination_mtu(ip6addr := input_ip6addr; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:2332](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2332) · [nd6.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L74)


<a id="method-capi_7f5410867428691d"></a>
## `nd6_get_next_hop_addr_or_queue`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Сетевой интерфейс lwIP, на который будет отправлен packet IP. |
| `q` | `struct pbuf *` | Pbuf(ы), содержащие packet IP для отправки. |
| `ip6addr` | `const ip6_addr_t *` | IPv6-адрес назначения packet. |
| `hwaddrp` | `const u8_t * *` | В случае успеха заполняется pointer на адрес HW или NULL (это означает, что packet помещен в очередь). |

```c
err_t nd6_get_next_hop_addr_or_queue ( struct netif * netif , struct pbuf * q , const ip6_addr_t * ip6addr , const u8_t * * hwaddrp )
```

packet должен быть передан в определенный пункт назначения IPv6 на определенном интерфейсе. Проверьте, сможем ли мы найти аппаратный адрес следующего перехода, который будет использоваться для packet. Если да, сообщите аппаратный адрес вызывающему абоненту, который должен использовать его для немедленной отправки packet. В противном случае поставьте packet в очередь для последующей передачи, проверяя аппаратный адрес, если это возможно.

Таким образом, эта function возвращает один из трех возможных результатов:

- ERR_OK с кодом, отличным от NULL 'hwaddrp': , вызывающий абонент должен отправить packet сейчас.
- ERR_OK с NULL 'hwaddrp':  — packet поставлен в очередь на позднее время.
- не ERR_OK: что-то пошло не так; переслать ошибку вверх по stack.

**Результат:** - ERR_OK в случае успеха, ERR_RTE, если для packet не найден маршрут, или ERR_MEM, если нехватка memory вообще запрещает отправку packet.

**Форма вызова:**

```lm2
net\lwip\nd6_get_next_hop_addr_or_queue(netif := input_netif; q := input_q; ip6addr := input_ip6addr; hwaddrp := input_hwaddrp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:2276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2276) · [nd6.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L73)


<a id="method-capi_c243659f5a6a242d"></a>
## `nd6_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | nd packet, p->payload, указывающая на заголовок icmpv6 |
| `inp` | `struct netif *` | нетиф, на котором был получен этот packet |

```c
void nd6_input ( struct pbuf * p , struct netif * inp )
```

Обработать входящее сообщение об обнаружении соседа

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L335) · [nd6.h:70](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L70)


<a id="method-capi_c9410607e4a10e11"></a>
## `nd6_reachability_hint`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ip6addr` | `const ip6_addr_t *` | адрес назначения, который, как известно, доступен по протоколу верхнего уровня (TCP) |

```c
void nd6_reachability_hint ( const ip6_addr_t * ip6addr )
```

Предоставьте процессу обнаружения соседей подсказку о том, что пункт назначения доступен. Вызывается tcp_receive при получении или отправке ACK (согласно RFC). Это полезно, чтобы избежать отправки сообщений NS каждые 30 секунд.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_reachability_hint(ip6addr := input_ip6addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:2362](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2362) · [nd6.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L76)


<a id="method-capi_42ce915fb24ba7f1"></a>
## `nd6_restart_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void nd6_restart_netif ( struct netif * netif )
```

Netif был добавлен, настроен или повторно подключен (подключение)

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_restart_netif(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [nd6.c:2480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L2480) · [nd6.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L82)


<a id="method-capi_db79dd845028272f"></a>
## `nd6_tmr`

### Аргументы

Без аргументов.

```c
void nd6_tmr ( void )
```

Периодический таймер для function обнаружения соседей:

- Обновление состояний доступности соседей.
- Обновление возраста записей cache назначения.
- Обновление таймеров аннулирования маршрутизаторов по умолчанию и префиксов каналов.
- Обновление lifetime наших address
- Выполните обнаружение дубликатов address (DAD) для наших address.
- Отправка запросов маршрутизатора

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\nd6_tmr()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [nd6.c:977](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/ipv6/nd6.c#L977) · [nd6.h:69](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/nd6.h#L69)


<a id="method-capi_7bd11d13b0541704"></a>
## `netbuf_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |
| `size` | `u16_t` | Параметр исходного C-объявления. |

```c
void * netbuf_alloc ( struct netbuf * buf , u16_t size )
```

**Native result:** `void *`.

**Форма вызова:**

```lm2
net\lwip\netbuf_alloc(buf := input_buf; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:76](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L76)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eca6672811c8f4e1"></a>
## `netbuf_chain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `head` | `struct netbuf *` | Параметр исходного C-объявления. |
| `tail` | `struct netbuf *` | Параметр исходного C-объявления. |

```c
void netbuf_chain ( struct netbuf * head , struct netbuf * tail )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netbuf_chain(head := input_head; tail := input_tail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_962fee5476d1c7ff"></a>
## `netbuf_data`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |
| `dataptr` | `void * *` | Параметр исходного C-объявления. |
| `len` | `u16_t *` | Параметр исходного C-объявления. |

```c
err_t netbuf_data ( struct netbuf * buf , void * * dataptr , u16_t * len )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netbuf_data(buf := input_buf; dataptr := input_dataptr; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6580e29311a747d"></a>
## `netbuf_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |

```c
void netbuf_delete ( struct netbuf * buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netbuf_delete(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:75](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L75)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_075ad22dedd9fce6"></a>
## `netbuf_first`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |

```c
void netbuf_first ( struct netbuf * buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netbuf_first(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L85)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3d15ad666277e384"></a>
## `netbuf_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |

```c
void netbuf_free ( struct netbuf * buf )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netbuf_free(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f21d2c06975cb73a"></a>
## `netbuf_new`

### Аргументы

Без аргументов.

```c
struct netbuf * netbuf_new ( void )
```

function сетевого buffer:

**Native result:** `struct netbuf *`.

**Форма вызова:**

```lm2
net\lwip\netbuf_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netbuf.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L73) · [netbuf.h:74](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L74)


<a id="method-capi_ec275e8d8faa3d80"></a>
## `netbuf_next`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |

```c
s8_t netbuf_next ( struct netbuf * buf )
```

**Native result:** `s8_t`.

**Форма вызова:**

```lm2
net\lwip\netbuf_next(buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f685b13f3d0e5a82"></a>
## `netbuf_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |
| `dataptr` | `const void *` | Параметр исходного C-объявления. |
| `size` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t netbuf_ref ( struct netbuf * buf , const void * dataptr , u16_t size )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netbuf_ref(buf := input_buf; dataptr := input_dataptr; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netbuf.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netbuf.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6bee189543bb6e9f"></a>
## `netconn_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `new_conn` | `struct netconn * *` | Параметр исходного C-объявления. |

```c
err_t netconn_accept ( struct netconn * conn , struct netconn * * new_conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_accept(conn := input_conn; new_conn := input_new_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:331](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L331) · [api.h:333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L333)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7cf620e70e3c3413"></a>
## `netconn_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `addr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t netconn_bind ( struct netconn * conn , const ip_addr_t * addr , u16_t port )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_bind(conn := input_conn; addr := input_addr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:323](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L323) · [api.h:326](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L326)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2557aa88f6fe24b4"></a>
## `netconn_bind_if`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `if_idx` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_bind_if ( struct netconn * conn , u8_t if_idx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_bind_if(conn := input_conn; if_idx := input_if_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:327](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L327)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a97db2c5dcda569d"></a>
## `netconn_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |

```c
err_t netconn_close ( struct netconn * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_close(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:350](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L350)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_59adbfc8da68fca5"></a>
## `netconn_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `addr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t netconn_connect ( struct netconn * conn , const ip_addr_t * addr , u16_t port )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_connect(conn := input_conn; addr := input_addr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:328](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L328)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_caf2e1fc791cd7dd"></a>
## `netconn_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |

```c
err_t netconn_delete ( struct netconn * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_delete(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L315)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b6977505c64c211c"></a>
## `netconn_disconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |

```c
err_t netconn_disconnect ( struct netconn * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_disconnect(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:329](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L329)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_014e3fec705d434c"></a>
## `netconn_err`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |

```c
err_t netconn_err ( struct netconn * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_err(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L369)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_ec0679517a7e4df3"></a>
## `netconn_getaddr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `addr` | `ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t *` | Параметр исходного C-объявления. |
| `local` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_getaddr ( struct netconn * conn , ip_addr_t * addr , u16_t * port , u8_t local )
```

Получите type сетевого подключения (в виде перечисления netconn_type).

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_getaddr(conn := input_conn; addr := input_addr; port := input_port; local := input_local)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L316) · [api.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L319)


<a id="method-capi_339aae79c03bb8cd"></a>
## `netconn_gethostbyname`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `addr` | `ip_addr_t *` | Параметр исходного C-объявления. |

```c
err_t netconn_gethostbyname ( const char * name , ip_addr_t * addr )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_gethostbyname(name := input_name; addr := input_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:364](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L364)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_eaa14f0b84bae02e"></a>
## `netconn_gethostbyname_addrtype`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `addr` | `ip_addr_t *` | Параметр исходного C-объявления. |
| `dns_addrtype` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_gethostbyname_addrtype ( const char * name , ip_addr_t * addr , u8_t dns_addrtype )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_gethostbyname_addrtype(name := input_name; addr := input_addr; dns_addrtype := input_dns_addrtype)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L361)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_077b6ee95632a86f"></a>
## `netconn_join_leave_group`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `multiaddr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `netif_addr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `join_or_leave` | `enum netconn_igmp` | Параметр исходного C-объявления. |

```c
err_t netconn_join_leave_group ( struct netconn * conn , const ip_addr_t * multiaddr , const ip_addr_t * netif_addr , enum netconn_igmp join_or_leave )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_join_leave_group(conn := input_conn; multiaddr := input_multiaddr; netif_addr := input_netif_addr; join_or_leave := input_join_or_leave)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:354](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L354)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5ff804526499c886"></a>
## `netconn_join_leave_group_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `multiaddr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `if_idx` | `u8_t` | Параметр исходного C-объявления. |
| `join_or_leave` | `enum netconn_igmp` | Параметр исходного C-объявления. |

```c
err_t netconn_join_leave_group_netif ( struct netconn * conn , const ip_addr_t * multiaddr , u8_t if_idx , enum netconn_igmp join_or_leave )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_join_leave_group_netif(conn := input_conn; multiaddr := input_multiaddr; if_idx := input_if_idx; join_or_leave := input_join_or_leave)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:356](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L356)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e56c5cb0804e786a"></a>
## `netconn_listen_with_backlog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `backlog` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_listen_with_backlog ( struct netconn * conn , u8_t backlog )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_listen_with_backlog(conn := input_conn; backlog := input_backlog)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:330](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L330)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d4040f04438be836"></a>
## `netconn_new_with_proto_and_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `t` | `enum netconn_type` | `netconn_type` |
| `proto` | `u8_t` | Параметр исходного C-объявления. |
| `callback` | `netconn_callback` | Параметр исходного C-объявления. |

```c
struct netconn * netconn_new_with_proto_and_callback ( enum netconn_type t , u8_t proto , netconn_callback callback )
```

**Native result:** `struct netconn *`.

**Форма вызова:**

```lm2
net\lwip\netconn_new_with_proto_and_callback(t := input_t; proto := input_proto; callback := input_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L307) · [api.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L312)


<a id="method-capi_e4fcdbfbfd42f9ed"></a>
## `netconn_prepare_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |

```c
err_t netconn_prepare_delete ( struct netconn * conn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_prepare_delete(conn := input_conn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:314](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L314)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d8c71afae4c71ef4"></a>
## `netconn_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `new_buf` | `struct netbuf * *` | Параметр исходного C-объявления. |

```c
err_t netconn_recv ( struct netconn * conn , struct netbuf * * new_buf )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_recv(conn := input_conn; new_buf := input_new_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:334](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L334)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4f6ff7b02de6fbe5"></a>
## `netconn_recv_tcp_pbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `new_buf` | `struct pbuf * *` | Параметр исходного C-объявления. |

```c
err_t netconn_recv_tcp_pbuf ( struct netconn * conn , struct pbuf * * new_buf )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_recv_tcp_pbuf(conn := input_conn; new_buf := input_new_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:337](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L337)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_45187cd402e08852"></a>
## `netconn_recv_tcp_pbuf_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `new_buf` | `struct pbuf * *` | Параметр исходного C-объявления. |
| `apiflags` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_recv_tcp_pbuf_flags ( struct netconn * conn , struct pbuf * * new_buf , u8_t apiflags )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_recv_tcp_pbuf_flags(conn := input_conn; new_buf := input_new_buf; apiflags := input_apiflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:338](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L338)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6728fa767630c70f"></a>
## `netconn_recv_udp_raw_netbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `new_buf` | `struct netbuf * *` | Параметр исходного C-объявления. |

```c
err_t netconn_recv_udp_raw_netbuf ( struct netconn * conn , struct netbuf * * new_buf )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_recv_udp_raw_netbuf(conn := input_conn; new_buf := input_new_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:335](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L335)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_39fa1bc4a67904cf"></a>
## `netconn_recv_udp_raw_netbuf_flags`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `new_buf` | `struct netbuf * *` | Параметр исходного C-объявления. |
| `apiflags` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_recv_udp_raw_netbuf_flags ( struct netconn * conn , struct netbuf * * new_buf , u8_t apiflags )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_recv_udp_raw_netbuf_flags(conn := input_conn; new_buf := input_new_buf; apiflags := input_apiflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:336](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L336)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_270de1054b4c21a2"></a>
## `netconn_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |

```c
err_t netconn_send ( struct netconn * conn , struct netbuf * buf )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_send(conn := input_conn; buf := input_buf)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L342)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a7ebeb83699684f2"></a>
## `netconn_sendto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `buf` | `struct netbuf *` | Параметр исходного C-объявления. |
| `addr` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t netconn_sendto ( struct netconn * conn , struct netbuf * buf , const ip_addr_t * addr , u16_t port )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_sendto(conn := input_conn; buf := input_buf; addr := input_addr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:340](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L340)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c40cf28fc55ce46a"></a>
## `netconn_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `shut_rx` | `u8_t` | Параметр исходного C-объявления. |
| `shut_tx` | `u8_t` | Параметр исходного C-объявления. |

```c
err_t netconn_shutdown ( struct netconn * conn , u8_t shut_rx , u8_t shut_tx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_shutdown(conn := input_conn; shut_rx := input_shut_rx; shut_tx := input_shut_tx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:351](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L351)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_41efdedaa1c19776"></a>
## `netconn_tcp_recvd`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `len` | `size_t` | Параметр исходного C-объявления. |

```c
err_t netconn_tcp_recvd ( struct netconn * conn , size_t len )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_tcp_recvd(conn := input_conn; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:339](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L339)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_17a2a5153f434b06"></a>
## `netconn_thread_cleanup`

### Аргументы

Без аргументов.

```c
void netconn_thread_cleanup ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netconn_thread_cleanup()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [api.h:422](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L422)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_153192d86c52bb8e"></a>
## `netconn_thread_init`

### Аргументы

Без аргументов.

```c
void netconn_thread_init ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netconn_thread_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [api.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L421)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d1460d09a8475405"></a>
## `netconn_write_partly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `dataptr` | `const void *` | Параметр исходного C-объявления. |
| `size` | `size_t` | Параметр исходного C-объявления. |
| `apiflags` | `u8_t` | Параметр исходного C-объявления. |
| `bytes_written` | `size_t *` | Параметр исходного C-объявления. |

```c
err_t netconn_write_partly ( struct netconn * conn , const void * dataptr , size_t size , u8_t apiflags , size_t * bytes_written )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_write_partly(conn := input_conn; dataptr := input_dataptr; size := input_size; apiflags := input_apiflags; bytes_written := input_bytes_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:343](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L343)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7677eb51815eb520"></a>
## `netconn_write_vectors_partly`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `conn` | `struct netconn *` | Параметр исходного C-объявления. |
| `vectors` | `struct netvector *` | Параметр исходного C-объявления. |
| `vectorcnt` | `u16_t` | Параметр исходного C-объявления. |
| `apiflags` | `u8_t` | Параметр исходного C-объявления. |
| `bytes_written` | `size_t *` | Параметр исходного C-объявления. |

```c
err_t netconn_write_vectors_partly ( struct netconn * conn , struct netvector * vectors , u16_t vectorcnt , u8_t apiflags , size_t * bytes_written )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netconn_write_vectors_partly(conn := input_conn; vectors := input_vectors; vectorcnt := input_vectorcnt; apiflags := input_apiflags; bytes_written := input_bytes_written)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [api.h:345](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/api.h#L345)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_35529b994836cf07"></a>
## `netif_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `ipaddr` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `netmask` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `gw` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `state` | `void *` | Параметр исходного C-объявления. |
| `init` | `netif_init_fn` | Параметр исходного C-объявления. |
| `input` | `netif_input_fn` | Параметр исходного C-объявления. |

```c
struct netif * netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )
```

**Native result:** `struct netif *`.

**Форма вызова:**

```lm2
net\lwip\netif_add(netif := input_netif; ipaddr := input_ipaddr; netmask := input_netmask; gw := input_gw; state := input_state; init := input_init; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:434](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L434)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a204c6682593bc24"></a>
## `netif_add_ext_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `callback` | `netif_ext_callback_t *` | pointer на structure прослушивателя |
| `fn` | `netif_ext_callback_fn` | callback |

```c
void netif_add_ext_callback ( netif_ext_callback_t * callback , netif_ext_callback_fn fn )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_add_ext_callback(callback := input_callback; fn := input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1790](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1790) · [netif.h:679](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L679)


<a id="method-capi_158dcf23e8be74fe"></a>
## `netif_add_ip6_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, чтобы добавить адрес |
| `ip6addr` | `const ip6_addr_t *` | адрес для добавления |
| `chosen_idx` | `s8_t *` | если != NULL, здесь будет сохранен выбранный index IPv6-адреса. |

```c
err_t netif_add_ip6_address ( struct netif * netif , const ip6_addr_t * ip6addr , s8_t * chosen_idx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netif_add_ip6_address(netif := input_netif; ip6addr := input_ip6addr; chosen_idx := input_chosen_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1610](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1610) · [netif.h:542](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L542)


<a id="method-capi_8f38614b7a99fd66"></a>
## `netif_add_noaddr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `state` | `void *` | Параметр исходного C-объявления. |
| `init` | `netif_init_fn` | Параметр исходного C-объявления. |
| `input` | `netif_input_fn` | Параметр исходного C-объявления. |

```c
struct netif * netif_add_noaddr ( struct netif * netif , void * state , netif_init_fn init , netif_input_fn input )
```

**Native result:** `struct netif *`.

**Форма вызова:**

```lm2
net\lwip\netif_add_noaddr(netif := input_netif; state := input_state; init := input_init; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:431](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L431)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03593eb47009e65d"></a>
## `netif_alloc_client_data_id`

### Аргументы

Без аргументов.

```c
u8_t netif_alloc_client_data_id ( void )
```

**Native result:** `u8_t`.

**Форма вызова:**

```lm2
net\lwip\netif_alloc_client_data_id()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netif.h:231](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L231)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9d7272d93c0cf265"></a>
## `netif_create_ip6_linklocal_address`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif для создания адреса |
| `from_mac_48bit` | `u8_t` | if != 0, предположим, что hwadr представляет собой 48-битный адрес MAC (стандартное преобразование). if == 0, используйте hwaddr непосредственно как интерфейс ID. |

```c
void netif_create_ip6_linklocal_address ( struct netif * netif , u8_t from_mac_48bit )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_create_ip6_linklocal_address(netif := input_netif; from_mac_48bit := input_from_mac_48bit)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1544](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1544) · [netif.h:541](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L541)


<a id="method-capi_f4b723c11549279b"></a>
## `netif_find`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | имя netif (например, netif->name) плюс объединенное число в представлении ascii (например, 'en0') |

```c
struct netif * netif_find ( const char * name )
```

Возвращает сетевой интерфейс по его имени. Имя имеет вид "et0", где первые две буквы — это field "name" в structure netif, а цифра — в field num в той же structure.

**Native result:** `struct netif *`.

**Форма вызова:**

```lm2
net\lwip\netif_find(name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1749](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1749) · [netif.h:444](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L444) · [netif.h:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L448)


<a id="method-capi_a0295b7154379415"></a>
## `netif_get_by_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idx` | `u8_t` | index netif, чтобы найти |

```c
struct netif * netif_get_by_index ( u8_t idx )
```

**Native result:** `struct netif *`.

**Форма вызова:**

```lm2
net\lwip\netif_get_by_index(idx := input_idx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1725](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1725) · [netif.h:575](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L575)


<a id="method-capi_7b60527f0073ecca"></a>
## `netif_get_ip6_addr_match`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | нетиф для проверки |
| `ip6addr` | `const ip6_addr_t *` | IPv6-адрес, чтобы найти |

```c
s8_t netif_get_ip6_addr_match ( struct netif * netif , const ip6_addr_t * ip6addr )
```

Проверяет, присутствует ли конкретный локальный адрес в netif, и возвращает его index. В зависимости от его состояния он может быть назначен или не назначен интерфейсу (согласно терминологии RFC).

Данный адрес может быть зонирован или не зонирован (т. е. иметь index зоны, отличный от IP6_NO_ZONE). Если адрес зонирован, он должен иметь правильную зону для данного нетифа, иначе совпадение не будет найдено.

**Результат:** >= 0: адрес найден, это его index -1: адрес не найден в этом нетифе

**Форма вызова:**

```lm2
net\lwip\netif_get_ip6_addr_match(netif := input_netif; ip6addr := input_ip6addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1505](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1505) · [netif.h:540](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L540)


<a id="method-capi_feefafc097b56ff4"></a>
## `netif_get_loopif`

### Аргументы

Без аргументов.

```c
struct netif * netif_get_loopif ( void )
```

**Native result:** `struct netif *`.

**Форма вызова:**

```lm2
net\lwip\netif_get_loopif()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netif.h:690](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L690)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4c979b25e57cf4bb"></a>
## `netif_index_to_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `idx` | `u8_t` | index интерфейса netif |
| `name` | `char *` | buffer char размером не менее NETIF_NAMESIZE byte. |

```c
char * netif_index_to_name ( u8_t idx , char * name )
```

**Native result:** `char *`.

**Форма вызова:**

```lm2
net\lwip\netif_index_to_name(idx := input_idx; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1703](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1703) · [netif.h:574](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L574)


<a id="method-capi_5d18722e49727f89"></a>
## `netif_init`

### Аргументы

Без аргументов.

```c
void netif_init ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netif.h:429](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L429)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_abd89e473fe62380"></a>
## `netif_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `inp` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t netif_input ( struct pbuf * p , struct netif * inp )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netif_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:529](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L529)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c8642f30d3661118"></a>
## `netif_invoke_ext_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | netif, на который влияют изменения |
| `reason` | `netif_nsc_reason_t` | изменить причину |
| `args` | `const netif_ext_callback_args_t *` | зависит от причины, см. описание причины |

```c
void netif_invoke_ext_callback ( struct netif * netif , netif_nsc_reason_t reason , const netif_ext_callback_args_t * args )
```

Вызвать расширенное событие состояния netif

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_invoke_ext_callback(netif := input_netif; reason := input_reason; args := input_args)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1840](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1840) · [netif.h:681](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L681)


<a id="method-capi_83bfd2befb82d702"></a>
## `netif_ip6_addr_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `addr_idx` | `s8_t` | index IPv6-адреса |
| `addr6` | `const ip6_addr_t *` | новый IPv6-адрес |

```c
void netif_ip6_addr_set ( struct netif * netif , s8_t addr_idx , const ip6_addr_t * addr6 )
```

**Native result:** `void`.

примечание: вызовите netif_ip6_addr_set_state(), чтобы установить действительный/желательный адрес.

**Форма вызова:**

```lm2
net\lwip\netif_ip6_addr_set(netif := input_netif; addr_idx := input_addr_idx; addr6 := input_addr6)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1359](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1359) · [netif.h:534](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L534) · [netif.h:536](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L536)


<a id="method-capi_f165209ce296f021"></a>
## `netif_ip6_addr_set_parts`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `addr_idx` | `s8_t` | index IPv6-адреса |
| `i0` | `u32_t` | word0 нового IPv6-адреса |
| `i1` | `u32_t` | word1 нового IPv6-адреса |
| `i2` | `u32_t` | word2 нового IPv6-адреса |
| `i3` | `u32_t` | word3 нового IPv6-адреса |

```c
void netif_ip6_addr_set_parts ( struct netif * netif , s8_t addr_idx , u32_t i0 , u32_t i1 , u32_t i2 , u32_t i3 )
```

Измените IPv6-адрес сетевого интерфейса (внутренняя версия 4 * u32_t)).

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_ip6_addr_set_parts(netif := input_netif; addr_idx := input_addr_idx; i0 := input_i0; i1 := input_i1; i2 := input_i2; i3 := input_i3)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1381](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1381) · [netif.h:537](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L537)


<a id="method-capi_8a800cd23640b783"></a>
## `netif_ip6_addr_set_state`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `addr_idx` | `s8_t` | index IPv6-адреса |
| `state` | `u8_t` | новое состояние адреса IPv6 |

```c
void netif_ip6_addr_set_state ( struct netif * netif , s8_t addr_idx , u8_t state )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_ip6_addr_set_state(netif := input_netif; addr_idx := input_addr_idx; state := input_state)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1438](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1438) · [netif.h:539](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L539)


<a id="method-capi_ffc15dab90e065ea"></a>
## `netif_loop_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | structure сетевого интерфейса lwip |
| `p` | `struct pbuf *` | packet (IP) на 'send' |

```c
err_t netif_loop_output ( struct netif * netif , struct pbuf * p )
```

**Результат:** ERR_OK, если packet отправлен. ERR_MEM, если не удалось выделить pbuf, используемый для копирования packet.

**Форма вызова:**

```lm2
net\lwip\netif_loop_output(netif := input_netif; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1107) · [netif.h:522](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L522)


<a id="method-capi_1d0923af3de69e40"></a>
## `netif_name_to_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | имя нетифа |

```c
u8_t netif_name_to_index ( const char * name )
```

**Native result:** `u8_t`.

**Форма вызова:**

```lm2
net\lwip\netif_name_to_index(name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1685](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1685) · [netif.h:573](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L573)


<a id="method-capi_f575f96bfec1aa93"></a>
## `netif_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void netif_poll ( struct netif * netif )
```

Вызовите netif_poll() в основном цикле вашего приложения. Это сделано для предотвращения повторного входа в нереентерабельные function, такие как tcp_input(). packet, переданные в netif_loop_output(), помещаются в список, который передается в netif->input() с помощью netif_poll().

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_poll(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1247](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1247) · [netif.h:523](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L523)


<a id="method-capi_522e0a31b7c9120b"></a>
## `netif_poll_all`

### Аргументы

Без аргументов.

```c
void netif_poll_all ( void )
```

Вызывает netif_poll() для каждого нетифа в netif_list.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_poll_all()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [netif.c:1320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1320) · [netif.h:525](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L525)


<a id="method-capi_04871a337bcf44d4"></a>
## `netif_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс, который нужно удалить |

```c
void netif_remove ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_remove(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:759](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L759) · [netif.h:442](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L442)


<a id="method-capi_e8d72d0d47d1d530"></a>
## `netif_remove_ext_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `callback` | `netif_ext_callback_t *` | pointer на structure прослушивателя |

```c
void netif_remove_ext_callback ( netif_ext_callback_t * callback )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_remove_ext_callback(callback := input_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:1808](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L1808) · [netif.h:680](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L680)


<a id="method-capi_f65d1973a0cb9b82"></a>
## `netif_set_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `ipaddr` | `const ip4_addr_t *` | новый адрес IP |
| `netmask` | `const ip4_addr_t *` | новая сетевая маска |
| `gw` | `const ip4_addr_t *` | новый шлюз по умолчанию |

```c
void netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_addr(netif := input_netif; ipaddr := input_ipaddr; netmask := input_netmask; gw := input_gw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:670](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L670) · [netif.h:437](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L437)


<a id="method-capi_b269b28cb5e4ff12"></a>
## `netif_set_default`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс по умолчанию |

```c
void netif_set_default ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_default(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:843](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L843) · [netif.h:450](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L450)


<a id="method-capi_16635fd59f351bde"></a>
## `netif_set_down`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void netif_set_down ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_down(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:475](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L475)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_0cebaa745abd6dc5"></a>
## `netif_set_gw`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `gw` | `const ip4_addr_t *` | новый шлюз по умолчанию |

```c
void netif_set_gw ( struct netif * netif , const ip4_addr_t * gw )
```

**Native result:** `void`.

примечание: вызовите netif_set_addr(), если вы также хотите изменить IP-адрес и маску сети.

**Форма вызова:**

```lm2
net\lwip\netif_set_gw(netif := input_netif; gw := input_gw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L634) · [netif.h:455](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L455)


<a id="method-capi_9269998fdd5a4e05"></a>
## `netif_set_ipaddr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `ipaddr` | `const ip4_addr_t *` | новый адрес IP |

```c
void netif_set_ipaddr ( struct netif * netif , const ip4_addr_t * ipaddr )
```

**Native result:** `void`.

примечание: вызовите netif_set_addr(), если вы также хотите изменить маску сети и шлюз по умолчанию.

**Форма вызова:**

```lm2
net\lwip\netif_set_ipaddr(netif := input_netif; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:512](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L512) · [netif.h:453](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L453)


<a id="method-capi_fe218f40c8657c6c"></a>
## `netif_set_link_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `link_callback` | `netif_status_callback_fn` | Параметр исходного C-объявления. |

```c
void netif_set_link_callback ( struct netif * netif , netif_status_callback_fn link_callback )
```

Спросить, активна ли ссылка

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_link_callback(netif := input_netif; link_callback := input_link_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L490) · [netif.h:494](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L494)


<a id="method-capi_4a43a6c6f8c6acc2"></a>
## `netif_set_link_down`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void netif_set_link_down ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_link_down(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L489)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_00d2eb4c22c1f45a"></a>
## `netif_set_link_up`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void netif_set_link_up ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_link_up(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L488)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_44ce142747b79a91"></a>
## `netif_set_netmask`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | сетевой интерфейс изменить |
| `netmask` | `const ip4_addr_t *` | новая сетевая маска |

```c
void netif_set_netmask ( struct netif * netif , const ip4_addr_t * netmask )
```

**Native result:** `void`.

примечание: вызовите netif_set_addr(), если вы также хотите изменить IP-адрес и шлюз по умолчанию.

**Форма вызова:**

```lm2
net\lwip\netif_set_netmask(netif := input_netif; netmask := input_netmask)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.c:572](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/netif.c#L572) · [netif.h:454](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L454)


<a id="method-capi_7673b90c0527cf01"></a>
## `netif_set_remove_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `remove_callback` | `netif_status_callback_fn` | Параметр исходного C-объявления. |

```c
void netif_set_remove_callback ( struct netif * netif , netif_status_callback_fn remove_callback )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_remove_callback(netif := input_netif; remove_callback := input_remove_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:485](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L485)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_83f5b2991594798d"></a>
## `netif_set_status_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `status_callback` | `netif_status_callback_fn` | Параметр исходного C-объявления. |

```c
void netif_set_status_callback ( struct netif * netif , netif_status_callback_fn status_callback )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_status_callback(netif := input_netif; status_callback := input_status_callback)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L476) · [netif.h:482](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L482)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_21727c4f53e30489"></a>
## `netif_set_up`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |

```c
void netif_set_up ( struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\netif_set_up(netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netif.h:474](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netif.h#L474)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_df342eb4b91db5a3"></a>
## `netifapi_arp_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ipaddr` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `ethaddr` | `struct eth_addr *` | Параметр исходного C-объявления. |
| `type` | `enum netifapi_arp_entry` | Параметр исходного C-объявления. |

```c
err_t netifapi_arp_add ( const ip4_addr_t * ipaddr , struct eth_addr * ethaddr , enum netifapi_arp_entry type )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_arp_add(ipaddr := input_ipaddr; ethaddr := input_ethaddr; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L65) · [netifapi.h:66](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L66)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c1812061a00274e2"></a>
## `netifapi_arp_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ipaddr` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `type` | `enum netifapi_arp_entry` | Параметр исходного C-объявления. |

```c
err_t netifapi_arp_remove ( const ip4_addr_t * ipaddr , enum netifapi_arp_entry type )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_arp_remove(ipaddr := input_ipaddr; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:67](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L67) · [netifapi.h:68](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L68)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_edd96b6887cb2dd3"></a>
## `netifapi_netif_add`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `ipaddr` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `netmask` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `gw` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `state` | `void *` | Параметр исходного C-объявления. |
| `init` | `netif_init_fn` | Параметр исходного C-объявления. |
| `input` | `netif_input_fn` | Параметр исходного C-объявления. |

```c
err_t netifapi_netif_add ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw , void * state , netif_init_fn init , netif_input_fn input )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_netif_add(netif := input_netif; ipaddr := input_ipaddr; netmask := input_netmask; gw := input_gw; state := input_state; init := input_init; input := input_input)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:71](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L71)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_613a2e0e994f9dfb"></a>
## `netifapi_netif_common`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `voidfunc` | `netifapi_void_fn` | Параметр исходного C-объявления. |
| `errtfunc` | `netifapi_errt_fn` | Параметр исходного C-объявления. |

```c
err_t netifapi_netif_common ( struct netif * netif , netifapi_void_fn voidfunc , netifapi_errt_fn errtfunc )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_netif_common(netif := input_netif; voidfunc := input_voidfunc; errtfunc := input_errtfunc)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_cd9b1fd312e9f766"></a>
## `netifapi_netif_index_to_name`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `index` | `u8_t` | Параметр исходного C-объявления. |
| `name` | `char *` | Параметр исходного C-объявления. |

```c
err_t netifapi_netif_index_to_name ( u8_t index , char * name )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_netif_index_to_name(index := input_index; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:87](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L87) · [netifapi.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L88)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d0a145bd2ffb61d9"></a>
## `netifapi_netif_name_to_index`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | Параметр исходного C-объявления. |
| `index` | `u8_t *` | Параметр исходного C-объявления. |

```c
err_t netifapi_netif_name_to_index ( const char * name , u8_t * index )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_netif_name_to_index(name := input_name; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L85) · [netifapi.h:86](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L86)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_08a0c12a16e9916c"></a>
## `netifapi_netif_set_addr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `ipaddr` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `netmask` | `const ip4_addr_t *` | Параметр исходного C-объявления. |
| `gw` | `const ip4_addr_t *` | Параметр исходного C-объявления. |

```c
err_t netifapi_netif_set_addr ( struct netif * netif , const ip4_addr_t * ipaddr , const ip4_addr_t * netmask , const ip4_addr_t * gw )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\netifapi_netif_set_addr(netif := input_netif; ipaddr := input_ipaddr; netmask := input_netmask; gw := input_gw)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [netifapi.h:78](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/netifapi.h#L78)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3673f12eb7816299"></a>
## `pbuf_add_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf, чтобы изменить размер заголовка. |
| `header_size_increment` | `size_t` | Количество byte для увеличения размера заголовка, что увеличивает размер pbuf. Новое пространство находится спереди. Если header_size_increment равен 0, эта function ничего не делает и возвращает успешный результат.  Размер buffer type PBUF_ROM и PBUF_REF не может быть увеличен, поэтому вызов завершится неудачно. Выполняется проверка того, что увеличение размера заголовка не перемещает pointer payload перед началом buffer. |

```c
u8_t pbuf_add_header ( struct pbuf * p , size_t header_size_increment )
```

Корректирует pointer payload для отображения заголовков в payload.

Корректирует pointer ->payload так, чтобы в payload pbuf появилось место для заголовка.

field ->payload, ->tot_len и ->len настроены.

**Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

**Форма вызова:**

```lm2
net\lwip\pbuf_add_header(p := input_p; header_size_increment := input_header_size_increment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:535](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L535) · [pbuf.h:288](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L288)


<a id="method-capi_f8a1dfc1fd2cd4bb"></a>
## `pbuf_add_header_force`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `header_size_increment` | `size_t` | Параметр исходного C-объявления. |

```c
u8_t pbuf_add_header_force ( struct pbuf * p , size_t header_size_increment )
```

То же, что `pbuf_add_header`, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

**Native result:** `u8_t`.

**Форма вызова:**

```lm2
net\lwip\pbuf_add_header_force(p := input_p; header_size_increment := input_header_size_increment)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:561](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L561) · [pbuf.h:289](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L289)


<a id="method-capi_d27c9a6134b27af4"></a>
## `pbuf_alloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `pbuf_layer` | размер заголовка |
| `length` | `u16_t` | размер payload pbuf |
| `type` | `pbuf_type` | этот parameter определяет, как и где должен быть выделен pbuf следующим образом:  - PBUF_RAM: буферная memory для pbuf выделяется как один большой фрагмент. Сюда также входят заголовки протоколов. - PBUF_ROM: для pbuf не выделяется буферная memory, даже для заголовков протоколов. Дополнительные заголовки должны быть добавлены путем выделения еще одного pbuf и цепочки в начале pbuf ROM. Предполагается, что используемая memory действительно аналогична ROM в том смысле, что она неизменна и не будет изменена. Динамическую memory обычно не следует подключать к pbufs PBUF_ROM. Вместо этого используйте PBUF_REF. - PBUF_REF: для pbuf не выделяется буферная memory, даже для заголовков протоколов. Предполагается, что pbuf используется только в одном thread. Если pbuf попадает в очередь, необходимо вызвать pbuf_take для копирования buffer. - PBUF_POOL: pbuf выделяется как цепочка pbuf, причем pbufs из пула pbuf выделяется во время pbuf_init(). |

```c
struct pbuf * pbuf_alloc ( pbuf_layer l , u16_t length , pbuf_type type )
```

Инициализирует модуль pbuf. На данный момент этот вызов пуст, но может стать пустым в будущем.

**Результат:** выделенный pbuf. Если выделено несколько pbuf, это первый pbuf в цепочке pbuf.

**Форма вызова:**

```lm2
net\lwip\pbuf_alloc(l := input_l; length := input_length; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:193](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L193) · [pbuf.h:272](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L272) · [pbuf.h:275](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L275)


<a id="method-capi_f608665e3e9667c2"></a>
## `pbuf_alloc_reference`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `payload` | `void *` | упомянутая payload |
| `length` | `u16_t` | размер payload pbuf |
| `type` | `pbuf_type` | этот parameter определяет, как и где должен быть выделен pbuf следующим образом:  - PBUF_ROM: Предполагается, что используемая memory действительно аналогична ROM в том смысле, что она неизменна и не будет изменена. Динамическую memory обычно не следует подключать к pbufs PBUF_ROM. Вместо этого используйте PBUF_REF. - PBUF_REF: Предполагается, что pbuf используется только в одном thread. Если pbuf попадает в очередь, то следует вызвать pbuf_take для копирования buffer. |

```c
struct pbuf * pbuf_alloc_reference ( void * payload , u16_t length , pbuf_type type )
```

**Результат:** выделенный pbuf.

**Форма вызова:**

```lm2
net\lwip\pbuf_alloc_reference(payload := input_payload; length := input_length; type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L304) · [pbuf.h:276](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L276)


<a id="method-capi_57e08556a47fae8e"></a>
## `pbuf_alloced_custom`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `pbuf_layer` | размер заголовка |
| `length` | `u16_t` | размер payload pbuf |
| `type` | `pbuf_type` | type pbuf (используется только для соответствующей обработки pbuf, поскольку эта function не выделяет memory) |
| `p` | `struct pbuf_custom *` | pointer на пользовательский pbuf для инициализации (уже выделен) |
| `payload_mem` | `void *` | pointer на buffer, который используется для payload и заголовков, должен быть как минимум достаточно большим, чтобы вместить 'length' плюс размер заголовка; может быть NULL, если он будет установлен позже. внимание: за правильное alignment этого buffer отвечает вызывающая сторона!! |
| `payload_mem_len` | `u16_t` | размер buffer 'payload_mem' должен быть как минимум достаточно большим, чтобы вместить 'length' плюс размер заголовка |

```c
struct pbuf * pbuf_alloced_custom ( pbuf_layer l , u16_t length , pbuf_type type , struct pbuf_custom * p , void * payload_mem , u16_t payload_mem_len )
```

**Native result:** `struct pbuf *`.

**Форма вызова:**

```lm2
net\lwip\pbuf_alloced_custom(l := input_l; length := input_length; type := input_type; p := input_p; payload_mem := input_payload_mem; payload_mem_len := input_payload_mem_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:347](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L347) · [pbuf.h:278](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L278)


<a id="method-capi_9a0600b62305ce72"></a>
## `pbuf_cat`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `head` | `struct pbuf *` | Параметр исходного C-объявления. |
| `tail` | `struct pbuf *` | Параметр исходного C-объявления. |

```c
void pbuf_cat ( struct pbuf * head , struct pbuf * tail )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\pbuf_cat(head := input_head; tail := input_tail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.h:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L295)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c6538354f7bb674f"></a>
## `pbuf_chain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `head` | `struct pbuf *` | голова pbuf (цепочка) |
| `tail` | `struct pbuf *` | хвост pbuf (цепочка) |

```c
void pbuf_chain ( struct pbuf * head , struct pbuf * tail )
```

**Native result:** `void`.

примечание: pbufs должны принадлежать одному и тому же packet.
примечание: MAY не может быть вызван в queue packet.

field ->tot_len всех pbufs головной цепочки скорректированы.
field ->next последнего pbuf головной цепочки корректируется.
field ->ref первого pbuf хвостовой цепочки настраивается.

**Форма вызова:**

```lm2
net\lwip\pbuf_chain(head := input_head; tail := input_tail)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:882](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L882) · [pbuf.h:296](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L296)


<a id="method-capi_5e9b6def63c2017b"></a>
## `pbuf_clen`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | первый pbuf цепочки |

```c
u16_t pbuf_clen ( const struct pbuf * p )
```

Подсчитать количество pbuf в цепочке

**Результат:** количество pbuf в цепочке

**Форма вызова:**

```lm2
net\lwip\pbuf_clen(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:806](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L806) · [pbuf.h:294](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L294)


<a id="method-capi_f5eb6af44d0edd77"></a>
## `pbuf_clone`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `l` | `pbuf_layer` | pbuf_layer нового pbuf |
| `type` | `pbuf_type` | этот parameter определяет, как и где должен быть выделен pbuf (@see pbuf_alloc()) |
| `p` | `struct pbuf *` | исходный файл pbuf |

```c
struct pbuf * pbuf_clone ( pbuf_layer l , pbuf_type type , struct pbuf * p )
```

**Результат:** новый pbuf или NULL, если выделение не удалось

**Форма вызова:**

```lm2
net\lwip\pbuf_clone(l := input_l; type := input_type; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1333](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1333) · [pbuf.h:306](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L306)


<a id="method-capi_2a5185e81d1af10d"></a>
## `pbuf_coalesce`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | исходный файл pbuf |
| `layer` | `pbuf_layer` | pbuf_layer нового pbuf |

```c
struct pbuf * pbuf_coalesce ( struct pbuf * p , pbuf_layer layer )
```

**Результат:** новый одиночный pbuf (p->следующий — NULL) или старый pbuf, если выделение не удалось

**Форма вызова:**

```lm2
net\lwip\pbuf_coalesce(p := input_p; layer := input_layer)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1304) · [pbuf.h:305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L305)


<a id="method-capi_5a8e5eaaa2b90886"></a>
## `pbuf_copy`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_to` | `struct pbuf *` | pbuf назначение копии |
| `p_from` | `const struct pbuf *` | pbuf источник копии |

```c
err_t pbuf_copy ( struct pbuf * p_to , const struct pbuf * p_from )
```

**Результат:** ERR_OK, если pbuf был скопирован. ERR_ARG, если один из pbufs — NULL или p_to недостаточно велик, чтобы вместить p_from
ERR_VAL , если какой-либо из pbufs является частью queue.

**Форма вызова:**

```lm2
net\lwip\pbuf_copy(p_to := input_p_to; p_from := input_p_from)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:947](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L947) · [pbuf.h:298](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L298)


<a id="method-capi_fc3d521819fc1b48"></a>
## `pbuf_copy_partial`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | pbuf, из которого копировать данные |
| `dataptr` | `void *` | buffer, предоставленный приложением |
| `len` | `u16_t` | длина копируемых данных (dataptr должен быть достаточно большим). Будет скопировано не более buf->tot_len, независимо от длины. |
| `offset` | `u16_t` | offset в buffer packet, откуда начать копирование len byte |

```c
u16_t pbuf_copy_partial ( const struct pbuf * p , void * dataptr , u16_t len , u16_t offset )
```

**Результат:** количество скопированных byte или 0 в случае сбоя

**Форма вызова:**

```lm2
net\lwip\pbuf_copy_partial(p := input_p; dataptr := input_dataptr; len := input_len; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1048](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1048) · [pbuf.h:300](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L300)


<a id="method-capi_853cd65c1eacffcb"></a>
## `pbuf_copy_partial_pbuf`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p_to` | `struct pbuf *` | pbuf назначение копии |
| `p_from` | `const struct pbuf *` | pbuf источник копии |
| `copy_len` | `u16_t` | количество byte для копирования |
| `offset` | `u16_t` | offset в целевом pbuf, куда копировать |

```c
err_t pbuf_copy_partial_pbuf ( struct pbuf * p_to , const struct pbuf * p_from , u16_t copy_len , u16_t offset )
```

**Результат:** ERR_OK, если были скопированы byte copy_len. ERR_ARG, если один из pbufs — NULL или p_from короче, чем copy_len, или p_to недостаточно велик, чтобы хранить copy_len по offset. ERR_VAL, если какой-либо из pbufs является частью queue.

**Форма вызова:**

```lm2
net\lwip\pbuf_copy_partial_pbuf(p_to := input_p_to; p_from := input_p_from; copy_len := input_copy_len; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:971](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L971) · [pbuf.h:299](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L299)


<a id="method-capi_38cb854d2ed0a991"></a>
## `pbuf_dechain`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf для расцепления |

```c
struct pbuf * pbuf_dechain ( struct pbuf * p )
```

Отключает первый pbuf от последующих pbuf в цепочке.

Делает field p->tot_len равным p->len.

**Результат:** остаток цепочки pbuf или NULL, если он был освобожден.

Примечание. Не может быть вызван в queue packet.

**Форма вызова:**

```lm2
net\lwip\pbuf_dechain(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:908](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L908) · [pbuf.h:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L297)


<a id="method-capi_175eba5d46b20ad3"></a>
## `pbuf_fill_chksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf для копирования данных в |
| `start_offset` | `u16_t` | offset p->payload, куда копировать данные |
| `dataptr` | `const void *` | данные для копирования в pbuf |
| `len` | `u16_t` | длина данных для копирования в pbuf |
| `chksum` | `u16_t *` | pointer на контрольную сумму, которая обновляется |

```c
err_t pbuf_fill_chksum ( struct pbuf * p , u16_t start_offset , const void * dataptr , u16_t len , u16_t * chksum )
```

Копирует данные в один pbuf (*не* в queue pbuf!) и обновляет контрольную сумму во время копирования.

**Результат:** ERR_OK в случае успеха, еще одна ошибка, если данные не помещаются в (первый) pbuf (queue pbuf нет!)

**Форма вызова:**

```lm2
net\lwip\pbuf_fill_chksum(p := input_p; start_offset := input_start_offset; dataptr := input_dataptr; len := input_len; chksum := input_chksum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1361) · [pbuf.h:308](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L308)


<a id="method-capi_79485116dcb034a4"></a>
## `pbuf_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf (цепочка), которую нужно разыменовать. |

```c
u8_t pbuf_free ( struct pbuf * p )
```

примеры:

Предполагая, что существуют цепочки a->b->c со следующими reference count, вызов pbuf_free(a) приводит к:

1->2->3  становится ...1->3
3->3->3  становится 2->3->3
1->1->2  становится ......1
2->1->1  становится 1->1->1
1->1->1  становится .......

**Результат:** количество pbuf, которые были освобождены от головы цепочки.

примечание: счетчик ссылок pbuf равен количеству pointer, ссылающихся на pbuf (или на pbuf).

**Форма вызова:**

```lm2
net\lwip\pbuf_free(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:695](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L695) · [pbuf.h:293](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L293)


<a id="method-capi_4b79651837d41363"></a>
## `pbuf_free_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |

```c
err_t pbuf_free_callback ( struct pbuf * p )
```

освободить pbufs или memory heap из другого context без блокировки

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\pbuf_free_callback(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:95](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L95) · [tcpip.h:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L96)


<a id="method-capi_fa7f683291442755"></a>
## `pbuf_free_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `q` | `struct pbuf *` | pbufs для работы |
| `size` | `u16_t` | Количество byte, которые нужно удалить из начала списка pbuf. Пока размер >= p->len, pbufs освобождается. внимание: это противоположное направление `pbuf_header`, но принимает u16_t, а не s16_t! |

```c
struct pbuf * pbuf_free_header ( struct pbuf * q , u16_t size )
```

Аналогично pbuf_header(-size), но удаляет ссылку на заголовок pbufs для (размер >= p->len)

**Результат:** новая голова, пбуф

**Форма вызова:**

```lm2
net\lwip\pbuf_free_header(q := input_q; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:666](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L666) · [pbuf.h:291](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L291)


<a id="method-capi_74e0b0da2544998e"></a>
## `pbuf_free_ooseq`

### Аргументы

Без аргументов.

```c
void pbuf_free_ooseq ( void )
```

Попытайтесь освободить часть memory из находящихся в очереди сегментов TCP, находящихся в очереди, если у нас закончились pbufs пула. Лучше отдать приоритет новым packet, если они заканчиваются.

Это должно быть сделано в правильном context thread, поэтому эту function можно использовать только с NO_SYS=0  и через tcpip_callback.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\pbuf_free_ooseq()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [pbuf.c:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L116) · [pbuf.h:259](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L259)


<a id="method-capi_f63d56856f0c5228"></a>
## `pbuf_get_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | pbuf для анализа |
| `offset` | `u16_t` | offset в p byte, который нужно вернуть |

```c
u8_t pbuf_get_at ( const struct pbuf * p , u16_t offset )
```

**Результат:** byte по offset в p OR ZERO IF 'offset' >= p->tot_len

**Форма вызова:**

```lm2
net\lwip\pbuf_get_at(p := input_p; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1401](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1401) · [pbuf.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L315)


<a id="method-capi_7e6686b96054e8a3"></a>
## `pbuf_get_contiguous`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | pbuf, из которого копировать данные |
| `buffer` | `void *` | buffer, предоставленный приложением. Может быть NULL, если вызывающий абонент не хочет копировать. В этом случае offset + len должно быть проверено на соответствие p->tot_len, поскольку вызывающая сторона не может узнать, почему возвращается NULL. |
| `bufsize` | `size_t` | размер buffer, предоставляемого приложением (когда buffer равен != NULL) |
| `len` | `u16_t` | длина данных для копирования (p и buffer должны быть достаточно большими) |
| `offset` | `u16_t` | offset в buffer packet, откуда начать копирование len byte |

```c
void * pbuf_get_contiguous ( const struct pbuf * p , void * buffer , size_t bufsize , u16_t len , u16_t offset )
```

**Результат:** - pointer на payload pbuf, если она уже непрерывна (копия не требуется)
— pointer на 'buffer', если данные не были смежными и их нужно было скопировать
- NULL при ошибке

**Форма вызова:**

```lm2
net\lwip\pbuf_get_contiguous(p := input_p; buffer := input_buffer; bufsize := input_bufsize; len := input_len; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1093](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1093) · [pbuf.h:301](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L301)


<a id="method-capi_893076b6f59346b4"></a>
## `pbuf_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf, чтобы изменить размер заголовка. |
| `header_size` | `s16_t` | Количество byte для увеличения размера заголовка, что увеличивает размер pbuf. Новое пространство находится спереди. (Использование отрицательного значения уменьшает размер заголовка.) Если header_size_increment равен 0, эта function ничего не делает и возвращает успешный результат.  Размер buffer type PBUF_ROM и PBUF_REF не может быть увеличен, поэтому вызов завершится неудачно. Выполняется проверка того, что увеличение размера заголовка не перемещает pointer payload перед началом buffer. |

```c
u8_t pbuf_header ( struct pbuf * p , s16_t header_size )
```

Настраивает pointer payload, чтобы скрыть или показать заголовки в payload.

Корректирует pointer ->payload так, чтобы в payload pbuf появилось место для заголовка (dis).

field ->payload, ->tot_len и ->len настроены.

**Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

**Форма вызова:**

```lm2
net\lwip\pbuf_header(p := input_p; header_size := input_header_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:630](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L630) · [pbuf.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L286)


<a id="method-capi_5c1d7fd536950af0"></a>
## `pbuf_header_force`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `header_size` | `s16_t` | Параметр исходного C-объявления. |

```c
u8_t pbuf_header_force ( struct pbuf * p , s16_t header_size )
```

То же, что pbuf_header, но не проверяет, разрешено ли «header_size > 0». Это используется только для внутреннего использования, чтобы разрешить PBUF_REF для RX.

**Native result:** `u8_t`.

**Форма вызова:**

```lm2
net\lwip\pbuf_header_force(p := input_p; header_size := input_header_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:656](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L656) · [pbuf.h:287](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L287)


<a id="method-capi_1b399559c72437f7"></a>
## `pbuf_memcmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | пбуф для сравнения |
| `offset` | `u16_t` | offset в p, с которого можно начать сравнение |
| `s2` | `const void *` | buffer для сравнения |
| `n` | `u16_t` | длина buffer для сравнения |

```c
u16_t pbuf_memcmp ( const struct pbuf * p , u16_t offset , const void * s2 , u16_t n )
```

**Результат:** ноль, если равно, и ненулевое в противном случае (0xffff, если p слишком короткое, diffoffset+1 в противном случае)

**Форма вызова:**

```lm2
net\lwip\pbuf_memcmp(p := input_p; offset := input_offset; s2 := input_s2; n := input_n)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1462) · [pbuf.h:318](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L318)


<a id="method-capi_8966f2ef2ab887fb"></a>
## `pbuf_memfind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | pbuf для поиска, максимальная длина — 0xFFFE, поскольку 0xFFFF используется как return value «не найдено». |
| `mem` | `const void *` | найти содержимое этого buffer |
| `mem_len` | `u16_t` | длина 'mem' |
| `start_offset` | `u16_t` | offset в p, с которого следует начать поиск |

```c
u16_t pbuf_memfind ( const struct pbuf * p , const void * mem , u16_t mem_len , u16_t start_offset )
```

**Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

**Форма вызова:**

```lm2
net\lwip\pbuf_memfind(p := input_p; mem := input_mem; mem_len := input_mem_len; start_offset := input_start_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1503](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1503) · [pbuf.h:319](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L319)


<a id="method-capi_25cc017e790a1539"></a>
## `pbuf_put_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf для заполнения |
| `offset` | `u16_t` | offset в p byte для записи |
| `data` | `u8_t` | byte для записи со offset в p |

```c
void pbuf_put_at ( struct pbuf * p , u16_t offset , u8_t data )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\pbuf_put_at(p := input_p; offset := input_offset; data := input_data)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1441](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1441) · [pbuf.h:317](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L317)


<a id="method-capi_302077756eac27ea"></a>
## `pbuf_realloc`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf для сжатия. |
| `size` | `u16_t` | желаемая новая длина цепочки pbuf  В зависимости от желаемой длины первые несколько pbufs в цепочке могут быть пропущены и оставлены без изменений. Размер нового последнего pbuf в цепочке будет изменен, а все оставшиеся pbuf будут освобождены. |

```c
void pbuf_realloc ( struct pbuf * p , u16_t size )
```

**Native result:** `void`.

Примечание. Если pbuf равен ROM/REF, , изменяются только field ->tot_len и ->len.
Примечание. Не может быть вызван в queue packet.

Примечание. Несмотря на свое название, pbuf_realloc не может увеличивать размер pbuf (цепочки).

**Форма вызова:**

```lm2
net\lwip\pbuf_realloc(p := input_p; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:387](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L387) · [pbuf.h:282](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L282)


<a id="method-capi_478c20fa9a67a479"></a>
## `pbuf_ref`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf для увеличения счетчика ссылок |

```c
void pbuf_ref ( struct pbuf * p )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\pbuf_ref(p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:825](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L825) · [pbuf.h:292](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L292)


<a id="method-capi_3ad1a9c7b5b5781c"></a>
## `pbuf_remove_header`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf, чтобы изменить размер заголовка. |
| `header_size` | `size_t` | Количество byte для уменьшения размера заголовка, что уменьшает размер pbuf. Если header_size_decrement равен 0, эта function ничего не делает и возвращает успешный результат. |

```c
u8_t pbuf_remove_header ( struct pbuf * p , size_t header_size )
```

Настраивает pointer payload, чтобы скрыть заголовки в payload.

Корректирует pointer ->payload так, чтобы в payload pbuf исчезло место для заголовка.

field ->payload, ->tot_len и ->len настроены.

**Результат:** ненулевое значение в случае неудачи, ноль в случае успеха.

**Форма вызова:**

```lm2
net\lwip\pbuf_remove_header(p := input_p; header_size := input_header_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:571](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L571) · [pbuf.h:290](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L290)


<a id="method-capi_79a5301de8ad5e33"></a>
## `pbuf_skip`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `in` | `struct pbuf *` | входной pbuf |
| `in_offset` | `u16_t` | offset для пропуска |
| `out_offset` | `u16_t *` | результирующее offset в возвращенном pbuf |

```c
struct pbuf * pbuf_skip ( struct pbuf * in , u16_t in_offset , u16_t * out_offset )
```

**Результат:** pbuf в queue со offset или NULL, если offset слишком велико

**Форма вызова:**

```lm2
net\lwip\pbuf_skip(in := input_in; in_offset := input_in_offset; out_offset := input_out_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1208](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1208) · [pbuf.h:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L304)


<a id="method-capi_6b24b62f7330f10c"></a>
## `pbuf_split_64k`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | queue pbuf, которую нужно разделить |
| `rest` | `struct pbuf * *` | pointer для хранения остатка (после первых 64 КБ) |

```c
void pbuf_split_64k ( struct pbuf * p , struct pbuf * * rest )
```

Этот method изменяет «цепочку pbuf», так что ее общая длина становится меньше 64 КБ. Оставшаяся часть исходной цепочки pbuf хранится в *rest. Эта function никогда не создает новые pbufs, а разбивает существующую цепочку на две части. tot_len модифицированной queue packet, скорее всего, будет меньше 64 КБ. «queue packet» не поддерживаются этой function.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\pbuf_split_64k(p := input_p; rest := input_rest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1141) · [pbuf.h:312](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L312)


<a id="method-capi_7f93c6095a920279"></a>
## `pbuf_strstr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | pbuf для поиска, максимальная длина — 0xFFFE, поскольку 0xFFFF используется как return value «не найдено». |
| `substr` | `const char *` | string для поиска в p, максимальная длина — 0xFFFE |

```c
u16_t pbuf_strstr ( const struct pbuf * p , const char * substr )
```

Найдите вхождение substr длиной substr_len в pbuf p, начните со offset start_offset. Внимание: в отличие от strstr(), здесь не заканчивается первый \0 в string pbuf/source!

**Результат:** 0xFFFF, если substr не найден в p или index, где он был найден

**Форма вызова:**

```lm2
net\lwip\pbuf_strstr(p := input_p; substr := input_substr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1531](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1531) · [pbuf.h:320](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L320)


<a id="method-capi_050ea0600c0429ae"></a>
## `pbuf_take`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct pbuf *` | pbuf для заполнения данными |
| `dataptr` | `const void *` | buffer данных, предоставляемый приложением |
| `len` | `u16_t` | длина buffer данных, предоставленного приложением |

```c
err_t pbuf_take ( struct pbuf * buf , const void * dataptr , u16_t len )
```

**Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

**Форма вызова:**

```lm2
net\lwip\pbuf_take(buf := input_buf; dataptr := input_dataptr; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1224](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1224) · [pbuf.h:302](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L302)


<a id="method-capi_a1c04e49e5046863"></a>
## `pbuf_take_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `buf` | `struct pbuf *` | pbuf для заполнения данными |
| `dataptr` | `const void *` | buffer данных, предоставляемый приложением |
| `len` | `u16_t` | длина buffer данных, предоставленного приложением |
| `offset` | `u16_t` | offset в pbuf, куда копировать dataptr |

```c
err_t pbuf_take_at ( struct pbuf * buf , const void * dataptr , u16_t len , u16_t offset )
```

**Результат:** ERR_OK в случае успеха, ERR_MEM, если pbuf недостаточно велик.

**Форма вызова:**

```lm2
net\lwip\pbuf_take_at(buf := input_buf; dataptr := input_dataptr; len := input_len; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1268](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1268) · [pbuf.h:303](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L303)


<a id="method-capi_a245512420a255a9"></a>
## `pbuf_try_get_at`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `const struct pbuf *` | pbuf для анализа |
| `offset` | `u16_t` | offset в p byte, который нужно вернуть |

```c
int pbuf_try_get_at ( const struct pbuf * p , u16_t offset )
```

**Результат:** byte со offset в p [0..0xFF] OR отрицательный, если 'offset' >= p->tot_len

**Форма вызова:**

```lm2
net\lwip\pbuf_try_get_at(p := input_p; offset := input_offset)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [pbuf.c:1420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/pbuf.c#L1420) · [pbuf.h:316](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/pbuf.h#L316)


<a id="method-capi_333f6362f10f1892"></a>
## `raw_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | RAW PCB  для привязки к локальному адресу ipaddr. |
| `ipaddr` | `const ip_addr_t *` | локальный адрес IP для привязки. Используйте IP4_ADDR_ANY для привязки ко всем локальным интерфейсам. |

```c
err_t raw_bind ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )
```

**Результат:** error code lwIP.
- ERR_OK. Успешный. Никакой ошибки не произошло.
- ERR_USE. Указанный адрес IP уже привязан к другому RAW PCB..

см.: raw_disconnect()

**Форма вызова:**

```lm2
net\lwip\raw_bind(pcb := input_pcb; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:205](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L205) · [raw.h:107](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L107)


<a id="method-capi_829cc4a62fcccfc0"></a>
## `raw_bind_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | RAW PCB  для привязки к netif. |
| `netif` | `const struct netif *` | netif для привязки. Может быть NULL. |

```c
void raw_bind_netif ( struct raw_pcb * pcb , const struct netif * netif )
```

**Native result:** `void`.

см.: raw_disconnect()

**Форма вызова:**

```lm2
net\lwip\raw_bind_netif(pcb := input_pcb; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:240](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L240) · [raw.h:108](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L108)


<a id="method-capi_c68516c9b2f83226"></a>
## `raw_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | RAW PCB  для подключения по IP-адресу и порту удаленного доступа. |
| `ipaddr` | `const ip_addr_t *` | удаленный адрес IP для подключения. |

```c
err_t raw_connect ( struct raw_pcb * pcb , const ip_addr_t * ipaddr )
```

**Результат:** error code lwIP

см.: raw_disconnect() и raw_sendto().

**Форма вызова:**

```lm2
net\lwip\raw_connect(pcb := input_pcb; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L263) · [raw.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L109)


<a id="method-capi_36434f0a4e13a5ac"></a>
## `raw_disconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | необработанную печатную плату, которую нужно отсоединить. |

```c
void raw_disconnect ( struct raw_pcb * pcb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\raw_disconnect(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:297](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L297) · [raw.h:110](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L110)


<a id="method-capi_201e99688949d848"></a>
## `raw_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `proto` | `u8_t` | номер протокола payload IP-адресов (например, IP_PROTO_ICMP) |

```c
struct raw_pcb * raw_new ( u8_t proto )
```

Следующие function представляют собой интерфейс прикладного уровня для кода RAW.

**Native result:** `struct raw_pcb *`.

см.: raw_remove()

**Форма вызова:**

```lm2
net\lwip\raw_new(proto := input_proto)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:584](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L584) · [raw.h:102](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L102) · [raw.h:104](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L104)


<a id="method-capi_c8802426da16a2ec"></a>
## `raw_new_ip_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `u8_t` | type адреса IP, см. определения `lwip_ip_addr_type`. Если вы хотите прослушивать packet IPv4 и IPv6 (двойной stack), укажите `IPADDR_TYPE_ANY` в качестве argument и привяжите его к `IP_ANY_TYPE`. |
| `proto` | `u8_t` | номер протокола (следующий заголовок) payload packet IPv6 (например, IP6_NEXTH_ICMP6) |

```c
struct raw_pcb * raw_new_ip_type ( u8_t type , u8_t proto )
```

**Native result:** `struct raw_pcb *`.

см.: raw_remove()

**Форма вызова:**

```lm2
net\lwip\raw_new_ip_type(type := input_type; proto := input_proto)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:620](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L620) · [raw.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L105)


<a id="method-capi_da251f753a81227c"></a>
## `raw_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | Параметр исходного C-объявления. |
| `recv` | `raw_recv_fn` | Параметр исходного C-объявления. |
| `recv_arg` | `void *` | Параметр исходного C-объявления. |

```c
void raw_recv ( struct raw_pcb * pcb , raw_recv_fn recv , void * recv_arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\raw_recv(pcb := input_pcb; recv := input_recv; recv_arg := input_recv_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L116)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_03ae4eee847a96b2"></a>
## `raw_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | RAW PCB  следует удалить. PCB удаляется из списка RAW PCB, а structure данных освобождается из memory. |

```c
void raw_remove ( struct raw_pcb * pcb )
```

**Native result:** `void`.

см.: raw_new()

**Форма вызова:**

```lm2
net\lwip\raw_remove(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:552](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L552) · [raw.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L106)


<a id="method-capi_e1d946b9a6b3e176"></a>
## `raw_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | необработанная печатная плата, которую нужно отправить |
| `p` | `struct pbuf *` | payload IP для отправки |

```c
err_t raw_send ( struct raw_pcb * pcb , struct pbuf * p )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\raw_send(pcb := input_pcb; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:538](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L538) · [raw.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L114)


<a id="method-capi_3f93291dbc7b1762"></a>
## `raw_sendto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | необработанная печатная плата, которую нужно отправить |
| `p` | `struct pbuf *` | payload IP для отправки |
| `ipaddr` | `const ip_addr_t *` | адрес назначения packet IP |

```c
err_t raw_sendto ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * ipaddr )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\raw_sendto(pcb := input_pcb; p := input_p; ipaddr := input_ipaddr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:342](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L342) · [raw.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L112)


<a id="method-capi_0f60ea99136ff246"></a>
## `raw_sendto_if_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct raw_pcb *` | RAW PCB используется для отправки данных |
| `p` | `struct pbuf *` | цепочка pbufs для отправки |
| `dst_ip` | `const ip_addr_t *` | адрес назначения IP |
| `netif` | `struct netif *` | netif, используемый для отправки |
| `src_ip` | `const ip_addr_t *` | исходный адрес IP |

```c
err_t raw_sendto_if_src ( struct raw_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , struct netif * netif , const ip_addr_t * src_ip )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\raw_sendto_if_src(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; netif := input_netif; src_ip := input_src_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [raw.c:407](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/raw.c#L407) · [raw.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/raw.h#L113)


<a id="method-capi_66b15e08bfe085c8"></a>
## `sio_open`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `devnum` | `u8_t` | номер устройства |

```c
sio_fd_t sio_open ( u8_t devnum )
```

Открывает последовательное устройство для связи.

**Результат:** handle последовательного устройства в случае успеха, NULL в противном случае

**Форма вызова:**

```lm2
net\lwip\sio_open(devnum := input_devnum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:55](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L55) · [sio.h:61](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L61)


<a id="method-capi_2c783adea4619989"></a>
## `sio_read`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |
| `data` | `u8_t *` | pointer на buffer данных для приема |
| `len` | `u32_t` | максимальная длина (в byte) данных для получения |

```c
u32_t sio_read ( sio_fd_t fd , u8_t * data , u32_t len )
```

Чтение с последовательного устройства.

**Результат:** количество фактически полученных byte — может быть 0, если прервано sio_read_abort

Примечание. Эта function будет заблокирована до тех пор, пока не будут получены данные. Блокировку можно отменить вызовом sio_read_abort().

**Форма вызова:**

```lm2
net\lwip\sio_read(fd := input_fd; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:88](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L88) · [sio.h:99](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L99)


<a id="method-capi_2f33fe80f0a9b8be"></a>
## `sio_read_abort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |

```c
void sio_read_abort ( sio_fd_t fd )
```

Прерывает блокирующий вызов sio_read().

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sio_read_abort(fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L130) · [sio.h:135](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L135)


<a id="method-capi_979622454bff387d"></a>
## `sio_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |

```c
u8_t sio_recv ( sio_fd_t fd )
```

Получает один символ от последовательного устройства.

**Native result:** `u8_t`.

Примечание. Эта function будет блокироваться до тех пор, пока не будет получен символ.

**Форма вызова:**

```lm2
net\lwip\sio_recv(fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L77) · [sio.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L84)


<a id="method-capi_eaff8901b85a15f4"></a>
## `sio_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `c` | `u8_t` | персонаж для отправки |
| `fd` | `sio_fd_t` | handle последовательного устройства |

```c
void sio_send ( u8_t c , sio_fd_t fd )
```

Отправляет один символ на последовательное устройство.

**Native result:** `void`.

Примечание. Эта function будет заблокирована до тех пор, пока персонаж не будет отправлен.

**Форма вызова:**

```lm2
net\lwip\sio_send(c := input_c; fd := input_fd)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:65](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L65) · [sio.h:73](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L73)


<a id="method-capi_fc5fbddaf2b36286"></a>
## `sio_tryread`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |
| `data` | `u8_t *` | pointer на buffer данных для приема |
| `len` | `u32_t` | максимальная длина (в byte) данных для получения |

```c
u32_t sio_tryread ( sio_fd_t fd , u8_t * data , u32_t len )
```

Пытается прочитать с последовательного устройства. То же, что sio_read, но возвращает немедленно, если данные недоступны, и никогда не блокируется.

**Результат:** количество фактически полученных byte

**Форма вызова:**

```lm2
net\lwip\sio_tryread(fd := input_fd; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L103) · [sio.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L112)


<a id="method-capi_78a1036adf8bb843"></a>
## `sio_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `fd` | `sio_fd_t` | handle последовательного устройства |
| `data` | `const u8_t *` | pointer на данные для отправки |
| `len` | `u32_t` | длина (в byte) данных для отправки |

```c
u32_t sio_write ( sio_fd_t fd , const u8_t * data , u32_t len )
```

Записывает на последовательное устройство.

**Результат:** количество фактически отправленных byte

Примечание. Эта function будет заблокирована до тех пор, пока не будут отправлены все данные.

**Форма вызова:**

```lm2
net\lwip\sio_write(fd := input_fd; data := input_data; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sio.h:116](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L116) · [sio.h:126](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sio.h#L126)


<a id="method-capi_bd7f92798e4874c1"></a>
## `stats_display`

### Аргументы

Без аргументов.

```c
void stats_display ( void )
```

Отображение статистики

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_display()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stats.h:473](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L473) · [stats.h:475](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L475)


<a id="method-capi_60e5e7a3b4cfb1e8"></a>
## `stats_display_igmp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `igmp` | `struct stats_igmp *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
void stats_display_igmp ( struct stats_igmp * igmp , const char * name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_display_igmp(igmp := input_igmp; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stats.h:477](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L477)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_2c2cc174bd8ab8bc"></a>
## `stats_display_mem`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mem` | `struct stats_mem *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
void stats_display_mem ( struct stats_mem * mem , const char * name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_display_mem(mem := input_mem; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stats.h:478](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L478)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_3e1c0bbbca1f3803"></a>
## `stats_display_memp`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mem` | `struct stats_mem *` | Параметр исходного C-объявления. |
| `index` | `int` | Параметр исходного C-объявления. |

```c
void stats_display_memp ( struct stats_mem * mem , int index )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_display_memp(mem := input_mem; index := input_index)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stats.h:479](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L479)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d20c7c752dc413df"></a>
## `stats_display_proto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `proto` | `struct stats_proto *` | Параметр исходного C-объявления. |
| `name` | `const char *` | Параметр исходного C-объявления. |

```c
void stats_display_proto ( struct stats_proto * proto , const char * name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_display_proto(proto := input_proto; name := input_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stats.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L476)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9a20318f3b938bea"></a>
## `stats_display_sys`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sys` | `struct stats_sys *` | Параметр исходного C-объявления. |

```c
void stats_display_sys ( struct stats_sys * sys )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_display_sys(sys := input_sys)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [stats.h:480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L480)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f3748e20a5b3694e"></a>
## `stats_init`

### Аргументы

Без аргументов.

```c
void stats_init ( void )
```

Статистика инициализации

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\stats_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [stats.h:309](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L309) · [stats.h:310](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/stats.h#L310)


<a id="method-capi_98852c67b43f6429"></a>
## `sys_arch_mbox_fetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | mbox, чтобы получить сообщение от |
| `msg` | `void * *` | pointer, где хранится сообщение |
| `timeout` | `u32_t` | максимальное время (в миллисекундах) ожидания сообщения (0 = ждать вечно) |

```c
u32_t sys_arch_mbox_fetch ( sys_mbox_t * mbox , void * * msg , u32_t timeout )
```

**Результат:** SYS_ARCH_TIMEOUT по timeout, любое другое значение, если сообщение было получено

**Форма вызова:**

```lm2
net\lwip\sys_arch_mbox_fetch(mbox := input_mbox; msg := input_msg; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:315](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L315) · [sys.h:336](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L336)


<a id="method-capi_38419793c2274e7f"></a>
## `sys_arch_mbox_tryfetch`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | mbox, чтобы получить сообщение от |
| `msg` | `void * *` | pointer, где хранится сообщение |

```c
u32_t sys_arch_mbox_tryfetch ( sys_mbox_t * mbox , void * * msg )
```

**Результат:** 0 (миллисекунды), если сообщение получено, или SYS_MBOX_EMPTY, если почтовый ящик пуст.

**Форма вызова:**

```lm2
net\lwip\sys_arch_mbox_tryfetch(mbox := input_mbox; msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:339](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L339) · [sys.h:355](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L355)


<a id="method-capi_b01eb6845331da9e"></a>
## `sys_arch_protect`

### Аргументы

Без аргументов.

```c
sys_prot_t sys_arch_protect ( void )
```

sys_prot_t sys_arch_protect(void)

Эта дополнительная function выполняет защиту критической области "fast" и возвращает предыдущий уровень защиты. Эта function вызывается только во время очень коротких критических областей. Встроенная система, поддерживающая драйверы на основе ISR, возможно, захочет реализовать эту function путем отключения прерываний. Системы, основанные на задачах, возможно, захотят реализовать это, используя mutex или отключив постановку задач. Эта function должна поддерживать рекурсивные вызовы из одной и той же задачи или прерывания. Другими словами, sys_arch_protect() можно вызвать уже защищенным. В этом случае return value указывает, что оно уже защищено.

sys_arch_protect() требуется только в том случае, если ваш порт поддерживает операционную систему.

**Native result:** `sys_prot_t`.

**Форма вызова:**

```lm2
net\lwip\sys_arch_protect()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sys_arch.c:772](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/unix/port/sys_arch.c#L772) · [sys.h:496](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L496) · [sys.h:507](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L507)


<a id="method-capi_24ff033e527926f4"></a>
## `sys_arch_sem_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sem` | `sys_sem_t *` | semaphore, которого нужно ждать |
| `timeout` | `u32_t` | timeout ожидания в миллисекундах (0 = ждать вечно) |

```c
u32_t sys_arch_sem_wait ( sys_sem_t * sem , u32_t timeout )
```

semaphore основаны на 1, поскольку RAM инициализируется как 0, что будет допустимо.

**Результат:** SYS_ARCH_TIMEOUT при timeout, любое другое значение при успехе

**Форма вызова:**

```lm2
net\lwip\sys_arch_sem_wait(sem := input_sem; timeout := input_timeout)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys_arch.c:96](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/test/unit/arch/sys_arch.c#L96) · [sys.h:202](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L202) · [sys.h:219](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L219)


<a id="method-capi_5e558bcc9f8ac685"></a>
## `sys_arch_unprotect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pval` | `sys_prot_t` | Параметр исходного C-объявления. |

```c
void sys_arch_unprotect ( sys_prot_t pval )
```

void sys_arch_unprotect(sys_prot_t pval)

Эта дополнительная function выполняет набор "fast" защиты критической области до значения, указанного в pval. Дополнительную информацию смотрите в документации по sys_arch_protect(). Эта function требуется только в том случае, если ваш порт поддерживает операционную систему.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_arch_unprotect(pval := input_pval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys_arch.c:806](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/unix/port/sys_arch.c#L806) · [sys.h:508](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L508)


<a id="method-capi_25626c6cddee5a1d"></a>
## `sys_check_timeouts`

### Аргументы

Без аргументов.

```c
u32_t sys_check_timeouts ( void )
```

**Native result:** `u32_t`.

**Форма вызова:**

```lm2
net\lwip\sys_check_timeouts()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [timeouts.h:114](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L114)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_70f6adfc0f1d0923"></a>
## `sys_init`

### Аргументы

Без аргументов.

```c
void sys_init ( void )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [sys.h:434](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L434) · [sys.h:439](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L439)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_db6dc9cb9846d4fb"></a>
## `sys_jiffies`

### Аргументы

Без аргументов.

```c
u32_t sys_jiffies ( void )
```

Тики/дрожания с момента включения питания.

**Native result:** `u32_t`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [sys.h:442](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L442) · [sys.h:445](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L445)


<a id="method-capi_c2f3868ad2a59d53"></a>
## `sys_mbox_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | mbox удалить |

```c
void sys_mbox_free ( sys_mbox_t * mbox )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_free(mbox := input_mbox)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:361](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L361) · [sys.h:369](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L369)


<a id="method-capi_f37375bafa236685"></a>
## `sys_mbox_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | pointer на mbox для создания |
| `size` | `int` | (минимальное) количество сообщений в этом ящике |

```c
err_t sys_mbox_new ( sys_mbox_t * mbox , int size )
```

**Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_new(mbox := input_mbox; size := input_size)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:271](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L271) · [sys.h:285](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L285)


<a id="method-capi_a6990bc9af7d707d"></a>
## `sys_mbox_post`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | mbox, чтобы опубликовать сообщение |
| `msg` | `void *` | сообщение для публикации (внимание: может быть NULL) |

```c
void sys_mbox_post ( sys_mbox_t * mbox , void * msg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_post(mbox := input_mbox; msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:286](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L286) · [sys.h:294](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L294)


<a id="method-capi_5afab5e4af7617e0"></a>
## `sys_mbox_set_invalid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | Параметр исходного C-объявления. |

```c
void sys_mbox_set_invalid ( sys_mbox_t * mbox )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_set_invalid(mbox := input_mbox)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:382](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L382) · [sys.h:389](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L389)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_1e72565c69fbb3e9"></a>
## `sys_mbox_trypost`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | mbox, чтобы опубликовать сообщение |
| `msg` | `void *` | сообщение для публикации (внимание: может быть NULL) |

```c
err_t sys_mbox_trypost ( sys_mbox_t * mbox , void * msg )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_trypost(mbox := input_mbox; msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:295](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L295) · [sys.h:304](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L304)


<a id="method-capi_cf19824a7ab09058"></a>
## `sys_mbox_trypost_fromisr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | mbox, чтобы опубликовать сообщение |
| `msg` | `void *` | сообщение для публикации (внимание: может быть NULL) |

```c
err_t sys_mbox_trypost_fromisr ( sys_mbox_t * mbox , void * msg )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_trypost_fromisr(mbox := input_mbox; msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L305) · [sys.h:314](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L314)


<a id="method-capi_0d88fc9c0d0eaf71"></a>
## `sys_mbox_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mbox` | `sys_mbox_t *` | Параметр исходного C-объявления. |

```c
int sys_mbox_valid ( sys_mbox_t * mbox )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\sys_mbox_valid(mbox := input_mbox)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:372](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L372) · [sys.h:379](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L379)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_80bd15115e920c42"></a>
## `sys_msleep`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `ms` | `u32_t` | количество миллисекунд до сна |

```c
void sys_msleep ( u32_t ms )
```

Поспать несколько мс. timeout не обрабатываются во время сна.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_msleep(ms := input_ms)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.c:129](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/sys.c#L129) · [sys.h:262](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L262) · [sys.h:266](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L266)


<a id="method-capi_49382c0187396a41"></a>
## `sys_mutex_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `sys_mutex_t *` | mutex, который нужно удалить |

```c
void sys_mutex_free ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mutex_free(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L150) · [sys.h:155](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L155)


<a id="method-capi_3a1a17bd4483e701"></a>
## `sys_mutex_lock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `sys_mutex_t *` | mutex для lock |

```c
void sys_mutex_lock ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mutex_lock(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L138) · [sys.h:143](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L143)


<a id="method-capi_99239eb2c34ee346"></a>
## `sys_mutex_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `sys_mutex_t *` | pointer на mutex, который нужно создать |

```c
err_t sys_mutex_new ( sys_mutex_t * mutex )
```

Создать новый mutex

**Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

**Форма вызова:**

```lm2
net\lwip\sys_mutex_new(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys_arch.c:198](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/freertos/sys_arch.c#L198) · [sys.h:123](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L123) · [sys.h:137](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L137)


<a id="method-capi_52b65579d984d10b"></a>
## `sys_mutex_set_invalid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `sys_mutex_t *` | Параметр исходного C-объявления. |

```c
void sys_mutex_set_invalid ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mutex_set_invalid(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:167](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L167) · [sys.h:174](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L174)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a72fac059250d58a"></a>
## `sys_mutex_unlock`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `sys_mutex_t *` | mutex для разблокировки |

```c
void sys_mutex_unlock ( sys_mutex_t * mutex )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_mutex_unlock(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:144](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L144) · [sys.h:149](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L149)


<a id="method-capi_209d7e1a46008e60"></a>
## `sys_mutex_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `mutex` | `sys_mutex_t *` | Параметр исходного C-объявления. |

```c
int sys_mutex_valid ( sys_mutex_t * mutex )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\sys_mutex_valid(mutex := input_mutex)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:157](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L157) · [sys.h:164](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L164)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_a863350c59bb80f6"></a>
## `sys_now`

### Аргументы

Без аргументов.

```c
u32_t sys_now ( void )
```

Время

**Native result:** `u32_t`.

**Форма вызова:** Обработчик, предоставляемый приложением или платформенным переносом, требует явной реализации со стороны владельца

Источник: [sys_arch.c:734](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/contrib/ports/unix/port/sys_arch.c#L734) · [sys.h:453](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L453) · [sys.h:461](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L461)


<a id="method-capi_fd04b7af1384e231"></a>
## `sys_restart_timeouts`

### Аргументы

Без аргументов.

```c
void sys_restart_timeouts ( void )
```

Перебазируйте время timeout на текущее время. Это необходимо, если sys_check_timeouts() не вызывалась в течение длительного времени (например, в целях экономии энергии), чтобы предотвратить вызов всех таймерных function этого периода.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_restart_timeouts()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [timeouts.c:403](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L403) · [timeouts.h:113](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L113)


<a id="method-capi_74dac9b2ba17e33b"></a>
## `sys_sem_free`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sem` | `sys_sem_t *` | semaphore для удаления |

```c
void sys_sem_free ( sys_sem_t * sem )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_sem_free(sem := input_sem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:220](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L220) · [sys.h:225](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L225)


<a id="method-capi_2def166d35437e7a"></a>
## `sys_sem_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sem` | `sys_sem_t *` | pointer на semaphore для создания |
| `count` | `u8_t` | начальный счет semaphore |

```c
err_t sys_sem_new ( sys_sem_t * sem , u8_t count )
```

**Результат:** ERR_OK в случае успеха, в противном случае еще один err_t.

**Форма вызова:**

```lm2
net\lwip\sys_sem_new(sem := input_sem; count := input_count)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:180](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L180) · [sys.h:195](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L195)


<a id="method-capi_e1d0ceb7cdca95fa"></a>
## `sys_sem_set_invalid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sem` | `sys_sem_t *` | Параметр исходного C-объявления. |

```c
void sys_sem_set_invalid ( sys_sem_t * sem )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_sem_set_invalid(sem := input_sem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:239](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L239) · [sys.h:246](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L246)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5053e23d837036d9"></a>
## `sys_sem_signal`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sem` | `sys_sem_t *` | semaphore для подачи сигнала |

```c
void sys_sem_signal ( sys_sem_t * sem )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_sem_signal(sem := input_sem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:196](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L196) · [sys.h:201](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L201)


<a id="method-capi_1d84b6040dc76b8d"></a>
## `sys_sem_valid`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `sem` | `sys_sem_t *` | Параметр исходного C-объявления. |

```c
int sys_sem_valid ( sys_sem_t * sem )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\sys_sem_valid(sem := input_sem)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:229](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L229) · [sys.h:236](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L236)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6fd6419047b6e631"></a>
## `sys_thread_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `name` | `const char *` | удобочитаемое имя thread (используется в целях отладки) |
| `thread` | `lwip_thread_fn` | function thread |
| `arg` | `void *` | parameter передан в 'thread' |
| `stacksize` | `int` | размер stack в byte для нового thread (может игнорироваться портами) |
| `prio` | `int` | приоритет нового thread (может игнорироваться портами) |

```c
sys_thread_t sys_thread_new ( const char * name , lwip_thread_fn thread , void * arg , int stacksize , int prio )
```

**Native result:** `sys_thread_t`.

**Форма вызова:**

```lm2
net\lwip\sys_thread_new(name := input_name; thread := input_thread; arg := input_arg; stacksize := input_stacksize; prio := input_prio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [sys.h:405](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L405) · [sys.h:420](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/sys.h#L420)


<a id="method-capi_3d6ab7288210ac79"></a>
## `sys_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msecs` | `u32_t` | Параметр исходного C-объявления. |
| `handler` | `sys_timeout_handler` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
void sys_timeout ( u32_t msecs , sys_timeout_handler handler , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_timeout(msecs := input_msecs; handler := input_handler; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [timeouts.h:109](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L109)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_5e2f5a19580707ce"></a>
## `sys_timeout_debug`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msecs` | `u32_t` | Параметр исходного C-объявления. |
| `handler` | `sys_timeout_handler` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |
| `handler_name` | `const char *` | Параметр исходного C-объявления. |

```c
void sys_timeout_debug ( u32_t msecs , sys_timeout_handler handler , void * arg , const char * handler_name )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_timeout_debug(msecs := input_msecs; handler := input_handler; arg := input_arg; handler_name := input_handler_name)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [timeouts.h:106](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L106)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b3ff98232ccc4863"></a>
## `sys_timeouts_get_next_timeout`

### Аргументы

Без аргументов.

```c
struct sys_timeo * * sys_timeouts_get_next_timeout ( void )
```

**Native result:** `struct sys_timeo * *`.

**Форма вызова:**

```lm2
net\lwip\sys_timeouts_get_next_timeout()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [timeouts.h:118](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L118)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e561a089aebeabfd"></a>
## `sys_timeouts_init`

### Аргументы

Без аргументов.

```c
void sys_timeouts_init ( void )
```

Инициализируйте этот модуль

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_timeouts_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [timeouts.c:263](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L263) · [timeouts.h:103](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L103)


<a id="method-capi_1c1b01f223e6cbe1"></a>
## `sys_timeouts_sleeptime`

### Аргументы

Без аргументов.

```c
u32_t sys_timeouts_sleeptime ( void )
```

Возвращает время, оставшееся до наступления следующего timeout. Если timeout не поставлены в очередь, возвращается 0xffffffff.

**Native result:** `u32_t`.

**Форма вызова:**

```lm2
net\lwip\sys_timeouts_sleeptime()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [timeouts.c:427](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L427) · [timeouts.h:115](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L115)


<a id="method-capi_0441da45e245430f"></a>
## `sys_untimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `handler` | `sys_timeout_handler` | callback, которая будет вызываться по timeout |
| `arg` | `void *` | argument callback, который будет передан обработчику |

```c
void sys_untimeout ( sys_timeout_handler handler , void * arg )
```

Просмотрите список timeout (только для этой задачи) и удалите первую соответствующую запись (последующие записи остаются нетронутыми), даже если timeout еще не сработал.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\sys_untimeout(handler := input_handler; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [timeouts.c:308](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/timeouts.c#L308) · [timeouts.h:112](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/timeouts.h#L112)


<a id="method-capi_921dcc2562d70518"></a>
## `tcp_abort`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | плата TCP для прерывания |

```c
void tcp_abort ( struct tcp_pcb * pcb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_abort(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:626](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L626) · [tcp.h:466](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L466) · [tcp.h:469](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L469)


<a id="method-capi_5d2be99586b60472"></a>
## `tcp_accept`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb, чтобы установить callback принятия |
| `accept` | `tcp_accept_fn` | callback для вызова этой платы, когда соединение LISTENing было подключено к другому хосту |

```c
void tcp_accept ( struct tcp_pcb * pcb , tcp_accept_fn accept )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_accept(pcb := input_pcb; accept := input_accept)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2075](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2075) · [tcp.h:419](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L419)


<a id="method-capi_2fe60f7cb5be5ca6"></a>
## `tcp_arg`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для установки argument callback |
| `arg` | `void *` | void argument-pointer для передачи в callback |

```c
void tcp_arg ( struct tcp_pcb * pcb , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_arg(pcb := input_pcb; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:1986](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1986) · [tcp.h:414](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L414)


<a id="method-capi_83a063b15dbf558e"></a>
## `tcp_backlog_accepted`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | плата подключения, которая теперь полностью принята (или закрыта/прервана) |

```c
void tcp_backlog_accepted ( struct tcp_pcb * pcb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_backlog_accepted(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:307](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L307) · [tcp.h:449](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L449)


<a id="method-capi_f73c96ea6e68a8de"></a>
## `tcp_backlog_delayed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | соединительная плата, которая еще не полностью принята |

```c
void tcp_backlog_delayed ( struct tcp_pcb * pcb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_backlog_delayed(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:283](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L283) · [tcp.h:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L448)


<a id="method-capi_dddf693fb50c4884"></a>
## `tcp_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для привязки (проверка не выполняется, привязана ли уже эта плата!) |
| `ipaddr` | `const ip_addr_t *` | локальный IP-адрес для привязки (используйте IPx_ADDR_ANY для привязки к любому локальному адресу |
| `port` | `u16_t` | локальный порт для привязки |

```c
err_t tcp_bind ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Результат:** ERR_USE, если порт уже используется. ERR_VAL, если привязка не удалась, поскольку PCB не находится в допустимом состоянии. ERR_OK, если привязка.

**Форма вызова:**

```lm2
net\lwip\tcp_bind(pcb := input_pcb; ipaddr := input_ipaddr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:643](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L643) · [tcp.h:458](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L458)


<a id="method-capi_9542d41d1d963855"></a>
## `tcp_bind_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для привязки. |
| `netif` | `const struct netif *` | нетиф для привязки. Может быть NULL. |

```c
void tcp_bind_netif ( struct tcp_pcb * pcb , const struct netif * netif )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_bind_netif(pcb := input_pcb; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:753](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L753) · [tcp.h:460](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L460)


<a id="method-capi_79c1d9205fc4c646"></a>
## `tcp_close`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb, чтобы закрыть |

```c
err_t tcp_close ( struct tcp_pcb * pcb )
```

**Результат:** ERR_OK, если соединение было закрыто, другой err_t, если закрытие не удалось и плата не освобождена

**Форма вызова:**

```lm2
net\lwip\tcp_close(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:462](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L462) · [tcp.h:470](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L470)


<a id="method-capi_79d6cadf5474cbf2"></a>
## `tcp_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb, используемый для установления соединения |
| `ipaddr` | `const ip_addr_t *` | удаленный IP-адрес для подключения |
| `port` | `u16_t` | удаленный TCP-порт для подключения |
| `connected` | `tcp_connected_fn` | callback для вызова при подключении (в случае ошибки будет вызван callback по ошибке) |

```c
err_t tcp_connect ( struct tcp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port , tcp_connected_fn connected )
```

**Результат:** ERR_VAL, если указаны недопустимые argument. ERR_OK, если запрос на соединение отправлен. Другие значения err_t, если запрос на соединение не может быть отправлен.

**Форма вызова:**

```lm2
net\lwip\tcp_connect(pcb := input_pcb; ipaddr := input_ipaddr; port := input_port; connected := input_connected)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:1041](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1041) · [tcp.h:461](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L461)


<a id="method-capi_ee8c62a023e6f0af"></a>
## `tcp_debug_state_str`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `s` | `enum tcp_state` | Параметр исходного C-объявления. |

```c
const char * tcp_debug_state_str ( enum tcp_state s )
```

flag для parameter "apiflags" в tcp_write

**Native result:** `const char *`.

**Форма вызова:**

```lm2
net\lwip\tcp_debug_state_str(s := input_s)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpbase.h:72](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpbase.h#L72) · [tcpbase.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpbase.h#L80)


<a id="method-capi_53e0eeedae030c18"></a>
## `tcp_err`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb, чтобы установить callback при ошибке |
| `err` | `tcp_err_fn` | callback для вызова этой платы, когда в соединении произошла фатальная ошибка |

```c
void tcp_err ( struct tcp_pcb * pcb , tcp_err_fn err )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_err(pcb := input_pcb; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2049](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2049) · [tcp.h:418](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L418)


<a id="method-capi_e0a3063fa1672ab5"></a>
## `tcp_ext_arg_alloc_id`

### Аргументы

Без аргументов.

```c
u8_t tcp_ext_arg_alloc_id ( void )
```

для совместимости со старой реализацией

**Native result:** `u8_t`.

**Форма вызова:**

```lm2
net\lwip\tcp_ext_arg_alloc_id()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tcp.h:484](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L484) · [tcp.h:488](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L488)


<a id="method-capi_f04e05a435d854d5"></a>
## `tcp_ext_arg_get`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `const struct tcp_pcb *` | tcp_pcb для которого задать данные |
| `id` | `u8_t` | index ext_args для установки (выделен через `tcp_ext_arg_alloc_id`) |

```c
void * tcp_ext_arg_get ( const struct tcp_pcb * pcb , u8_t id )
```

**Результат:** pointer данных по данному index

**Форма вызова:**

```lm2
net\lwip\tcp_ext_arg_get(pcb := input_pcb; id := input_id)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2633](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2633) · [tcp.h:491](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L491)


<a id="method-capi_2cfddc7b0fb2aec2"></a>
## `tcp_ext_arg_set`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для которого задать данные |
| `id` | `u8_t` | index ext_args для установки (выделен через `tcp_ext_arg_alloc_id`) |
| `arg` | `void *` | pointer данных для установки |

```c
void tcp_ext_arg_set ( struct tcp_pcb * pcb , u8_t id , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_ext_arg_set(pcb := input_pcb; id := input_id; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2615](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2615) · [tcp.h:490](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L490)


<a id="method-capi_4c9c6a82ccf13d45"></a>
## `tcp_ext_arg_set_callbacks`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb, для которого установить callback |
| `id` | `u8_t` | index ext_args для установки (выделен через `tcp_ext_arg_alloc_id`) |
| `callbacks` | `const struct tcp_ext_arg_callbacks * const` | таблица callback (константная, поскольку на нее ссылаются, а не копируют!) |

```c
void tcp_ext_arg_set_callbacks ( struct tcp_pcb * pcb , u8_t id , const struct tcp_ext_arg_callbacks * const callbacks )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_ext_arg_set_callbacks(pcb := input_pcb; id := input_id; callbacks := input_callbacks)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2595](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2595) · [tcp.h:489](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L489)


<a id="method-capi_b3c5bd93c93594f9"></a>
## `tcp_listen_with_backlog`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | оригинальный tcp_pcb |
| `backlog` | `u8_t` | лимит queue входящих соединений |

```c
struct tcp_pcb * tcp_listen_with_backlog ( struct tcp_pcb * pcb , u8_t backlog )
```

**Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
tpcb = tcp_listen_with_backlog(tpcb, отставание);

**Форма вызова:**

```lm2
net\lwip\tcp_listen_with_backlog(pcb := input_pcb; backlog := input_backlog)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:792](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L792) · [tcp.h:465](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L465)


<a id="method-capi_e7c9200156bce560"></a>
## `tcp_listen_with_backlog_and_err`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | оригинальный tcp_pcb |
| `backlog` | `u8_t` | лимит queue входящих соединений |
| `err` | `err_t *` | когда возвращается NULL, он содержит причину ошибки |

```c
struct tcp_pcb * tcp_listen_with_backlog_and_err ( struct tcp_pcb * pcb , u8_t backlog , err_t * err )
```

**Результат:** tcp_pcb используется для прослушивания, потребляет меньше memory.

примечание: исходный tcp_pcb освобожден. Поэтому эту function следует вызывать следующим образом:
tpcb = tcp_listen_with_backlog_and_err(tpcb, отставание, &err);

**Форма вызова:**

```lm2
net\lwip\tcp_listen_with_backlog_and_err(pcb := input_pcb; backlog := input_backlog; err := input_err)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:832](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L832) · [tcp.h:464](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L464)


<a id="method-capi_ed342546807edecb"></a>
## `tcp_new`

### Аргументы

Без аргументов.

```c
struct tcp_pcb * tcp_new ( void )
```

Интерфейс прикладной программы:

**Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

**Форма вызова:**

```lm2
net\lwip\tcp_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tcp.c:1937](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1937) · [tcp.h:410](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L410) · [tcp.h:411](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L411)


<a id="method-capi_9536ed613bcc31d2"></a>
## `tcp_new_ip_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `u8_t` | type адреса IP, см. определения `lwip_ip_addr_type`. Если вы хотите прослушивать соединения IPv4 и IPv6 (двойной stack), укажите `IPADDR_TYPE_ANY` в качестве argument и привяжите его к `IP_ANY_TYPE`. |

```c
struct tcp_pcb * tcp_new_ip_type ( u8_t type )
```

**Результат:** новый tcp_pcb, который изначально находится в состоянии CLOSED

**Форма вызова:**

```lm2
net\lwip\tcp_new_ip_type(type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:1958](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1958) · [tcp.h:412](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L412)


<a id="method-capi_d34d9d4475a2cdf1"></a>
## `tcp_output`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | Блок управления протоколом для соединения TCP для отправки данных |

```c
err_t tcp_output ( struct tcp_pcb * pcb )
```

**Результат:** ERR_OK, если данные были отправлены или нечего отправить другой err_t при ошибке

**Форма вызова:**

```lm2
net\lwip\tcp_output(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp_out.c:1232](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp_out.c#L1232) · [tcp.h:478](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L478)


<a id="method-capi_e175607d83e8ae11"></a>
## `tcp_poll`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | Параметр исходного C-объявления. |
| `poll` | `tcp_poll_fn` | Параметр исходного C-объявления. |
| `interval` | `u8_t` | Параметр исходного C-объявления. |

```c
void tcp_poll ( struct tcp_pcb * pcb , tcp_poll_fn poll , u8_t interval )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_poll(pcb := input_pcb; poll := input_poll; interval := input_interval)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.h:421](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L421)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_121d8810588f7bc0"></a>
## `tcp_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для установки callback при получении |
| `recv` | `tcp_recv_fn` | callback для вызова этой платы при получении данных |

```c
void tcp_recv ( struct tcp_pcb * pcb , tcp_recv_fn recv )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_recv(pcb := input_pcb; recv := input_recv)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2008](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2008) · [tcp.h:416](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L416)


<a id="method-capi_f6e28d3724b87d40"></a>
## `tcp_recved`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb, для которого считываются данные |
| `len` | `u16_t` | количество byte, прочитанных приложением |

```c
void tcp_recved ( struct tcp_pcb * pcb , u16_t len )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_recved(pcb := input_pcb; len := input_len)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:962](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L962) · [tcp.h:457](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L457)


<a id="method-capi_a7bb5ac05d45f76e"></a>
## `tcp_sent`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для установки отправленного callback |
| `sent` | `tcp_sent_fn` | callback для вызова этой платы при успешной отправке данных |

```c
void tcp_sent ( struct tcp_pcb * pcb , tcp_sent_fn sent )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_sent(pcb := input_pcb; sent := input_sent)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:2029](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L2029) · [tcp.h:417](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L417)


<a id="method-capi_459e094c3f7a434c"></a>
## `tcp_setprio`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | tcp_pcb для манипулирования |
| `prio` | `u8_t` | новый приоритет |

```c
void tcp_setprio ( struct tcp_pcb * pcb , u8_t prio )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcp_setprio(pcb := input_pcb; prio := input_prio)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:1640](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L1640) · [tcp.h:476](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L476)


<a id="method-capi_3642fe0ea01851e8"></a>
## `tcp_shutdown`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | PCB для выключения |
| `shut_rx` | `int` | выключите приемную сторону, если это != 0 |
| `shut_tx` | `int` | выключите сторону отправки, если это != 0 |

```c
err_t tcp_shutdown ( struct tcp_pcb * pcb , int shut_rx , int shut_tx )
```

**Результат:** ERR_OK, если завершение работы прошло успешно (или PCB уже выключен), еще один err_t при ошибке.

**Форма вызова:**

```lm2
net\lwip\tcp_shutdown(pcb := input_pcb; shut_rx := input_shut_rx; shut_tx := input_shut_tx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.c:501](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp.c#L501) · [tcp.h:471](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L471)


<a id="method-capi_215dd4f45f215147"></a>
## `tcp_tcp_get_tcp_addrinfo`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | Параметр исходного C-объявления. |
| `local` | `int` | Параметр исходного C-объявления. |
| `addr` | `ip_addr_t *` | Параметр исходного C-объявления. |
| `port` | `u16_t *` | Параметр исходного C-объявления. |

```c
err_t tcp_tcp_get_tcp_addrinfo ( struct tcp_pcb * pcb , int local , ip_addr_t * addr , u16_t * port )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcp_tcp_get_tcp_addrinfo(pcb := input_pcb; local := input_local; addr := input_addr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp.h:480](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L480)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_200d2735f0353561"></a>
## `tcp_write`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct tcp_pcb *` | Блок управления протоколом для соединения TCP, для которого необходимо поставить данные в очередь. |
| `dataptr` | `const void *` | pointer на данные, которые необходимо поставить в очередь для отправки. |
| `len` | `u16_t` | Длина данных в byte |
| `apiflags` | `u8_t` | комбинация следующих flag: - Данные TCP_WRITE_FLAG_COPY (0x01) будут скопированы в memory, принадлежащую stack. - TCP_WRITE_FLAG_MORE (0x02) для соединения TCP, flag PSH не будет установлен в последнем отправленном сегменте, |

```c
err_t tcp_write ( struct tcp_pcb * pcb , const void * dataptr , u16_t len , u8_t apiflags )
```

**Результат:** ERR_OK, если поставлен в очередь, другой err_t при ошибке

**Форма вызова:**

```lm2
net\lwip\tcp_write(pcb := input_pcb; dataptr := input_dataptr; len := input_len; apiflags := input_apiflags)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcp_out.c:353](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/tcp_out.c#L353) · [tcp.h:473](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcp.h#L473)


<a id="method-capi_97c687909e454ebe"></a>
## `tcpip_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Параметр исходного C-объявления. |
| `ctx` | `void *` | Параметр исходного C-объявления. |

```c
err_t tcpip_callback ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_callback(function := input_function; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L83)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_7eeb8d0175e69dcc"></a>
## `tcpip_callback_wait`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Параметр исходного C-объявления. |
| `ctx` | `void *` | Параметр исходного C-объявления. |

```c
err_t tcpip_callback_wait ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_callback_wait(function := input_function; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:84](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L84)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b5450246626f5604"></a>
## `tcpip_callbackmsg_delete`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msg` | `struct tcpip_callback_msg *` | Параметр исходного C-объявления. |

```c
void tcpip_callbackmsg_delete ( struct tcpip_callback_msg * msg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcpip_callbackmsg_delete(msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:91](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L91)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_4ebf2366a2ed6f51"></a>
## `tcpip_callbackmsg_new`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Параметр исходного C-объявления. |
| `ctx` | `void *` | Параметр исходного C-объявления. |

```c
struct tcpip_callback_msg * tcpip_callbackmsg_new ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `struct tcpip_callback_msg *`.

**Форма вызова:**

```lm2
net\lwip\tcpip_callbackmsg_new(function := input_function; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:85](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L85) · [tcpip.h:90](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L90)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_b1664999002c8d07"></a>
## `tcpip_callbackmsg_trycallback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msg` | `struct tcpip_callback_msg *` | Параметр исходного C-объявления. |

```c
err_t tcpip_callbackmsg_trycallback ( struct tcpip_callback_msg * msg )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_callbackmsg_trycallback(msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:92](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L92)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_c4b46606192038a3"></a>
## `tcpip_callbackmsg_trycallback_fromisr`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msg` | `struct tcpip_callback_msg *` | Параметр исходного C-объявления. |

```c
err_t tcpip_callbackmsg_trycallback_fromisr ( struct tcpip_callback_msg * msg )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_callbackmsg_trycallback_fromisr(msg := input_msg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:93](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L93)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f68dc1be4a66a60b"></a>
## `tcpip_init`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `tcpip_init_done` | `tcpip_init_done_fn` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
void tcpip_init ( tcpip_init_done_fn tcpip_init_done , void * arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\tcpip_init(tcpip_init_done := input_tcpip_init_done; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:77](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L77)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_19b3ed0674de7be7"></a>
## `tcpip_inpkt`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `inp` | `struct netif *` | Параметр исходного C-объявления. |
| `input_fn` | `netif_input_fn` | Параметр исходного C-объявления. |

```c
err_t tcpip_inpkt ( struct pbuf * p , struct netif * inp , netif_input_fn input_fn )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_inpkt(p := input_p; inp := input_inp; input_fn := input_input_fn)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:79](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L79)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_bda3b1df7294631d"></a>
## `tcpip_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `inp` | `struct netif *` | Параметр исходного C-объявления. |

```c
err_t tcpip_input ( struct pbuf * p , struct netif * inp )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:80](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L80)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_9859ac853f6c40cc"></a>
## `tcpip_thread_poll_one`

### Аргументы

Без аргументов.

```c
int tcpip_thread_poll_one ( void )
```

**Native result:** `int`.

**Форма вызова:**

```lm2
net\lwip\tcpip_thread_poll_one()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tcpip.h:105](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L105)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_6f0ece683c4ee7c7"></a>
## `tcpip_timeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `msecs` | `u32_t` | Параметр исходного C-объявления. |
| `h` | `sys_timeout_handler` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
err_t tcpip_timeout ( u32_t msecs , sys_timeout_handler h , void * arg )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_timeout(msecs := input_msecs; h := input_h; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:100](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L100)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_d9f2bd5d0cbf65b7"></a>
## `tcpip_try_callback`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `function` | `tcpip_callback_fn` | Параметр исходного C-объявления. |
| `ctx` | `void *` | Параметр исходного C-объявления. |

```c
err_t tcpip_try_callback ( tcpip_callback_fn function , void * ctx )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_try_callback(function := input_function; ctx := input_ctx)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:82](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L82)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_f6bca1d424d8f75a"></a>
## `tcpip_untimeout`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `h` | `sys_timeout_handler` | Параметр исходного C-объявления. |
| `arg` | `void *` | Параметр исходного C-объявления. |

```c
err_t tcpip_untimeout ( sys_timeout_handler h , void * arg )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\tcpip_untimeout(h := input_h; arg := input_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tcpip.h:101](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/tcpip.h#L101)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e96c949063a35562"></a>
## `udp_bind`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB  для привязки к локальному адресу ipaddr и порту. |
| `ipaddr` | `const ip_addr_t *` | локальный адрес IP для привязки. Используйте IP_ANY_TYPE для привязки ко всем локальным интерфейсам. |
| `port` | `u16_t` | локальный порт UDP для привязки. Используйте 0 для автоматической привязки к случайному порту между UDP_LOCAL_PORT_RANGE_START и UDP_LOCAL_PORT_RANGE_END.  Ожидается, что ipaddr и порт будут иметь тот же byte order, что и в печатной плате. |

```c
err_t udp_bind ( struct udp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Результат:** error code lwIP.
- ERR_OK. Успешный. Никакой ошибки не произошло.
- ERR_USE. Указанный ipaddr и порт уже привязаны к другому UDP PCB..

см.: udp_disconnect()

**Форма вызова:**

```lm2
net\lwip\udp_bind(pcb := input_pcb; ipaddr := input_ipaddr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:914](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L914) · [udp.h:122](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L122)


<a id="method-capi_18413ef7ead8d318"></a>
## `udp_bind_netif`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB быть связанным. |
| `netif` | `const struct netif *` | netif для привязки платы udp. Может быть NULL. |

```c
void udp_bind_netif ( struct udp_pcb * pcb , const struct netif * netif )
```

**Native result:** `void`.

см.: udp_disconnect()

**Форма вызова:**

```lm2
net\lwip\udp_bind_netif(pcb := input_pcb; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1036](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1036) · [udp.h:124](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L124)


<a id="method-capi_f09cdadf09fb4ec6"></a>
## `udp_connect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB  для подключения по IP-адресу и порту удаленного доступа. |
| `ipaddr` | `const ip_addr_t *` | удаленный адрес IP для подключения. |
| `port` | `u16_t` | удаленный порт UDP для подключения. |

```c
err_t udp_connect ( struct udp_pcb * pcb , const ip_addr_t * ipaddr , u16_t port )
```

**Результат:** error code lwIP

Ожидается, что ipaddr и порт будут иметь тот же byte order, что и в печатной плате.

Плата udp привязана к случайному локальному порту, если она еще не привязана.

см.: udp_disconnect()

**Форма вызова:**

```lm2
net\lwip\udp_connect(pcb := input_pcb; ipaddr := input_ipaddr; port := input_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1060](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1060) · [udp.h:125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L125)


<a id="method-capi_2bf2071efba9a608"></a>
## `udp_debug_print`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `udphdr` | `struct udp_hdr *` | pointer на заголовок udp в memory. |

```c
void udp_debug_print ( struct udp_hdr * udphdr )
```

Распечатайте информацию заголовка UDP для целей отладки.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\udp_debug_print(udphdr := input_udphdr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1305](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1305) · [udp.h:182](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L182)


<a id="method-capi_6c50bb06dc7e4bbf"></a>
## `udp_disconnect`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | плату udp, которую нужно отключить. |

```c
void udp_disconnect ( struct udp_pcb * pcb )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\udp_disconnect(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1125](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1125) · [udp.h:127](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L127)


<a id="method-capi_01a3a4a6f191116d"></a>
## `udp_init`

### Аргументы

Без аргументов.

```c
void udp_init ( void )
```

Инициализируйте этот модуль.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\udp_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [udp.c:83](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L83) · [udp.h:165](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L165)


<a id="method-capi_f0d4ff27fdfa45a1"></a>
## `udp_input`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `p` | `struct pbuf *` | pbuf для демультиплексирования в payload UDP PCB (p->, указывающую на заголовок UDP) |
| `inp` | `struct netif *` | сетевой интерфейс, на котором была получена датаграмма. |

```c
void udp_input ( struct pbuf * p , struct netif * inp )
```

Следующие function представляют собой интерфейс нижнего уровня для UDP.

Обработать входящую датаграмму UDP.

Учитывая входящую датаграмму UDP (как цепочку pbufs), эта function находит соответствующий UDP PCB  и передает pbuf function Recv pcbs. Если плата не найдена или датаграмма неверна, pbuf освобождается.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\udp_input(p := input_p; inp := input_inp)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:181](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L181) · [udp.h:162](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L162) · [udp.h:163](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L163)


<a id="method-capi_4392af4e2680d76b"></a>
## `udp_netif_ip_addr_changed`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `old_addr` | `const ip_addr_t *` | IP адрес нетифа до изменения |
| `new_addr` | `const ip_addr_t *` | IP адрес нетифа после изменения |

```c
void udp_netif_ip_addr_changed ( const ip_addr_t * old_addr , const ip_addr_t * new_addr )
```

Эта function вызывается из netif.c при изменении адреса.

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\udp_netif_ip_addr_changed(old_addr := input_old_addr; new_addr := input_new_addr)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1283](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1283) · [udp.h:187](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L187)


<a id="method-capi_2e8dccff359f2ffa"></a>
## `udp_new`

### Аргументы

Без аргументов.

```c
struct udp_pcb * udp_new ( void )
```

Следующие function представляют собой интерфейс прикладного уровня для кода UDP.

**Native result:** `struct udp_pcb *`.

**Форма вызова:**

```lm2
net\lwip\udp_new()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [udp.h:117](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L117) · [udp.h:119](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L119)


<a id="method-capi_f7d722e3de73a1e6"></a>
## `udp_new_ip_type`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `type` | `u8_t` | type адреса IP, см. определения `lwip_ip_addr_type`. Если вы хотите прослушивать packet IPv4 и IPv6 (двойной stack), укажите `IPADDR_TYPE_ANY` в качестве argument и привяжите его к `IP_ANY_TYPE`. |

```c
struct udp_pcb * udp_new_ip_type ( u8_t type )
```

**Результат:** UDP PCB , который был создан. NULL, если не удалось выделить structure данных PCB.

см.: udp_remove()

**Форма вызова:**

```lm2
net\lwip\udp_new_ip_type(type := input_type)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1249](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1249) · [udp.h:120](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L120)


<a id="method-capi_e558485fcdcbeccc"></a>
## `udp_recv`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | плата, для которой нужно установить callback Recv |
| `recv` | `udp_recv_fn` | pointer function callback |
| `recv_arg` | `void *` | дополнительный argument для передачи в callback |

```c
void udp_recv ( struct udp_pcb * pcb , udp_recv_fn recv , void * recv_arg )
```

**Native result:** `void`.

**Форма вызова:**

```lm2
net\lwip\udp_recv(pcb := input_pcb; recv := input_recv; recv_arg := input_recv_arg)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1155](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1155) · [udp.h:128](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L128)


<a id="method-capi_e8ab36ff27849b98"></a>
## `udp_remove`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB  следует удалить. PCB удаляется из списка UDP PCB, а structure данных освобождается из memory. |

```c
void udp_remove ( struct udp_pcb * pcb )
```

**Native result:** `void`.

см.: udp_new()

**Форма вызова:**

```lm2
net\lwip\udp_remove(pcb := input_pcb)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:1176](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L1176) · [udp.h:121](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L121)


<a id="method-capi_fba1e764bd9b8982"></a>
## `udp_send`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB  используется для отправки данных. |
| `p` | `struct pbuf *` | цепочка pbuf для отправки.  datagram будет отправлена ​​на текущие remote_ip и remote_port, хранящиеся на плате. Если плата не привязана к порту, она автоматически будет привязана к произвольному порту. |

```c
err_t udp_send ( struct udp_pcb * pcb , struct pbuf * p )
```

**Результат:** error code lwIP.
- ERR_OK. Успешный. Никакой ошибки не произошло.
- ERR_MEM. Из memory.
- ERR_RTE. Не удалось найти маршрут до адреса назначения.
- ERR_VAL. Никакие PCB или PCB не являются двухстековыми.
- Больше ошибок может быть возвращено нижними уровнями протокола.

см.: udp_disconnect() udp_sendto()

**Форма вызова:**

```lm2
net\lwip\udp_send(pcb := input_pcb; p := input_p)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:448](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L448) · [udp.h:138](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L138)


<a id="method-capi_e8cdb8831a351295"></a>
## `udp_send_chksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `have_chksum` | `u8_t` | Параметр исходного C-объявления. |
| `chksum` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t udp_send_chksum ( struct udp_pcb * pcb , struct pbuf * p , u8_t have_chksum , u16_t chksum )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\udp_send_chksum(pcb := input_pcb; p := input_p; have_chksum := input_have_chksum; chksum := input_chksum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.h:148](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L148)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_12c93c42cc5730e9"></a>
## `udp_sendto`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB  используется для отправки данных. |
| `p` | `struct pbuf *` | цепочка pbuf для отправки. |
| `dst_ip` | `const ip_addr_t *` | Адрес назначения IP. |
| `dst_port` | `u16_t` | Порт назначения UDP.  Ожидается, что dst_ip и dst_port будут иметь тот же byte order, что и в печатной плате.  Если у PCB уже есть связь с удаленным адресом, она будет восстановлена после отправки данных. |

```c
err_t udp_sendto ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port )
```

**Результат:** error code lwIP (@возможные error code см. в udp_send)

см.: udp_disconnect() udp_send()

**Форма вызова:**

```lm2
net\lwip\udp_sendto(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; dst_port := input_dst_port)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:504](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L504) · [udp.h:136](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L136)


<a id="method-capi_d5b6ee42e005a972"></a>
## `udp_sendto_chksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `dst_ip` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `dst_port` | `u16_t` | Параметр исходного C-объявления. |
| `have_chksum` | `u8_t` | Параметр исходного C-объявления. |
| `chksum` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t udp_sendto_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , u8_t have_chksum , u16_t chksum )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\udp_sendto_chksum(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; dst_port := input_dst_port; have_chksum := input_have_chksum; chksum := input_chksum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.h:145](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L145)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_705dcf3a60ad77b5"></a>
## `udp_sendto_if`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | UDP PCB  используется для отправки данных. |
| `p` | `struct pbuf *` | цепочка pbuf для отправки. |
| `dst_ip` | `const ip_addr_t *` | Адрес назначения IP. |
| `dst_port` | `u16_t` | Порт назначения UDP. |
| `netif` | `struct netif *` | netif, используемый для отправки.  Ожидается, что dst_ip и dst_port будут иметь тот же byte order, что и в печатной плате. |

```c
err_t udp_sendto_if ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif )
```

**Результат:** error code lwIP (@возможные error code см. в udp_send)

см.: udp_disconnect() udp_send()

**Форма вызова:**

```lm2
net\lwip\udp_sendto_if(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; dst_port := input_dst_port; netif := input_netif)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:606](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L606) · [udp.h:130](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L130)


<a id="method-capi_2d2902bc5ddf8dad"></a>
## `udp_sendto_if_chksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `dst_ip` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `dst_port` | `u16_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `have_chksum` | `u8_t` | Параметр исходного C-объявления. |
| `chksum` | `u16_t` | Параметр исходного C-объявления. |

```c
err_t udp_sendto_if_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , u8_t have_chksum , u16_t chksum )
```

То же, что udp_sendto_if(), но с контрольной суммой.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\udp_sendto_if_chksum(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; dst_port := input_dst_port; netif := input_netif; have_chksum := input_have_chksum; chksum := input_chksum)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:634](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L634) · [udp.h:141](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L141)


<a id="method-capi_114f3e69e2b9cf65"></a>
## `udp_sendto_if_src`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `dst_ip` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `dst_port` | `u16_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `src_ip` | `const ip_addr_t *` | Параметр исходного C-объявления. |

```c
err_t udp_sendto_if_src ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , const ip_addr_t * src_ip )
```

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\udp_sendto_if_src(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; dst_port := input_dst_port; netif := input_netif; src_ip := input_src_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.h:133](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L133)

В сохранённых исходниках нет отдельного пояснения к этому объявлению. Сигнатура и форма вызова выше взяты из исходников; правила владения ресурсами и обработки ошибок не выводятся из имён.


<a id="method-capi_e4081ea1c771b898"></a>
## `udp_sendto_if_src_chksum`

### Аргументы

| Имя | Native type | Назначение |
|---|---|---|
| `pcb` | `struct udp_pcb *` | Параметр исходного C-объявления. |
| `p` | `struct pbuf *` | Параметр исходного C-объявления. |
| `dst_ip` | `const ip_addr_t *` | Параметр исходного C-объявления. |
| `dst_port` | `u16_t` | Параметр исходного C-объявления. |
| `netif` | `struct netif *` | Параметр исходного C-объявления. |
| `have_chksum` | `u8_t` | Параметр исходного C-объявления. |
| `chksum` | `u16_t` | Параметр исходного C-объявления. |
| `src_ip` | `const ip_addr_t *` | Параметр исходного C-объявления. |

```c
err_t udp_sendto_if_src_chksum ( struct udp_pcb * pcb , struct pbuf * p , const ip_addr_t * dst_ip , u16_t dst_port , struct netif * netif , u8_t have_chksum , u16_t chksum , const ip_addr_t * src_ip )
```

То же, что udp_sendto_if_src(), но с контрольной суммой.

**Native result:** `err_t`.

**Форма вызова:**

```lm2
net\lwip\udp_sendto_if_src_chksum(pcb := input_pcb; p := input_p; dst_ip := input_dst_ip; dst_port := input_dst_port; netif := input_netif; have_chksum := input_have_chksum; chksum := input_chksum; src_ip := input_src_ip)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [udp.c:709](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/core/udp.c#L709) · [udp.h:150](https://github.com/lwip-tcpip/lwip/blob/3aa95579e578b97b42d7871fe480f2601313066e/src/include/lwip/udp.h#L150)
