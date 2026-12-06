# systems:libssh2 — method reference

Pinned source version: `libssh2-1.11.1`. License: BSD-3-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_f4a34fad7704030c"></a>
## `libssh2_agent_connect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_agent_connect ( LIBSSH2_AGENT * agent )
```

libssh2_agent_connect()

Connect to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_connect

Connect to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_connect(agent := input_agent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L808) · [libssh2.h:1355](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1355) · [libssh2.h:1363](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1363)


<a id="method-capi_1ecb223bb7401e6e"></a>
## `libssh2_agent_disconnect`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_agent_disconnect ( LIBSSH2_AGENT * agent )
```

libssh2_agent_disconnect()

Close a connection to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_disconnect

Close a connection to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_disconnect(agent := input_agent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:962](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L962) · [libssh2.h:1421](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1421) · [libssh2.h:1429](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1429)


<a id="method-capi_a612651f2d8bd1a7"></a>
## `libssh2_agent_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_agent_free ( LIBSSH2_AGENT * agent )
```

libssh2_agent_free()

Free an ssh-agent handle.  This function also frees the internal
collection of public keys.

libssh2_agent_free

Free an ssh-agent handle.  This function also frees the internal
collection of public keys.

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_free(agent := input_agent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:977](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L977) · [libssh2.h:1431](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1431) · [libssh2.h:1438](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1438)


<a id="method-capi_c8fb2fa8cd8e04e5"></a>
## `libssh2_agent_get_identity`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |
| `store` | `struct libssh2_agent_publickey * *` | Parameter of the source C declaration. |
| `prev` | `struct libssh2_agent_publickey *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_agent_get_identity ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * * store , struct libssh2_agent_publickey * prev )
```

libssh2_agent_get_identity()

Traverse the internal list of public keys. Pass NULL to 'prev' to get
the first one. Or pass a pointer to the previously returned one to get the
next.

libssh2_agent_get_identity

Traverse the internal list of public keys. Pass NULL to 'prev' to get
the first one. Or pass a pointer to the previously returned one to get the
next.

**Result:** 0 if a fine public key was stored in 'store'
1 if end of public keys
[negative] on errors

**Call shape:**

```lm2
net\ssh\libssh2\agent_get_identity(agent := input_agent; store := input_store; prev := input_prev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:844](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L844) · [libssh2.h:1375](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1375) · [libssh2.h:1388](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1388)


<a id="method-capi_6278d81e00628fa5"></a>
## `libssh2_agent_get_identity_path`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |

```c
LIBSSH2_API const char * libssh2_agent_get_identity_path ( LIBSSH2_AGENT * agent )
```

libssh2_agent_get_identity_path()

Returns the custom agent identity socket path if set

libssh2_agent_get_identity_path

Returns the custom agent socket path if set

**Native result:** `const char *`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_get_identity_path(agent := input_agent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:1023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L1023) · [libssh2.h:1450](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1450) · [libssh2.h:1457](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1457)


<a id="method-capi_227f387c01fc0796"></a>
## `libssh2_agent_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_AGENT * libssh2_agent_init ( LIBSSH2_SESSION * session )
```

libssh2_agent_init()

Init an ssh-agent handle. Returns the pointer to the handle.

libssh2_agent_init

Init an ssh-agent handle. Returns the pointer to the handle.

**Native result:** `LIBSSH2_AGENT *`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_init(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:777](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L777) · [libssh2.h:1346](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1346) · [libssh2.h:1353](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1353)


<a id="method-capi_3b175b5881bd333f"></a>
## `libssh2_agent_list_identities`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_agent_list_identities ( LIBSSH2_AGENT * agent )
```

libssh2_agent_list_identities()

Request an ssh-agent to list identities.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_list_identities

Request ssh-agent to list identities.

Returns 0 if succeeded, or a negative value for error.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_list_identities(agent := input_agent)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:828](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L828) · [libssh2.h:1365](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1365) · [libssh2.h:1373](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1373)


<a id="method-capi_ac1ee00684dbfb77"></a>
## `libssh2_agent_set_identity_path`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_agent_set_identity_path ( LIBSSH2_AGENT * agent , const char * path )
```

libssh2_agent_set_identity_path()

Allows a custom agent identity socket path beyond SSH_AUTH_SOCK env

libssh2_agent_set_identity_path

Allows a custom agent socket path beyond SSH_AUTH_SOCK env

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_set_identity_path(agent := input_agent; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:998](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L998) · [libssh2.h:1440](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1440) · [libssh2.h:1447](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1447)


<a id="method-capi_c14b67e02db40f2d"></a>
## `libssh2_agent_sign`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |
| `identity` | `struct libssh2_agent_publickey *` | Parameter of the source C declaration. |
| `sig` | `unsigned char * *` | Parameter of the source C declaration. |
| `s_len` | `size_t *` | Parameter of the source C declaration. |
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `d_len` | `size_t` | Parameter of the source C declaration. |
| `method` | `const char *` | Parameter of the source C declaration. |
| `method_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_agent_sign ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * identity , unsigned char * * sig , size_t * s_len , const unsigned char * data , size_t d_len , const char * method , unsigned int method_len )
```

libssh2_agent_sign()

Sign a payload using a system-installed ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_sign

Sign a payload using a system-installed ssh-agent.

Returns 0 if succeeded, or a negative value for error.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_sign(agent := input_agent; identity := input_identity; sig := input_sig; s_len := input_s_len; data := input_data; d_len := input_d_len; method := input_method; method_len := input_method_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:911](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L911) · [libssh2.h:1404](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1404) · [libssh2.h:1412](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1412)


<a id="method-capi_cef5e4bd797a009c"></a>
## `libssh2_agent_userauth`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `agent` | `LIBSSH2_AGENT *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `identity` | `struct libssh2_agent_publickey *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_agent_userauth ( LIBSSH2_AGENT * agent , const char * username , struct libssh2_agent_publickey * identity )
```

libssh2_agent_userauth()

Do publickey user authentication with the help of ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_userauth

Do publickey user authentication with the help of ssh-agent.

Returns 0 if succeeded, or a negative value for error.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\agent_userauth(agent := input_agent; username := input_username; identity := input_identity)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [agent.c:881](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/agent.c#L881) · [libssh2.h:1392](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1392) · [libssh2.h:1400](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1400)


<a id="method-capi_cdf0133956abeb3e"></a>
## `libssh2_banner_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `banner` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_DEPRECATED ( 1.4 . 0 , "Use libssh2_session_banner_set()" ) LIBSSH2_API int libssh2_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

libssh2_banner_set Set the local banner. DEPRECATED VERSION

**Native result:** `( 1.4 . 0 , "Use libssh2_session_banner_set()" ) int`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [session.c:422](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L422) · [libssh2.h:666](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L666)


<a id="method-capi_cf3ddf31bace3461"></a>
## `libssh2_base64_decode`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `dest` | `char * *` | Parameter of the source C declaration. |
| `dest_len` | `unsigned int *` | Parameter of the source C declaration. |
| `src` | `const char *` | Parameter of the source C declaration. |
| `src_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_base64_decode ( LIBSSH2_SESSION * session , char * * dest , unsigned int * dest_len , const char * src , unsigned int src_len )
```

DEPRECATED

libssh2_base64_decode

Legacy public function. DEPRECATED.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\base64_decode(session := input_session; dest := input_dest; dest_len := input_dest_len; src := input_src; src_len := input_src_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [misc.c:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L356) · [libssh2.h:1070](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1070) · [libssh2.h:1071](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1071)


<a id="method-capi_29cb60341dd84180"></a>
## `libssh2_channel_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_close ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_close

Close a channel

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    }
    else
        break;
}
exitcode = 127;
while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
    waitsocket(sock, session);

if(rc == 0) {
    exitcode = libssh2_channel_get_exit_status(channel);
    libssh2_channel_get_exit_signal(channel, &exitsignal,
                                    NULL, NULL, NULL, NULL, NULL);
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\channel_close(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2729](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2729) · [libssh2.h:1045](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1045) · [ssh2_exec.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L276)


<a id="method-capi_5b4de338abe80f04"></a>
## `libssh2_channel_direct_streamlocal_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `socket_path` | `const char *` | Parameter of the source C declaration. |
| `shost` | `const char *` | Parameter of the source C declaration. |
| `sport` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_streamlocal_ex ( LIBSSH2_SESSION * session , const char * socket_path , const char * shost , int sport )
```

libssh2_channel_direct_streamlocal_ex

Tunnel TCP/IP connect through the SSH session to direct UNIX socket

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_direct_streamlocal_ex(session := input_session; socket_path := input_socket_path; shost := input_shost; sport := input_sport)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L515) · [libssh2.h:856](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L856)


<a id="method-capi_0d07ae9c9df07499"></a>
## `libssh2_channel_direct_tcpip_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `shost` | `const char *` | Parameter of the source C declaration. |
| `sport` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_tcpip_ex ( LIBSSH2_SESSION * session , const char * host , int port , const char * shost , int sport )
```

libssh2_channel_direct_tcpip_ex

Tunnel TCP/IP connect through the SSH session to direct host/port

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_direct_tcpip_ex(session := input_session; host := input_host; port := input_port; shost := input_shost; sport := input_sport)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:437](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L437) · [libssh2.h:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L850)


<a id="method-capi_4bbed693c5d12453"></a>
## `libssh2_channel_eof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_eof

Read channel's eof status

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_eof(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2538](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2538) · [libssh2.h:1043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1043)


<a id="method-capi_c7a3771913413b26"></a>
## `libssh2_channel_flush_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `streamid` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_flush_ex ( LIBSSH2_CHANNEL * channel , int streamid )
```

libssh2_channel_flush_ex

Flush data from one (or all) stream
Returns number of bytes flushed, or negative on failure

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_flush_ex(channel := input_channel; streamid := input_streamid)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1761](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1761) · [libssh2.h:1028](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1028)


<a id="method-capi_a7569e0363015ed4"></a>
## `libssh2_channel_forward_accept`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `listener` | `LIBSSH2_LISTENER *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_forward_accept ( LIBSSH2_LISTENER * listener )
```

libssh2_channel_forward_accept

Accept a connection

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_forward_accept(listener := input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:859](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L859) · [libssh2.h:870](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L870)


<a id="method-capi_84ab3728bf1adf4e"></a>
## `libssh2_channel_forward_cancel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `listener` | `LIBSSH2_LISTENER *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_forward_cancel ( LIBSSH2_LISTENER * listener )
```

libssh2_channel_forward_cancel

Stop listening on a remote port and free the listener
Toss out any pending (un-accept()ed) connections

Return 0 on success, LIBSSH2_ERROR_EAGAIN if would block, -1 on error

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_forward_cancel(listener := input_listener)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:800](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L800) · [libssh2.h:867](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L867)


<a id="method-capi_646dc8de5f49b8cb"></a>
## `libssh2_channel_forward_listen_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `bound_port` | `int *` | Parameter of the source C declaration. |
| `queue_maxsize` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_LISTENER * libssh2_channel_forward_listen_ex ( LIBSSH2_SESSION * session , const char * host , int port , int * bound_port , int queue_maxsize )
```

libssh2_channel_forward_listen_ex

Bind a port on the remote host and listen for connections

**Native result:** `LIBSSH2_LISTENER *`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_forward_listen_ex(session := input_session; host := input_host; port := input_port; bound_port := input_bound_port; queue_maxsize := input_queue_maxsize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L690) · [libssh2.h:861](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L861)


<a id="method-capi_f1699f30b1988a24"></a>
## `libssh2_channel_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_free ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_free

Make sure a channel is closed, then remove the channel from the session
and free its resource(s)

Returns 0 on success, negative on failure

**Native result:** `int`.

**Upstream usage excerpt:**

```c
        fprintf(stderr, "\nGot signal: %s\n", exitsignal);
    else
        fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
                exitcode, (long)bytecount);

    libssh2_channel_free(channel);
    channel = NULL;

shutdown:

    if(session) {
        libssh2_session_disconnect(session, "Normal Shutdown");
        libssh2_session_free(session);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\channel_free(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2893](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2893) · [libssh2.h:1047](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1047) · [ssh2_exec.c:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L291)


<a id="method-capi_c869d83719fe01ea"></a>
## `libssh2_channel_get_exit_signal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `exitsignal` | `char * *` | Parameter of the source C declaration. |
| `exitsignal_len` | `size_t *` | Parameter of the source C declaration. |
| `errmsg` | `char * *` | Parameter of the source C declaration. |
| `errmsg_len` | `size_t *` | Parameter of the source C declaration. |
| `langtag` | `char * *` | Parameter of the source C declaration. |
| `langtag_len` | `size_t *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_get_exit_signal ( LIBSSH2_CHANNEL * channel , char * * exitsignal , size_t * exitsignal_len , char * * errmsg , size_t * errmsg_len , char * * langtag , size_t * langtag_len )
```

libssh2_channel_get_exit_signal

Get exit signal (without leading "SIG"), error message, and language
tag into newly allocated buffers of indicated length.  Caller can
use NULL pointers to indicate that the value should not be set.  The
*_len variables are set if they are non-NULL even if the
corresponding string parameter is NULL.  Returns LIBSSH2_ERROR_NONE
on success, or an API error code.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
    waitsocket(sock, session);

if(rc == 0) {
    exitcode = libssh2_channel_get_exit_status(channel);
    libssh2_channel_get_exit_signal(channel, &exitsignal,
                                    NULL, NULL, NULL, NULL, NULL);
}

if(exitsignal)
    fprintf(stderr, "\nGot signal: %s\n", exitsignal);
else
    fprintf(stderr, "\nEXIT: %d bytecount: %ld\n",
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\channel_get_exit_signal(channel := input_channel; exitsignal := input_exitsignal; exitsignal_len := input_exitsignal_len; errmsg := input_errmsg; errmsg_len := input_errmsg_len; langtag := input_langtag; langtag_len := input_langtag_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1797](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1797) · [libssh2.h:1035](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1035) · [ssh2_exec.c:281](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L281)


<a id="method-capi_8c6a767239004f0c"></a>
## `libssh2_channel_get_exit_status`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_get_exit_status ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_get_exit_status

Return the channel's program exit status. Note that the actual protocol
provides the full 32bit this function returns.  We cannot abuse it to
return error values in case of errors so we return a zero if channel is
NULL.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
exitcode = 127;
while((rc = libssh2_channel_close(channel)) == LIBSSH2_ERROR_EAGAIN)
    waitsocket(sock, session);

if(rc == 0) {
    exitcode = libssh2_channel_get_exit_status(channel);
    libssh2_channel_get_exit_signal(channel, &exitsignal,
                                    NULL, NULL, NULL, NULL, NULL);
}

if(exitsignal)
    fprintf(stderr, "\nGot signal: %s\n", exitsignal);
else
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\channel_get_exit_status(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1780](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1780) · [libssh2.h:1034](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1034) · [ssh2_exec.c:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L280)


<a id="method-capi_a327227147429239"></a>
## `libssh2_channel_handle_extended_data`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `ignore_mode` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) LIBSSH2_API void libssh2_channel_handle_extended_data ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

libssh2_channel_handle_extended_data (DEPRECATED, DO NOT USE!)

How should extended data look to the calling app?  Keep it in separate
channels[_read() _read_stdder()]? (NORMAL) Merge the extended data to the
standard data? [everything via _read()]? (MERGE) Ignore it entirely [toss
out packets as they come in]? (IGNORE)

**Native result:** `( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) void`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [channel.c:2042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2042) · [libssh2.h:1005](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1005)


<a id="method-capi_efdfa59577d4b8a1"></a>
## `libssh2_channel_handle_extended_data2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `ignore_mode` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_handle_extended_data2 ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

libssh2_channel_handle_extended_data2

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_handle_extended_data2(channel := input_channel; ignore_mode := input_ignore_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2023](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2023) · [libssh2.h:1008](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1008)


<a id="method-capi_8795cf0e3701a886"></a>
## `libssh2_channel_open_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `channel_type` | `const char *` | Parameter of the source C declaration. |
| `channel_type_len` | `unsigned int` | Parameter of the source C declaration. |
| `window_size` | `unsigned int` | Parameter of the source C declaration. |
| `packet_size` | `unsigned int` | Parameter of the source C declaration. |
| `message` | `const char *` | Parameter of the source C declaration. |
| `message_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_open_ex ( LIBSSH2_SESSION * session , const char * channel_type , unsigned int channel_type_len , unsigned int window_size , unsigned int packet_size , const char * message , unsigned int message_len )
```

Returned by any function that would block during a read/write operation

libssh2_channel_open_ex

Establish a generic session channel

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_open_ex(session := input_session; channel_type := input_channel_type; channel_type_len := input_channel_type_len; window_size := input_window_size; packet_size := input_packet_size; message := input_message; message_len := input_message_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:352](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L352) · [libssh2.h:835](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L835) · [libssh2.h:839](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L839)


<a id="method-capi_ae41489e08b6da18"></a>
## `libssh2_channel_process_startup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `request` | `const char *` | Parameter of the source C declaration. |
| `request_len` | `unsigned int` | Parameter of the source C declaration. |
| `message` | `const char *` | Parameter of the source C declaration. |
| `message_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_process_startup ( LIBSSH2_CHANNEL * channel , const char * request , unsigned int request_len , const char * message , unsigned int message_len )
```

libssh2_channel_process_startup

Primitive for libssh2_channel_(shell|exec|subsystem)

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_process_startup(channel := input_channel; request := input_request; request_len := input_request_len; message := input_message; message_len := input_message_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1628) · [libssh2.h:922](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L922)


<a id="method-capi_201906a64d697ce9"></a>
## `libssh2_channel_read_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `stream_id` | `int` | Parameter of the source C declaration. |
| `buf` | `char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API ssize_t libssh2_channel_read_ex ( LIBSSH2_CHANNEL * channel , int stream_id , char * buf , size_t buflen )
```

libssh2_channel_read_ex

Read data from a channel (blocking or non-blocking depending on set state)

When this is done non-blocking, it is important to not return 0 until the
currently read channel is complete. If we read stuff from the wire but it
was no payload data to fill in the buffer with, we MUST make sure to return
LIBSSH2_ERROR_EAGAIN.

This function will first make sure there's a receive window enough to
receive a full buffer's wort of contents. An application may choose to
adjust the receive window more to increase transfer performance.

**Native result:** `ssize_t`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_read_ex(channel := input_channel; stream_id := input_stream_id; buf := input_buf; buflen := input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2227](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2227) · [libssh2.h:938](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L938)


<a id="method-capi_6aca0076577e2710"></a>
## `libssh2_channel_receive_window_adjust`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `adjustment` | `unsigned long` | Parameter of the source C declaration. |
| `force` | `unsigned char` | Parameter of the source C declaration. |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) LIBSSH2_API unsigned long libssh2_channel_receive_window_adjust ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force )
```

libssh2_channel_receive_window_adjust (DEPRECATED, DO NOT USE!)

Adjust the receive window for a channel by adjustment bytes. If the amount
to be adjusted is less than LIBSSH2_CHANNEL_MINADJUST and force is 0 the
adjustment amount will be queued for a later packet.

Returns the new size of the receive window (as understood by remote end).
Note that it might return EAGAIN too which is highly stupid.

**Native result:** `( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) unsigned long`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [channel.c:1934](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1934) · [libssh2.h:961](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L961)


<a id="method-capi_557b5bc57d5cd720"></a>
## `libssh2_channel_receive_window_adjust2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `adjustment` | `unsigned long` | Parameter of the source C declaration. |
| `force` | `unsigned char` | Parameter of the source C declaration. |
| `storewindow` | `unsigned int *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_receive_window_adjust2 ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force , unsigned int * storewindow )
```

libssh2_channel_receive_window_adjust2

Adjust the receive window for a channel by adjustment bytes. If the amount
to be adjusted is less than LIBSSH2_CHANNEL_MINADJUST and force is 0 the
adjustment amount will be queued for a later packet.

Stores the new size of the receive window in the data 'window' points to.

Returns the "normal" error code: 0 for success, negative for failure.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_receive_window_adjust2(channel := input_channel; adjustment := input_adjustment; force := input_force; storewindow := input_storewindow)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1967](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1967) · [libssh2.h:966](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L966)


<a id="method-capi_1a92a97867dee381"></a>
## `libssh2_channel_request_auth_agent`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_request_auth_agent ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_request_auth_agent

Requests that agent forwarding be enabled for the session. The
request must be sent over a specific channel, which starts the agent
listener on the remote side. Once the channel is closed, the agent
listener continues to exist.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_request_auth_agent(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1213](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1213) · [libssh2.h:883](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L883)


<a id="method-capi_d46838c0bd6285d1"></a>
## `libssh2_channel_request_pty_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `term` | `const char *` | Parameter of the source C declaration. |
| `term_len` | `unsigned int` | Parameter of the source C declaration. |
| `modes` | `const char *` | Parameter of the source C declaration. |
| `modes_len` | `unsigned int` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |
| `width_px` | `int` | Parameter of the source C declaration. |
| `height_px` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_request_pty_ex ( LIBSSH2_CHANNEL * channel , const char * term , unsigned int term_len , const char * modes , unsigned int modes_len , int width , int height , int width_px , int height_px )
```

libssh2_channel_request_pty_ex Duh... Request a PTY

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_request_pty_ex(channel := input_channel; term := input_term; term_len := input_term_len; modes := input_modes; modes_len := input_modes_len; width := input_width; height := input_height; width_px := input_width_px; height_px := input_height_px)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1267) · [libssh2.h:885](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L885)


<a id="method-capi_b28aafd557264b20"></a>
## `libssh2_channel_request_pty_size_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `width` | `int` | Parameter of the source C declaration. |
| `height` | `int` | Parameter of the source C declaration. |
| `width_px` | `int` | Parameter of the source C declaration. |
| `height_px` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_request_pty_size_ex ( LIBSSH2_CHANNEL * channel , int width , int height , int width_px , int height_px )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_request_pty_size_ex(channel := input_channel; width := input_width; height := input_height; width_px := input_width_px; height_px := input_height_px)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:901](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L901)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c7dea1e9c895aacf"></a>
## `libssh2_channel_send_eof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_send_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_send_eof

Send EOF on channel

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_send_eof(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2521](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2521) · [libssh2.h:1042](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1042)


<a id="method-capi_076f159eff9774af"></a>
## `libssh2_channel_set_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `blocking` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_channel_set_blocking ( LIBSSH2_CHANNEL * channel , int blocking )
```

libssh2_channel_set_blocking

Set a channel's BEHAVIOR blocking on or off. The socket will remain non-
blocking.

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_set_blocking(channel := input_channel; blocking := input_blocking)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1650](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1650) · [libssh2.h:992](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L992)


<a id="method-capi_a893b43d8abf410e"></a>
## `libssh2_channel_setenv_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `varname` | `const char *` | Parameter of the source C declaration. |
| `varname_len` | `unsigned int` | Parameter of the source C declaration. |
| `value` | `const char *` | Parameter of the source C declaration. |
| `value_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_setenv_ex ( LIBSSH2_CHANNEL * channel , const char * varname , unsigned int varname_len , const char * value , unsigned int value_len )
```

libssh2_channel_setenv_ex

Set an environment variable prior to requesting a shell/program/subsystem

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_setenv_ex(channel := input_channel; varname := input_varname; varname_len := input_varname_len; value := input_value; value_len := input_value_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:986](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L986) · [libssh2.h:872](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L872)


<a id="method-capi_617e229cdc8a9574"></a>
## `libssh2_channel_signal_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `signame` | `const char *` | Parameter of the source C declaration. |
| `signame_len` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_signal_ex ( LIBSSH2_CHANNEL * channel , const char * signame , size_t signame_len )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_signal_ex(channel := input_channel; signame := input_signame; signame_len := input_signame_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:916](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L916)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_bc98da778b57d7d3"></a>
## `libssh2_channel_wait_closed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_wait_closed ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_wait_closed

Awaiting channel close after EOF

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_wait_closed(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2790](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2790) · [libssh2.h:1046](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1046)


<a id="method-capi_f4f7fb14a0a26456"></a>
## `libssh2_channel_wait_eof`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_wait_eof ( LIBSSH2_CHANNEL * channel )
```

libssh2_channel_wait_eof

Awaiting channel EOF

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_wait_eof(channel := input_channel)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2629](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2629) · [libssh2.h:1044](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1044)


<a id="method-capi_00a091b3db677d48"></a>
## `libssh2_channel_window_read_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `read_avail` | `unsigned long *` | Parameter of the source C declaration. |
| `window_size_initial` | `unsigned long *` | Parameter of the source C declaration. |

```c
LIBSSH2_API unsigned long libssh2_channel_window_read_ex ( LIBSSH2_CHANNEL * channel , unsigned long * read_avail , unsigned long * window_size_initial )
```

**Native result:** `unsigned long`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_window_read_ex(channel := input_channel; read_avail := input_read_avail; window_size_initial := input_window_size_initial)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L952)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_98c75183f8d2440e"></a>
## `libssh2_channel_window_write_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `window_size_initial` | `unsigned long *` | Parameter of the source C declaration. |

```c
LIBSSH2_API unsigned long libssh2_channel_window_write_ex ( LIBSSH2_CHANNEL * channel , unsigned long * window_size_initial )
```

libssh2_channel_window_write_ex

Check the status of the write window Returns the number of bytes which may
be safely written on the channel without blocking window_size_initial (if
passed) will be populated with the size of the initial window as defined by
the channel_open request

**Native result:** `unsigned long`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_window_write_ex(channel := input_channel; window_size_initial := input_window_size_initial)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2969](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2969) · [libssh2.h:983](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L983)


<a id="method-capi_33ed26c8697e55d6"></a>
## `libssh2_channel_write_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `stream_id` | `int` | Parameter of the source C declaration. |
| `buf` | `const char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API ssize_t libssh2_channel_write_ex ( LIBSSH2_CHANNEL * channel , int stream_id , const char * buf , size_t buflen )
```

libssh2_channel_write_ex

Send data to a channel

**Native result:** `ssize_t`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_write_ex(channel := input_channel; stream_id := input_stream_id; buf := input_buf; buflen := input_buflen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:2470](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L2470) · [libssh2.h:971](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L971)


<a id="method-capi_313bc317232d20b7"></a>
## `libssh2_channel_x11_req_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `single_connection` | `int` | Parameter of the source C declaration. |
| `auth_proto` | `const char *` | Parameter of the source C declaration. |
| `auth_cookie` | `const char *` | Parameter of the source C declaration. |
| `screen_number` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_channel_x11_req_ex ( LIBSSH2_CHANNEL * channel , int single_connection , const char * auth_proto , const char * auth_cookie , int screen_number )
```

libssh2_channel_x11_req_ex Request X11 forwarding

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\channel_x11_req_ex(channel := input_channel; single_connection := input_single_connection; auth_proto := input_auth_proto; auth_cookie := input_auth_cookie; screen_number := input_screen_number)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [channel.c:1499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/channel.c#L1499) · [libssh2.h:908](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L908)


<a id="method-capi_d2ae6c00b02086bd"></a>
## `libssh2_crypto_engine`

### Arguments

No arguments.

```c
LIBSSH2_API libssh2_crypto_engine_t libssh2_crypto_engine ( void )
```

**Native result:** `libssh2_crypto_engine_t`.

**Call shape:**

```lm2
net\ssh\libssh2\crypto_engine()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [libssh2.h:1088](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1088)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1b35217636878d6a"></a>
## `libssh2_exit`

### Arguments

No arguments.

```c
LIBSSH2_API void libssh2_exit ( void )
```

libssh2_exit()

Exit the libssh2 functions and free's all memory used internal.

**Native result:** `void`.

**Upstream usage excerpt:**

```c
        LIBSSH2_SOCKET_CLOSE(sock);
    }

    fprintf(stderr, "all done\n");

    libssh2_exit();

#ifdef _WIN32
    WSACleanup();
#endif

    return 0;
}
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\exit()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [libssh2.h:616](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L616) · [libssh2.h:621](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L621) · [sftp.c:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L302)


<a id="method-capi_09cc2e799c91c792"></a>
## `libssh2_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `ptr` | `void *` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_free ( LIBSSH2_SESSION * session , void * ptr )
```

libssh2_free()

Deallocate memory allocated by earlier call to libssh2 functions.

---- End of Base64 Encoding ----

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\free(session := input_session; ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [misc.c:509](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/misc.c#L509) · [libssh2.h:623](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L623) · [libssh2.h:628](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L628)


<a id="method-capi_b29d195275c1b6a0"></a>
## `libssh2_hostkey_hash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `hash_type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API const char * libssh2_hostkey_hash ( LIBSSH2_SESSION * session , int hash_type )
```

libssh2_hostkey_hash

Returns hash signature
Returned buffer should NOT be freed
Length of buffer is determined by hash type
i.e. MD5 == 16, SHA1 == 20, SHA256 == 32

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c
/* At this point we have not yet authenticated.  The first thing to do
 * is check the hostkey's fingerprint against our known hosts Your app
 * may have it hard coded, may go to a file, may present it to the
 * user, that's your call
 */
fingerprint = libssh2_hostkey_hash(session, LIBSSH2_HOSTKEY_HASH_SHA1);
fprintf(stderr, "Fingerprint: ");
for(i = 0; i < 20; i++) {
    fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
}
fprintf(stderr, "\n");

/* check what authentication methods are available */
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\hostkey_hash(session := input_session; hash_type := input_hash_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hostkey.c:1383](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1383) · [libssh2.h:684](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L684) · [sftp.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L178)


<a id="method-capi_d2e2a72555aba9ee"></a>
## `libssh2_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `flags` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_init ( int flags )
```

libssh2_init()

Initialize the libssh2 functions.  This typically initialize the
crypto library.  It uses a global state, and is not thread safe --
you must make sure this function is not called concurrently.

Flags can be:
0:                              Normal initialize
LIBSSH2_INIT_NO_CRYPTO:         Do not initialize the crypto library (ie.
OPENSSL_add_cipher_algoritms() for OpenSSL

Returns 0 if succeeded, or a negative value for error.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
}
if(argc > 4) {
    sftppath = argv[4];
}

rc = libssh2_init(0);
if(rc) {
    fprintf(stderr, "libssh2 initialization failed (%d)\n", rc);
    return 1;
}

/*
 * The application code is responsible for creating the socket
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\init(flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:600](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L600) · [libssh2.h:614](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L614) · [sftp.c:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L130)


<a id="method-capi_922b44198dec93cf"></a>
## `libssh2_keepalive_config`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `want_reply` | `int` | Parameter of the source C declaration. |
| `interval` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_keepalive_config ( LIBSSH2_SESSION * session , int want_reply , unsigned int interval )
```

libssh2_keepalive_config()

Set how often keepalive messages should be sent.  WANT_REPLY
indicates whether the keepalive messages should request a response
from the server.  INTERVAL is number of seconds that can pass
without any I/O, use 0 (the default) to disable keepalives.  To
avoid some busy-loop corner-cases, if you specify an interval of 1
it will be treated as 2.

Note that non-blocking applications are responsible for sending the
keepalive messages using libssh2_keepalive_send().

Keep-alive stuff.

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\keepalive_config(session := input_session; want_reply := input_want_reply; interval := input_interval)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [keepalive.c:43](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/keepalive.c#L43) · [libssh2.h:1459](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1459) · [libssh2.h:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1472)


<a id="method-capi_b3e06160e6e38e7b"></a>
## `libssh2_keepalive_send`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `seconds_to_next` | `int *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_keepalive_send ( LIBSSH2_SESSION * session , int * seconds_to_next )
```

libssh2_keepalive_send()

Send a keepalive message if needed.  SECONDS_TO_NEXT indicates how
many seconds you can sleep after this call before you need to call
it again.  Returns 0 on success, or LIBSSH2_ERROR_SOCKET_SEND on
I/O errors.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\keepalive_send(session := input_session; seconds_to_next := input_seconds_to_next)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:1476](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1476) · [libssh2.h:1484](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1484)


<a id="method-capi_25c6910a61a3edcb"></a>
## `libssh2_knownhost_add`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |
| `salt` | `const char *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `keylen` | `size_t` | Parameter of the source C declaration. |
| `typemask` | `int` | Parameter of the source C declaration. |
| `store` | `struct libssh2_knownhost * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_add ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * store )
```

libssh2_knownhost_add

Add a host and its associated key to the collection of known hosts.

The 'type' argument specifies on what format the given host and keys are:

plain  - ascii "hostname.domain.tld"
sha1   - SHA1(<salt> <host>) base64-encoded!
custom - another hash

If 'sha1' is selected as type, the salt must be provided to the salt
argument. This too base64 encoded.

The SHA-1 hash is what OpenSSH can be told to use in known_hosts files.  If
a custom type is used, salt is ignored and you must provide the host
pre-hashed when checking for it in the libssh2_knownhost_check() function.

The keylen parameter may be omitted (zero) if the key is provided as a
NULL-terminated base64-encoded string.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_add(hosts := input_hosts; host := input_host; salt := input_salt; key := input_key; keylen := input_keylen; typemask := input_typemask; store := input_store)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:261](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L261) · [libssh2.h:1158](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1158)


<a id="method-capi_b36be01363a6c0ad"></a>
## `libssh2_knownhost_addc`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |
| `salt` | `const char *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `keylen` | `size_t` | Parameter of the source C declaration. |
| `comment` | `const char *` | Parameter of the source C declaration. |
| `commentlen` | `size_t` | Parameter of the source C declaration. |
| `typemask` | `int` | Parameter of the source C declaration. |
| `store` | `struct libssh2_knownhost * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_addc ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , const char * comment , size_t commentlen , int typemask , struct libssh2_knownhost * * store )
```

libssh2_knownhost_addc()

Add a host and its associated key to the collection of known hosts.

Takes a comment argument that may be NULL.  A NULL comment indicates
there is no comment and the entry will end directly after the key
when written out to a file.  An empty string "" comment will indicate an
empty comment which will cause a single space to be written after the key.

The 'type' argument specifies on what format the given host and keys are:

plain  - ascii "hostname.domain.tld"
sha1   - SHA1(<salt> <host>) base64-encoded!
custom - another hash

If 'sha1' is selected as type, the salt must be provided to the salt
argument. This too base64 encoded.

The SHA-1 hash is what OpenSSH can be told to use in known_hosts files.
If a custom type is used, salt is ignored and you must provide the host
pre-hashed when checking for it in the libssh2_knownhost_check() function.

The keylen parameter may be omitted (zero) if the key is provided as a
NULL-terminated base64-encoded string.

libssh2_knownhost_addc

Add a host and its associated key to the collection of known hosts.

Takes a comment argument that may be NULL.  A NULL comment indicates
there is no comment and the entry will end directly after the key
when written out to a file.  An empty string "" comment will indicate an
empty comment which will cause a single space to be written after the key.

The 'type' argument specifies on what format the given host and keys are:

plain  - ascii "hostname.domain.tld"
sha1   - SHA1(<salt> <host>) base64-encoded!
custom - another hash

If 'sha1' is selected as type, the salt must be provided to the salt
argument. This too base64 encoded.

The SHA-1 hash is what OpenSSH can be told to use in known_hosts files.  If
a custom type is used, salt is ignored and you must provide the host
pre-hashed when checking for it in the libssh2_knownhost_check() function.

The keylen parameter may be omitted (zero) if the key is provided as a
NULL-terminated base64-encoded string.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_addc(hosts := input_hosts; host := input_host; salt := input_salt; key := input_key; keylen := input_keylen; comment := input_comment; commentlen := input_commentlen; typemask := input_typemask; store := input_store)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L294) · [libssh2.h:1164](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1164) · [libssh2.h:1192](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1192)


<a id="method-capi_7dabfdfc1ca7606c"></a>
## `libssh2_knownhost_check`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `keylen` | `size_t` | Parameter of the source C declaration. |
| `typemask` | `int` | Parameter of the source C declaration. |
| `knownhost` | `struct libssh2_knownhost * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_check ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )
```

libssh2_knownhost_check()

Check a host and its associated key against the collection of known hosts.

The type is the type/format of the given host name.

plain  - ascii "hostname.domain.tld"
custom - prehashed base64 encoded. Note that this cannot use any salts.

'knownhost' may be set to NULL if you don't care about that info.

libssh2_knownhost_check

Check a host and its associated key against the collection of known hosts.

The typemask is the type/format of the given host name and key

plain  - ascii "hostname.domain.tld"
sha1   - NOT SUPPORTED AS INPUT
custom - prehashed base64 encoded. Note that this cannot use any salts.

**Result:** LIBSSH2_KNOWNHOST_CHECK_* values, see below

LIBSSH2_KNOWNHOST_CHECK_FAILURE
LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
LIBSSH2_KNOWNHOST_CHECK_MATCH
LIBSSH2_KNOWNHOST_CHECK_MISMATCH

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_check(hosts := input_hosts; host := input_host; key := input_key; keylen := input_keylen; typemask := input_typemask; knownhost := input_knownhost)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:499](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L499) · [libssh2.h:1199](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1199) · [libssh2.h:1224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1224)


<a id="method-capi_4bf9e2b984771692"></a>
## `libssh2_knownhost_checkp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `host` | `const char *` | Parameter of the source C declaration. |
| `port` | `int` | Parameter of the source C declaration. |
| `key` | `const char *` | Parameter of the source C declaration. |
| `keylen` | `size_t` | Parameter of the source C declaration. |
| `typemask` | `int` | Parameter of the source C declaration. |
| `knownhost` | `struct libssh2_knownhost * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_checkp ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , int port , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )
```

this function is identital to the above one, but also takes a port argument that allows libssh2 to do a better check

libssh2_knownhost_checkp

Check a host+port and its associated key against the collection of known
hosts.

Note that if 'port' is specified as greater than zero, the check function
will be able to check for a dedicated key for this particular host+port
combo, and if 'port' is negative it only checks for the generic host key.

The typemask is the type/format of the given host name and key

plain  - ascii "hostname.domain.tld"
sha1   - NOT SUPPORTED AS INPUT
custom - prehashed base64 encoded. Note that this cannot use any salts.

**Result:** LIBSSH2_KNOWNHOST_CHECK_FAILURE
LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
LIBSSH2_KNOWNHOST_CHECK_MATCH
LIBSSH2_KNOWNHOST_CHECK_MISMATCH

**Upstream usage excerpt:**

```c
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
if(fingerprint) {
    struct libssh2_knownhost *host;
    int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                         fingerprint, len,
                                         LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                         LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                         &host);

    fprintf(stderr, "Host check: %d, key: %s\n", check,
            (check <= LIBSSH2_KNOWNHOST_CHECK_MISMATCH) ?
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_checkp(hosts := input_hosts; host := input_host; port := input_port; key := input_key; keylen := input_keylen; typemask := input_typemask; knownhost := input_knownhost)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:527](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L527) · [libssh2.h:1229](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1229) · [libssh2.h:1232](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1232) · [ssh2_exec.c:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L178)


<a id="method-capi_2bfbf83ba1fdf475"></a>
## `libssh2_knownhost_del`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `entry` | `struct libssh2_knownhost *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_del ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * entry )
```

libssh2_knownhost_del()

Remove a host from the collection of known hosts. The 'entry' struct is
retrieved by a call to libssh2_knownhost_check().

libssh2_knownhost_del

Remove a host from the collection of known hosts.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_del(hosts := input_hosts; entry := input_entry)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:562](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L562) · [libssh2.h:1238](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1238) · [libssh2.h:1246](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1246)


<a id="method-capi_16a9392296e547b5"></a>
## `libssh2_knownhost_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_knownhost_free ( LIBSSH2_KNOWNHOSTS * hosts )
```

libssh2_knownhost_free()

Free an entire collection of known hosts.

libssh2_knownhost_free

Free an entire collection of known hosts.

**Native result:** `void`.

**Upstream usage excerpt:**

```c
}
else {
    /* eeek, do cleanup here */
    return 3;
}
libssh2_knownhost_free(nh);

if(strlen(password) != 0) {
    /* We could authenticate via password */
    while((rc = libssh2_userauth_password(session, username, password)) ==
          LIBSSH2_ERROR_EAGAIN);
    if(rc) {
        fprintf(stderr, "Authentication by password failed.\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_free(hosts := input_hosts)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:595](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L595) · [libssh2.h:1249](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1249) · [libssh2.h:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1256) · [ssh2_exec.c:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L197)


<a id="method-capi_df235e6d19d02f1c"></a>
## `libssh2_knownhost_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `store` | `struct libssh2_knownhost * *` | Parameter of the source C declaration. |
| `prev` | `struct libssh2_knownhost *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_get ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * * store , struct libssh2_knownhost * prev )
```

libssh2_knownhost_get()

Traverse the internal list of known hosts. Pass NULL to 'prev' to get
the first one. Or pass a pointer to the previously returned one to get the
next.

libssh2_knownhost_get

Traverse the internal list of known hosts. Pass NULL to 'prev' to get
the first one.

**Result:** 0 if a fine host was stored in 'store'
1 if end of hosts
[negative] on errors

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_get(hosts := input_hosts; store := input_store; prev := input_prev)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:1245](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1245) · [libssh2.h:1319](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1319) · [libssh2.h:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1332)


<a id="method-capi_6c838e22d303555a"></a>
## `libssh2_knownhost_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_KNOWNHOSTS * libssh2_knownhost_init ( LIBSSH2_SESSION * session )
```

libssh2_knownhost_init()

Init a collection of known hosts. Returns the pointer to a collection.

libssh2_knownhost_init

Init a collection of known hosts. Returns the pointer to a collection.

**Native result:** `LIBSSH2_KNOWNHOSTS *`.

**Upstream usage excerpt:**

```c
if(rc) {
    fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
    goto shutdown;
}

nh = libssh2_knownhost_init(session);
if(!nh) {
    /* eeek, do cleanup here */
    return 2;
}

/* read all hosts from here */
libssh2_knownhost_readfile(nh, "known_hosts",
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_init(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L87) · [libssh2.h:1103](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1103) · [libssh2.h:1110](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1110) · [ssh2_exec.c:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L161)


<a id="method-capi_fb03d0be8dc139a2"></a>
## `libssh2_knownhost_readfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_readfile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

libssh2_knownhost_readfile()

Add hosts+key pairs from a given file.

Returns a negative value for error or number of successfully added hosts.

This implementation currently only knows one 'type' (openssh), all others
are reserved for future use.

libssh2_knownhost_readfile

Read hosts+key pairs from a given file.

Returns a negative value for error or number of successfully added hosts.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
    /* eeek, do cleanup here */
    return 2;
}

/* read all hosts from here */
libssh2_knownhost_readfile(nh, "known_hosts",
                           LIBSSH2_KNOWNHOST_FILE_OPENSSH);

/* store all known hosts to here */
libssh2_knownhost_writefile(nh, "dumpfile",
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_readfile(hosts := input_hosts; filename := input_filename; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:950](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L950) · [libssh2.h:1270](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1270) · [libssh2.h:1284](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1284) · [ssh2_exec.c:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L168)


<a id="method-capi_3d2af56b34609659"></a>
## `libssh2_knownhost_readline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `line` | `const char *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_readline ( LIBSSH2_KNOWNHOSTS * hosts , const char * line , size_t len , int type )
```

libssh2_knownhost_readline()

Pass in a line of a file of 'type'. It makes libssh2 read this line.

LIBSSH2_KNOWNHOST_FILE_OPENSSH is the only supported type.

libssh2_knownhost_readline

Pass in a line of a file of 'type'.

LIBSSH2_KNOWNHOST_FILE_OPENSSH is the only supported type.

OpenSSH line format:

<host> <key>

Where the two parts can be created like:

<host> can be either
<name> or <hash>

<name> consists of
[name] optionally followed by [,name] one or more times

<hash> consists of
|1|<salt>|hash

<key> can be one of:
[RSA bits] [e] [n as a decimal number]
'ssh-dss' [base64-encoded-key]
'ssh-rsa' [base64-encoded-key]

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_readline(hosts := input_hosts; line := input_line; len := input_len; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:850](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L850) · [libssh2.h:1258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1258) · [libssh2.h:1267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1267)


<a id="method-capi_2c138bfd0cd9a675"></a>
## `libssh2_knownhost_writefile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_writefile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

libssh2_knownhost_writefile()

Write hosts+key pairs to a given file.

This implementation currently only knows one 'type' (openssh), all others
are reserved for future use.

libssh2_knownhost_writefile

Write hosts+key pairs to the given file.

**Native result:** `int`.

**Upstream usage excerpt:**

```c
/* read all hosts from here */
libssh2_knownhost_readfile(nh, "known_hosts",
                           LIBSSH2_KNOWNHOST_FILE_OPENSSH);

/* store all known hosts to here */
libssh2_knownhost_writefile(nh, "dumpfile",
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
if(fingerprint) {
    struct libssh2_knownhost *host;
    int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                         fingerprint, len,
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_writefile(hosts := input_hosts; filename := input_filename; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [knownhost.c:1194](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/knownhost.c#L1194) · [libssh2.h:1306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1306) · [libssh2.h:1316](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1316) · [ssh2_exec.c:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L172)


<a id="method-capi_959f615e4685c70b"></a>
## `libssh2_knownhost_writeline`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hosts` | `LIBSSH2_KNOWNHOSTS *` | Parameter of the source C declaration. |
| `known` | `struct libssh2_knownhost *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `buflen` | `size_t` | Parameter of the source C declaration. |
| `outlen` | `size_t *` | Parameter of the source C declaration. |
| `type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_knownhost_writeline ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * known , char * buffer , size_t buflen , size_t * outlen , int type )
```

libssh2_knownhost_writeline()

Ask libssh2 to convert a known host to an output line for storage.

Note that this function returns LIBSSH2_ERROR_BUFFER_TOO_SMALL if the given
output buffer is too small to hold the desired output.

This implementation currently only knows one 'type' (openssh), all others
are reserved for future use.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\knownhost_writeline(hosts := input_hosts; known := input_known; buffer := input_buffer; buflen := input_buflen; outlen := input_outlen; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:1287](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1287) · [libssh2.h:1300](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1300)


<a id="method-capi_11a50de4e7a9fece"></a>
## `libssh2_poll`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `fds` | `LIBSSH2_POLLFD *` | Parameter of the source C declaration. |
| `nfds` | `unsigned int` | Parameter of the source C declaration. |
| `timeout` | `long` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_poll ( LIBSSH2_POLLFD * fds , unsigned int nfds , long timeout )
```

libssh2_poll

Poll sockets, channels, and listeners for activity

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\poll(fds := input_fds; nfds := input_nfds; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1590](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1590) · [libssh2.h:820](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L820)


<a id="method-capi_ced40319b1b973c0"></a>
## `libssh2_poll_channel_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `channel` | `LIBSSH2_CHANNEL *` | Parameter of the source C declaration. |
| `extended` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_poll_channel_read ( LIBSSH2_CHANNEL * channel , int extended )
```

libssh2_poll_channel_read

Returns 0 if no data is waiting on channel,
non-0 if data is available

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\poll_channel_read(channel := input_channel; extended := input_extended)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1525](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1525) · [libssh2.h:948](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L948)


<a id="method-capi_c8fc0a4d736106dd"></a>
## `libssh2_publickey_add_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Parameter of the source C declaration. |
| `name` | `const unsigned char *` | Parameter of the source C declaration. |
| `name_len` | `unsigned long` | Parameter of the source C declaration. |
| `blob` | `const unsigned char *` | Parameter of the source C declaration. |
| `blob_len` | `unsigned long` | Parameter of the source C declaration. |
| `overwrite` | `char` | Parameter of the source C declaration. |
| `num_attrs` | `unsigned long` | Parameter of the source C declaration. |
| `attrs` | `const libssh2_publickey_attribute [ ]` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_publickey_add_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len , char overwrite , unsigned long num_attrs , const libssh2_publickey_attribute attrs [ ] )
```

libssh2_publickey_add_ex

Add a new public key entry

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\publickey_add_ex(pkey := input_pkey; name := input_name; name_len := input_name_len; blob := input_blob; blob_len := input_blob_len; overwrite := input_overwrite; num_attrs := input_num_attrs; attrs := input_attrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [publickey.c:583](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L583) · [libssh2_publickey.h:90](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L90)


<a id="method-capi_46bcbc15085bfab4"></a>
## `libssh2_publickey_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_PUBLICKEY * libssh2_publickey_init ( LIBSSH2_SESSION * session )
```

Publickey Subsystem

libssh2_publickey_init

Startup the publickey subsystem

**Native result:** `LIBSSH2_PUBLICKEY *`.

**Call shape:**

```lm2
net\ssh\libssh2\publickey_init(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [publickey.c:566](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L566) · [libssh2_publickey.h:85](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L85) · [libssh2_publickey.h:87](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L87)


<a id="method-capi_b5dba35622047202"></a>
## `libssh2_publickey_list_fetch`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Parameter of the source C declaration. |
| `num_keys` | `unsigned long *` | Parameter of the source C declaration. |
| `pkey_list` | `libssh2_publickey_list * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_publickey_list_fetch ( LIBSSH2_PUBLICKEY * pkey , unsigned long * num_keys , libssh2_publickey_list * * pkey_list )
```

libssh2_publickey_list_fetch Fetch a list of supported public key from a server

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\publickey_list_fetch(pkey := input_pkey; num_keys := input_num_keys; pkey_list := input_pkey_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [publickey.c:818](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L818) · [libssh2_publickey.h:115](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L115)


<a id="method-capi_12c83ff6bd789d63"></a>
## `libssh2_publickey_list_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Parameter of the source C declaration. |
| `pkey_list` | `libssh2_publickey_list *` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_publickey_list_free ( LIBSSH2_PUBLICKEY * pkey , libssh2_publickey_list * pkey_list )
```

libssh2_publickey_list_free Free a previously fetched list of public keys

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\publickey_list_free(pkey := input_pkey; pkey_list := input_pkey_list)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [publickey.c:1218](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1218) · [libssh2_publickey.h:119](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L119)


<a id="method-capi_787cf16e0a8d3973"></a>
## `libssh2_publickey_remove_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Parameter of the source C declaration. |
| `name` | `const unsigned char *` | Parameter of the source C declaration. |
| `name_len` | `unsigned long` | Parameter of the source C declaration. |
| `blob` | `const unsigned char *` | Parameter of the source C declaration. |
| `blob_len` | `unsigned long` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_publickey_remove_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len )
```

libssh2_publickey_remove_ex Remove an existing publickey so that authentication can no longer be performed using it

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\publickey_remove_ex(pkey := input_pkey; name := input_name; name_len := input_name_len; blob := input_blob; blob_len := input_blob_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [publickey.c:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L732) · [libssh2_publickey.h:104](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L104)


<a id="method-capi_4a312f4dbe0b3300"></a>
## `libssh2_publickey_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `pkey` | `LIBSSH2_PUBLICKEY *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_publickey_shutdown ( LIBSSH2_PUBLICKEY * pkey )
```

libssh2_publickey_shutdown Shutdown the publickey subsystem

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\publickey_shutdown(pkey := input_pkey)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [publickey.c:1244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/publickey.c#L1244) · [libssh2_publickey.h:122](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_publickey.h#L122)


<a id="method-capi_f28f18025ebd8d5b"></a>
## `libssh2_scp_recv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `sb` | `struct stat *` | Parameter of the source C declaration. |

```c
LIBSSH2_DEPRECATED ( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv ( LIBSSH2_SESSION * session , const char * path , struct stat * sb )
```

libssh2_scp_recv

DEPRECATED

Open a channel and request a remote file via SCP.  This receives files
larger than 2 GB, but is unable to report the proper size on platforms
where the st_size member of struct stat is limited to 2 GB (e.g. windows).

**Native result:** `( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_CHANNEL *`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [scp.c:796](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L796) · [libssh2.h:1051](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1051)


<a id="method-capi_10b582d6f0c5d488"></a>
## `libssh2_scp_recv2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `sb` | `libssh2_struct_stat *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv2 ( LIBSSH2_SESSION * session , const char * path , libssh2_struct_stat * sb )
```

Use libssh2_scp_recv2() for large (> 2GB) file support on windows

libssh2_scp_recv2

Open a channel and request a remote file via SCP.  This supports files > 2GB
on platforms that support it.

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\scp_recv2(session := input_session; path := input_path; sb := input_sb)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [scp.c:834](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L834) · [libssh2.h:1055](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1055) · [libssh2.h:1056](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1056)


<a id="method-capi_f7c5ff43bfaa6a6e"></a>
## `libssh2_scp_send64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `size` | `libssh2_int64_t` | Parameter of the source C declaration. |
| `mtime` | `time_t` | Parameter of the source C declaration. |
| `atime` | `time_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send64 ( LIBSSH2_SESSION * session , const char * path , int mode , libssh2_int64_t size , time_t mtime , time_t atime )
```

libssh2_scp_send64

Send a file using SCP

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\scp_send64(session := input_session; path := input_path; mode := input_mode; size := input_size; mtime := input_mtime; atime := input_atime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [scp.c:1172](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1172) · [libssh2.h:1064](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1064)


<a id="method-capi_bdd56adb547cf008"></a>
## `libssh2_scp_send_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `mode` | `int` | Parameter of the source C declaration. |
| `size` | `size_t` | Parameter of the source C declaration. |
| `mtime` | `long` | Parameter of the source C declaration. |
| `atime` | `long` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send_ex ( LIBSSH2_SESSION * session , const char * path , int mode , size_t size , long mtime , long atime )
```

libssh2_scp_send_ex

Send a file using SCP. Old API.

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\scp_send_ex(session := input_session; path := input_path; mode := input_mode; size := input_size; mtime := input_mtime; atime := input_atime)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [scp.c:1156](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/scp.c#L1156) · [libssh2.h:1059](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1059)


<a id="method-capi_47aa38ff0fa10c0f"></a>
## `libssh2_session_abstract`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API void * * libssh2_session_abstract ( LIBSSH2_SESSION * session )
```

libssh2_session_abstract Retrieve a pointer to the abstract property

**Native result:** `void * *`.

**Call shape:**

```lm2
net\ssh\libssh2\session_abstract(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1323](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1323) · [libssh2.h:651](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L651)


<a id="method-capi_6e6338cbe1ee54d4"></a>
## `libssh2_session_banner_get`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API const char * libssh2_session_banner_get ( LIBSSH2_SESSION * session )
```

libssh2_session_banner_get Get the remote banner (server ID string)

**Native result:** `const char *`.

**Call shape:**

```lm2
net\ssh\libssh2\session_banner_get(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1943](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1943) · [libssh2.h:706](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L706)


<a id="method-capi_d49326b6895bfa61"></a>
## `libssh2_session_banner_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `banner` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

libssh2_session_banner_set Set the local banner to use in the server handshake.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_banner_set(session := input_session; banner := input_banner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:386](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L386) · [libssh2.h:662](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L662)


<a id="method-capi_155648a6f97585a5"></a>
## `libssh2_session_block_directions`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_block_directions ( LIBSSH2_SESSION * session )
```

libssh2_session_block_directions

Get blocked direction when a function returns LIBSSH2_ERROR_EAGAIN
Returns LIBSSH2_SOCKET_BLOCK_INBOUND if recv() blocked
or LIBSSH2_SOCKET_BLOCK_OUTBOUND if send() blocked

**Native result:** `int`.

**Upstream usage excerpt:**

```c
#if defined(__GNUC__)
#pragma GCC diagnostic pop
#endif

    /* now make sure we wait in the correct direction */
    dir = libssh2_session_block_directions(session);

    if(dir & LIBSSH2_SESSION_BLOCK_INBOUND)
        readfd = &fd;

    if(dir & LIBSSH2_SESSION_BLOCK_OUTBOUND)
        writefd = &fd;

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_block_directions(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1930](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1930) · [libssh2.h:702](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L702) · [sftp_nonblock.c:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L78)


<a id="method-capi_d434939f4decbffd"></a>
## `libssh2_session_callback_set`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `cbtype` | `int` | Parameter of the source C declaration. |
| `callback` | `void *` | Parameter of the source C declaration. |

```c
LIBSSH2_DEPRECATED ( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) LIBSSH2_API void * libssh2_session_callback_set ( LIBSSH2_SESSION * session , int cbtype , void * callback )
```

'type cast': from function pointer to data pointer

**Native result:** `( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) void *`.

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [session.c:569](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L569) · [libssh2.h:660](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L660)


<a id="method-capi_41d2708655d39350"></a>
## `libssh2_session_callback_set2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `cbtype` | `int` | Parameter of the source C declaration. |
| `callback` | `libssh2_cb_generic *` | Parameter of the source C declaration. |

```c
LIBSSH2_API libssh2_cb_generic * libssh2_session_callback_set2 ( LIBSSH2_SESSION * session , int cbtype , libssh2_cb_generic * callback )
```

libssh2_session_callback_set2

Set (or reset) a callback function
Returns the prior address

**Native result:** `libssh2_cb_generic *`.

**Call shape:**

```lm2
net\ssh\libssh2\session_callback_set2(session := input_session; cbtype := input_cbtype; callback := input_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:485](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L485) · [libssh2.h:656](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L656)


<a id="method-capi_b2a6c5a7294a0702"></a>
## `libssh2_session_disconnect_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `reason` | `int` | Parameter of the source C declaration. |
| `description` | `const char *` | Parameter of the source C declaration. |
| `lang` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_disconnect_ex ( LIBSSH2_SESSION * session , int reason , const char * description , const char * lang )
```

libssh2_session_disconnect_ex

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_disconnect_ex(session := input_session; reason := input_reason; description := input_description; lang := input_lang)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1240](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1240) · [libssh2.h:674](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L674)


<a id="method-capi_b1ea56fab3b87cda"></a>
## `libssh2_session_flag`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `flag` | `int` | Parameter of the source C declaration. |
| `value` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_flag ( LIBSSH2_SESSION * session , int flag , int value )
```

libssh2_session_flag

Set/Get session flags

Return error code.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_flag(session := input_session; flag := input_flag; value := input_value)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1414](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1414) · [libssh2.h:704](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L704)


<a id="method-capi_b648ae195fcbd073"></a>
## `libssh2_session_free`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_free ( LIBSSH2_SESSION * session )
```

libssh2_session_free

Frees the memory allocated to the session
Also closes and frees any channels attached to this session

**Native result:** `int`.

**Upstream usage excerpt:**

```c

shutdown:

    if(session) {
        libssh2_session_disconnect(session, "Normal Shutdown");
        libssh2_session_free(session);
    }

    if(sock != LIBSSH2_INVALID_SOCKET) {
        shutdown(sock, 2);
        LIBSSH2_SOCKET_CLOSE(sock);
    }

```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_free(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1169](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1169) · [libssh2.h:682](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L682) · [sftp.c:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L292)


<a id="method-capi_a6a231b558cfc21e"></a>
## `libssh2_session_get_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_get_blocking ( LIBSSH2_SESSION * session )
```

libssh2_session_get_blocking

Returns a session's blocking mode on or off

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_get_blocking(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1469](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1469) · [libssh2.h:990](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L990)


<a id="method-capi_4b844768fb82112d"></a>
## `libssh2_session_get_read_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API long libssh2_session_get_read_timeout ( LIBSSH2_SESSION * session )
```

libssh2_session_get_read_timeout

Returns a session's timeout. Default is 60 seconds.

**Native result:** `long`.

**Call shape:**

```lm2
net\ssh\libssh2\session_get_read_timeout(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1515](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1515) · [libssh2.h:1001](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1001)


<a id="method-capi_9804452fd85ac2ba"></a>
## `libssh2_session_get_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API long libssh2_session_get_timeout ( LIBSSH2_SESSION * session )
```

libssh2_session_get_timeout

Returns a session's timeout, or 0 if disabled

**Native result:** `long`.

**Call shape:**

```lm2
net\ssh\libssh2\session_get_timeout(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1491) · [libssh2.h:997](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L997)


<a id="method-capi_0f77e79cdd32c328"></a>
## `libssh2_session_handshake`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `sock` | `libssh2_socket_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_handshake ( LIBSSH2_SESSION * session , libssh2_socket_t sock )
```

libssh2_session_handshake

**Result:** 0 on success, or non-zero on failure

**Upstream usage excerpt:**

```c
libssh2_session_set_blocking(session, 1);

/* ... start it up. This will trade welcome banners, exchange keys,
 * and setup crypto, compression, and MAC layers
 */
rc = libssh2_session_handshake(session, sock);
if(rc) {
    fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
    goto shutdown;
}

/* At this point we have not yet authenticated.  The first thing to do
 * is check the hostkey's fingerprint against our known hosts Your app
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_handshake(session := input_session; sock := input_sock)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:865](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L865) · [libssh2.h:672](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L672) · [sftp.c:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L167)


<a id="method-capi_1ca62bf4663872fe"></a>
## `libssh2_session_hostkey`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `len` | `size_t *` | Parameter of the source C declaration. |
| `type` | `int *` | Parameter of the source C declaration. |

```c
LIBSSH2_API const char * libssh2_session_hostkey ( LIBSSH2_SESSION * session , size_t * len , int * type )
```

libssh2_session_hostkey

Returns the server key and length.

**Native result:** `const char *`.

**Upstream usage excerpt:**

```c

/* store all known hosts to here */
libssh2_knownhost_writefile(nh, "dumpfile",
                            LIBSSH2_KNOWNHOST_FILE_OPENSSH);

fingerprint = libssh2_session_hostkey(session, &len, &type);
if(fingerprint) {
    struct libssh2_knownhost *host;
    int check = libssh2_knownhost_checkp(nh, hostname, 22,
                                         fingerprint, len,
                                         LIBSSH2_KNOWNHOST_TYPE_PLAIN|
                                         LIBSSH2_KNOWNHOST_KEYENC_RAW,
                                         &host);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_hostkey(session := input_session; len := input_len; type := input_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [hostkey.c:1472](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/hostkey.c#L1472) · [libssh2.h:687](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L687) · [ssh2_exec.c:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L175)


<a id="method-capi_1db83bfcf9a7d16e"></a>
## `libssh2_session_init_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `abstract` | `LIBSSH2_ALLOC_FUNC ( ( * ) )` | Parameter of the source C declaration. |
| `my_free` | `LIBSSH2_FREE_FUNC ( ( * ) )` | Parameter of the source C declaration. |
| `my_realloc` | `LIBSSH2_REALLOC_FUNC ( ( * ) )` | Parameter of the source C declaration. |
| `abstract` | `void *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_SESSION * libssh2_session_init_ex ( LIBSSH2_ALLOC_FUNC ( ( * my_alloc ) ) , LIBSSH2_FREE_FUNC ( ( * my_free ) ) , LIBSSH2_REALLOC_FUNC ( ( * my_realloc ) ) , void * abstract )
```

Session API

libssh2_session_init_ex

Allocate and initialize a libssh2 session structure. Allows for malloc
callbacks in case the calling program has its own memory manager It's
allowable (but unadvisable) to define some but not all of the malloc
callbacks An additional pointer value may be optionally passed to be sent
to the callbacks (so they know who's asking)

**Native result:** `LIBSSH2_SESSION *`.

**Call form:** argument my_alloc: compound C declarator needs source resolution; argument my_free: compound C declarator needs source resolution; argument my_realloc: compound C declarator needs source resolution

Source: [session.c:432](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L432) · [libssh2.h:644](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L644) · [libssh2.h:646](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L646)


<a id="method-capi_3ec512da8f82916d"></a>
## `libssh2_session_last_errno`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_last_errno ( LIBSSH2_SESSION * session )
```

libssh2_session_last_errno

Returns error code

**Native result:** `int`.

**Upstream usage excerpt:**

```c
fprintf(stderr, "libssh2_sftp_init().\n");
do {
    sftp_session = libssh2_sftp_init(session);

    if(!sftp_session) {
        if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
            fprintf(stderr, "non-blocking init\n");
            waitsocket(sock, session); /* now we wait */
        }
        else {
            fprintf(stderr, "Unable to init SFTP session\n");
            goto shutdown;
        }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_last_errno(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1387) · [libssh2.h:698](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L698) · [sftp_nonblock.c:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L225)


<a id="method-capi_0ce0e800cd9a0091"></a>
## `libssh2_session_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `errmsg` | `char * *` | Parameter of the source C declaration. |
| `errmsg_len` | `int *` | Parameter of the source C declaration. |
| `want_buf` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_last_error ( LIBSSH2_SESSION * session , char * * errmsg , int * errmsg_len , int want_buf )
```

libssh2_session_last_error

Returns error code and populates an error string into errmsg If want_buf is
non-zero then the string placed into errmsg must be freed by the calling
program. Otherwise it is assumed to be owned by libssh2

**Native result:** `int`.

**Upstream usage excerpt:**

```c

/* Exec non-blocking on the remote host */
do {
    channel = libssh2_channel_open_session(session);
    if(channel ||
       libssh2_session_last_error(session, NULL, NULL, 0) !=
       LIBSSH2_ERROR_EAGAIN)
        break;
    waitsocket(sock, session);
} while(1);
if(!channel) {
    fprintf(stderr, "Error\n");
    exit(1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_last_error(session := input_session; errmsg := input_errmsg; errmsg_len := input_errmsg_len; want_buf := input_want_buf)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1332](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1332) · [libssh2.h:695](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L695) · [ssh2_exec.c:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/ssh2_exec.c#L228)


<a id="method-capi_719b0229e833d928"></a>
## `libssh2_session_method_pref`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `method_type` | `int` | Parameter of the source C declaration. |
| `prefs` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_method_pref ( LIBSSH2_SESSION * session , int method_type , const char * prefs )
```

libssh2_session_method_pref Set preferred method

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_method_pref(session := input_session; method_type := input_method_type; prefs := input_prefs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kex.c:4188](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4188) · [libssh2.h:690](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L690)


<a id="method-capi_acda8a99e838a70d"></a>
## `libssh2_session_methods`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `method_type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API const char * libssh2_session_methods ( LIBSSH2_SESSION * session , int method_type )
```

libssh2_session_methods

Return the currently active methods for method_type

NOTE: Currently lang_cs and lang_sc are ALWAYS set to empty string
regardless of actual negotiation Strings should NOT be freed

**Native result:** `const char *`.

**Call shape:**

```lm2
net\ssh\libssh2\session_methods(session := input_session; method_type := input_method_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1256](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1256) · [libssh2.h:693](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L693)


<a id="method-capi_dec40dc1cf20fe86"></a>
## `libssh2_session_set_blocking`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `blocking` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_session_set_blocking ( LIBSSH2_SESSION * session , int blocking )
```

libssh2_session_set_blocking

Set a channel's blocking mode on or off, similar to a socket's
fcntl(fd, F_SETFL, O_NONBLOCK); type command

**Native result:** `void`.

**Upstream usage excerpt:**

```c
    fprintf(stderr, "Could not initialize SSH session.\n");
    goto shutdown;
}

/* Since we have set non-blocking, tell libssh2 we are blocking */
libssh2_session_set_blocking(session, 1);

/* ... start it up. This will trade welcome banners, exchange keys,
 * and setup crypto, compression, and MAC layers
 */
rc = libssh2_session_handshake(session, sock);
if(rc) {
    fprintf(stderr, "Failure establishing SSH session: %d\n", rc);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\session_set_blocking(session := input_session; blocking := input_blocking)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1458](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1458) · [libssh2.h:988](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L988) · [sftp.c:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L162)


<a id="method-capi_08db38349e9ff476"></a>
## `libssh2_session_set_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `errcode` | `int` | Parameter of the source C declaration. |
| `errmsg` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_set_last_error ( LIBSSH2_SESSION * session , int errcode , const char * errmsg )
```

libssh2_session_set_last_error

Sets the internal error code for the session.

This function is available specifically to be used by high level
language wrappers (i.e. Python or Perl) that may extend the library
features while still relying on its error reporting mechanism.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_set_last_error(session := input_session; errcode := input_errcode; errmsg := input_errmsg)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1397](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1397) · [libssh2.h:699](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L699)


<a id="method-capi_206ddc39c1b4d003"></a>
## `libssh2_session_set_read_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `timeout` | `long` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_session_set_read_timeout ( LIBSSH2_SESSION * session , long timeout )
```

libssh2_session_set_read_timeout

Set a session's timeout (in sec) when reading packets,
or 0 to use default of 60 seconds.

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\session_set_read_timeout(session := input_session; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1501](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1501) · [libssh2.h:999](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L999)


<a id="method-capi_3c73ef10426fa31a"></a>
## `libssh2_session_set_timeout`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `timeout` | `long` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_session_set_timeout ( LIBSSH2_SESSION * session , long timeout )
```

libssh2_session_set_timeout

Set a session's timeout (in msec) for blocking mode,
or 0 to disable timeouts.

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\session_set_timeout(session := input_session; timeout := input_timeout)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [session.c:1480](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L1480) · [libssh2.h:995](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L995)


<a id="method-capi_2e7e2cc2bee2615a"></a>
## `libssh2_session_startup`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `sock` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_DEPRECATED ( 1.2 . 8 , "Use libssh2_session_handshake()" ) LIBSSH2_API int libssh2_session_startup ( LIBSSH2_SESSION * session , int sock )
```

libssh2_session_startup

DEPRECATED. Use libssh2_session_handshake() instead! This function is not
portable enough.

**Result:** 0 on success, or non-zero on failure

**Call form:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

Source: [session.c:884](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/session.c#L884) · [libssh2.h:670](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L670)


<a id="method-capi_cfa87105ea531c6e"></a>
## `libssh2_session_supported_algs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `method_type` | `int` | Parameter of the source C declaration. |
| `algs` | `const char * * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_session_supported_algs ( LIBSSH2_SESSION * session , int method_type , const char * * * algs )
```

libssh2_session_supported_algs()

Fills algs with a list of supported acryptographic algorithms. Returns a
non-negative number (number of supported algorithms) on success or a
negative number (an error code) on failure.

NOTE: on success, algs must be deallocated (by calling libssh2_free) when
not needed anymore

libssh2_session_supported_algs
returns a number of returned algorithms (a positive number) on success,
a negative number on failure

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\session_supported_algs(session := input_session; method_type := input_method_type; algs := input_algs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [kex.c:4325](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/kex.c#L4325) · [libssh2.h:630](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L630) · [libssh2.h:640](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L640)


<a id="method-capi_e16496f5ee64722b"></a>
## `libssh2_sftp_close_handle`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_close_handle ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_close_handle

Close a file or directory handle
Also frees handle resource and unlinks it from the SFTP structure

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_close_handle(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2760](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2760) · [libssh2_sftp.h:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L271)


<a id="method-capi_bcd4fd3e5b3d0d83"></a>
## `libssh2_sftp_fstat_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Parameter of the source C declaration. |
| `setstat` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_fstat_ex ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_ATTRIBUTES * attrs , int setstat )
```

libssh2_sftp_fstat_ex Get or Set stat on a file

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_fstat_ex(handle := input_handle; attrs := input_attrs; setstat := input_setstat)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2523](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2523) · [libssh2_sftp.h:283](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L283)


<a id="method-capi_4271df1d8bf7937a"></a>
## `libssh2_sftp_fstatvfs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `st` | `LIBSSH2_SFTP_STATVFS *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_fstatvfs ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_STATVFS * st )
```

libssh2_sftp_fstatvfs Get filesystem space and inode utilization (requires fstatvfs@openssh.com support on the server)

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_fstatvfs(handle := input_handle; st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3272](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3272) · [libssh2_sftp.h:321](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L321)


<a id="method-capi_e5b955b2b6204c5a"></a>
## `libssh2_sftp_fsync`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_fsync ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_fsync Commit data on the handle to disk.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_fsync(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2399](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2399) · [libssh2_sftp.h:269](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L269)


<a id="method-capi_1f9eb3e647267e4f"></a>
## `libssh2_sftp_get_channel`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_sftp_get_channel ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_get_channel Return the channel of sftp, then caller can control the channel's behavior.

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_get_channel(sftp := input_sftp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3964](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3964) · [libssh2_sftp.h:226](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L226)


<a id="method-capi_dcb0478dd26d6763"></a>
## `libssh2_sftp_init`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_SFTP * libssh2_sftp_init ( LIBSSH2_SESSION * session )
```

SFTP API

libssh2_sftp_init
Startup an SFTP session

**Native result:** `LIBSSH2_SFTP *`.

**Upstream usage excerpt:**

```c
        goto shutdown;
    }
}

fprintf(stderr, "libssh2_sftp_init().\n");
sftp_session = libssh2_sftp_init(session);

if(!sftp_session) {
    fprintf(stderr, "Unable to init SFTP session\n");
    goto shutdown;
}

fprintf(stderr, "libssh2_sftp_open().\n");
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_init(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:1031](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1031) · [libssh2_sftp.h:222](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L222) · [libssh2_sftp.h:223](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L223) · [sftp.c:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L252)


<a id="method-capi_2179e8f3ca5e952b"></a>
## `libssh2_sftp_last_error`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |

```c
LIBSSH2_API unsigned long libssh2_sftp_last_error ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_last_error Returns the last error code reported by SFTP

**Native result:** `unsigned long`.

**Upstream usage excerpt:**

```c
/* Request a file via SFTP */
sftp_handle = libssh2_sftp_open(sftp_session, sftppath,
                                LIBSSH2_FXF_READ, 0);
if(!sftp_handle) {
    fprintf(stderr, "Unable to open file with SFTP: %ld\n",
            libssh2_sftp_last_error(sftp_session));
    goto shutdown;
}

fprintf(stderr, "libssh2_sftp_open() is done, now receive data.\n");
do {
    char mem[1024];
    ssize_t nread;
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_last_error(sftp := input_sftp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3952](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3952) · [libssh2_sftp.h:225](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L225) · [sftp.c:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L265)


<a id="method-capi_4b193c5b48d3f857"></a>
## `libssh2_sftp_mkdir_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `path_len` | `unsigned int` | Parameter of the source C declaration. |
| `mode` | `long` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_mkdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , long mode )
```

libssh2_sftp_mkdir_ex Create an SFTP directory

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_mkdir_ex(sftp := input_sftp; path := input_path; path_len := input_path_len; mode := input_mode)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3528](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3528) · [libssh2_sftp.h:329](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L329)


<a id="method-capi_447cc4fe1e29752f"></a>
## `libssh2_sftp_open_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `filename_len` | `unsigned int` | Parameter of the source C declaration. |
| `flags` | `unsigned long` | Parameter of the source C declaration. |
| `mode` | `long` | Parameter of the source C declaration. |
| `open_type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len , unsigned long flags , long mode , int open_type )
```

File / Directory Ops

libssh2_sftp_open_ex

**Native result:** `LIBSSH2_SFTP_HANDLE *`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_open_ex(sftp := input_sftp; filename := input_filename; filename_len := input_filename_len; flags := input_flags; mode := input_mode; open_type := input_open_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:1361](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1361) · [libssh2_sftp.h:228](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L228) · [libssh2_sftp.h:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L230)


<a id="method-capi_85130bc48d4a9b2e"></a>
## `libssh2_sftp_open_ex_r`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `filename_len` | `size_t` | Parameter of the source C declaration. |
| `flags` | `unsigned long` | Parameter of the source C declaration. |
| `mode` | `long` | Parameter of the source C declaration. |
| `open_type` | `int` | Parameter of the source C declaration. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Parameter of the source C declaration. |

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex_r ( LIBSSH2_SFTP * sftp , const char * filename , size_t filename_len , unsigned long flags , long mode , int open_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

libssh2_sftp_open_ex_r

**Native result:** `LIBSSH2_SFTP_HANDLE *`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_open_ex_r(sftp := input_sftp; filename := input_filename; filename_len := input_filename_len; flags := input_flags; mode := input_mode; open_type := input_open_type; attrs := input_attrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:1379](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1379) · [libssh2_sftp.h:244](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L244)


<a id="method-capi_825dc0350b0b3808"></a>
## `libssh2_sftp_posix_rename_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `source_filename` | `const char *` | Parameter of the source C declaration. |
| `srouce_filename_len` | `size_t` | Parameter of the source C declaration. |
| `dest_filename` | `const char *` | Parameter of the source C declaration. |
| `dest_filename_len` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_posix_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , size_t srouce_filename_len , const char * dest_filename , size_t dest_filename_len )
```

libssh2_sftp_posix_rename_ex Rename a file on the remote server using the posix-rename@openssh.com extension.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_posix_rename_ex(sftp := input_sftp; source_filename := input_source_filename; srouce_filename_len := input_srouce_filename_len; dest_filename := input_dest_filename; dest_filename_len := input_dest_filename_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3132](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3132) · [libssh2_sftp.h:306](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L306)


<a id="method-capi_93a9ba4deae5aca9"></a>
## `libssh2_sftp_read`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `buffer` | `char *` | Parameter of the source C declaration. |
| `buffer_maxlen` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API ssize_t libssh2_sftp_read ( LIBSSH2_SFTP_HANDLE * handle , char * buffer , size_t buffer_maxlen )
```

libssh2_sftp_read Read from an SFTP file handle

**Native result:** `ssize_t`.

**Upstream usage excerpt:**

```c
    char mem[1024];
    ssize_t nread;

    /* loop until we fail */
    fprintf(stderr, "libssh2_sftp_read().\n");
    nread = libssh2_sftp_read(sftp_handle, mem, sizeof(mem));
    if(nread > 0) {
        write(1, mem, (size_t)nread);
    }
    else {
        break;
    }
} while(1);
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_read(handle := input_handle; buffer := input_buffer; buffer_maxlen := input_buffer_maxlen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:1793](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1793) · [libssh2_sftp.h:255](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L255) · [sftp.c:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L276)


<a id="method-capi_57278a8942ada1d9"></a>
## `libssh2_sftp_readdir_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `buffer_maxlen` | `\ char *` | Parameter of the source C declaration. |
| `longentry` | `size_t` | Parameter of the source C declaration. |
| `longentry_maxlen` | `char *` | Parameter of the source C declaration. |
| `attrs` | `size_t` | Parameter of the source C declaration. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_readdir_ex ( LIBSSH2_SFTP_HANDLE * handle , \ char * buffer , size_t buffer_maxlen , char * longentry , size_t longentry_maxlen , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

**Native result:** `int`.

**Call form:** argument buffer: unsupported C type specifier

Source: [libssh2_sftp.h:258](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L258)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0a968e5e684d38e2"></a>
## `libssh2_sftp_rename_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `source_filename` | `const char *` | Parameter of the source C declaration. |
| `srouce_filename_len` | `unsigned int` | Parameter of the source C declaration. |
| `dest_filename` | `const char *` | Parameter of the source C declaration. |
| `dest_filename_len` | `unsigned int` | Parameter of the source C declaration. |
| `flags` | `long` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , unsigned int srouce_filename_len , const char * dest_filename , unsigned int dest_filename_len , long flags )
```

Miscellaneous Ops

libssh2_sftp_rename_ex
Rename a file on the remote server

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_rename_ex(sftp := input_sftp; source_filename := input_source_filename; srouce_filename_len := input_srouce_filename_len; dest_filename := input_dest_filename; dest_filename_len := input_dest_filename_len; flags := input_flags)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3003](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3003) · [libssh2_sftp.h:291](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L291) · [libssh2_sftp.h:292](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L292)


<a id="method-capi_4ad12504d74337fe"></a>
## `libssh2_sftp_rmdir_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `path_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_rmdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len )
```

libssh2_sftp_rmdir_ex Remove a directory

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_rmdir_ex(sftp := input_sftp; path := input_path; path_len := input_path_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3632](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3632) · [libssh2_sftp.h:335](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L335)


<a id="method-capi_b6a32bd3b0c4746a"></a>
## `libssh2_sftp_seek`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `offset` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_sftp_seek ( LIBSSH2_SFTP_HANDLE * handle , size_t offset )
```

libssh2_sftp_seek Set the read/write pointer to an arbitrary position within the file

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_seek(handle := input_handle; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2565](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2565) · [libssh2_sftp.h:275](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L275)


<a id="method-capi_5d90aa1cc207e87c"></a>
## `libssh2_sftp_seek64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `offset` | `libssh2_uint64_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API void libssh2_sftp_seek64 ( LIBSSH2_SFTP_HANDLE * handle , libssh2_uint64_t offset )
```

libssh2_sftp_seek64 Set the read/write pointer to an arbitrary position within the file

**Native result:** `void`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_seek64(handle := input_handle; offset := input_offset)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2539](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2539) · [libssh2_sftp.h:276](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L276)


<a id="method-capi_366f8f706ec4ad61"></a>
## `libssh2_sftp_shutdown`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_shutdown ( LIBSSH2_SFTP * sftp )
```

libssh2_sftp_shutdown Shutsdown the SFTP subsystem

**Native result:** `int`.

**Upstream usage excerpt:**

```c
            break;
        }
    } while(1);

    libssh2_sftp_close(sftp_handle);
    libssh2_sftp_shutdown(sftp_session);

shutdown:

    if(session) {
        libssh2_session_disconnect(session, "Normal Shutdown");
        libssh2_session_free(session);
    }
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_shutdown(sftp := input_sftp)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:1125](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L1125) · [libssh2_sftp.h:224](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L224) · [sftp.c:286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L286)


<a id="method-capi_5ba3b6e6b339c446"></a>
## `libssh2_sftp_stat_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `path_len` | `unsigned int` | Parameter of the source C declaration. |
| `stat_type` | `int` | Parameter of the source C declaration. |
| `attrs` | `LIBSSH2_SFTP_ATTRIBUTES *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_stat_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , int stat_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

libssh2_sftp_stat_ex Stat a file or symbolic link

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_stat_ex(sftp := input_sftp; path := input_path; path_len := input_path_len; stat_type := input_stat_type; attrs := input_attrs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3773](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3773) · [libssh2_sftp.h:341](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L341)


<a id="method-capi_84afa6da9808c7ce"></a>
## `libssh2_sftp_statvfs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `path_len` | `size_t` | Parameter of the source C declaration. |
| `st` | `LIBSSH2_SFTP_STATVFS *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_statvfs ( LIBSSH2_SFTP * sftp , const char * path , size_t path_len , LIBSSH2_SFTP_STATVFS * st )
```

libssh2_sftp_statvfs_ex Get filesystem space and inode utilization (requires statvfs@openssh.com support on the server)

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_statvfs(sftp := input_sftp; path := input_path; path_len := input_path_len; st := input_st)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3407](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3407) · [libssh2_sftp.h:324](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L324)


<a id="method-capi_a3007cba8463940d"></a>
## `libssh2_sftp_symlink_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |
| `path_len` | `unsigned int` | Parameter of the source C declaration. |
| `target` | `char *` | Parameter of the source C declaration. |
| `target_len` | `unsigned int` | Parameter of the source C declaration. |
| `link_type` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_symlink_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , char * target , unsigned int target_len , int link_type )
```

libssh2_sftp_symlink_ex Read or set a symlink

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_symlink_ex(sftp := input_sftp; path := input_path; path_len := input_path_len; target := input_target; target_len := input_target_len; link_type := input_link_type)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:3935](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L3935) · [libssh2_sftp.h:356](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L356)


<a id="method-capi_94d3e65703ee3026"></a>
## `libssh2_sftp_tell`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |

```c
LIBSSH2_API size_t libssh2_sftp_tell ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_tell Return the current read/write pointer's offset

**Native result:** `size_t`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_tell(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2574](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2574) · [libssh2_sftp.h:280](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L280)


<a id="method-capi_b507f35658462b24"></a>
## `libssh2_sftp_tell64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |

```c
LIBSSH2_API libssh2_uint64_t libssh2_sftp_tell64 ( LIBSSH2_SFTP_HANDLE * handle )
```

libssh2_sftp_tell64 Return the current read/write pointer's offset

**Native result:** `libssh2_uint64_t`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_tell64(handle := input_handle)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2589](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2589) · [libssh2_sftp.h:281](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L281)


<a id="method-capi_c5b364146b72541b"></a>
## `libssh2_sftp_unlink_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `sftp` | `LIBSSH2_SFTP *` | Parameter of the source C declaration. |
| `filename` | `const char *` | Parameter of the source C declaration. |
| `filename_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_sftp_unlink_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len )
```

libssh2_sftp_unlink_ex Delete a file from the remote server

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_unlink_ex(sftp := input_sftp; filename := input_filename; filename_len := input_filename_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2864](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2864) · [libssh2_sftp.h:315](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L315)


<a id="method-capi_f73e2d46aa018fb8"></a>
## `libssh2_sftp_write`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `handle` | `LIBSSH2_SFTP_HANDLE *` | Parameter of the source C declaration. |
| `buffer` | `const char *` | Parameter of the source C declaration. |
| `count` | `size_t` | Parameter of the source C declaration. |

```c
LIBSSH2_API ssize_t libssh2_sftp_write ( LIBSSH2_SFTP_HANDLE * handle , const char * buffer , size_t count )
```

libssh2_sftp_write Write data to a file handle

**Native result:** `ssize_t`.

**Call shape:**

```lm2
net\ssh\libssh2\sftp_write(handle := input_handle; buffer := input_buffer; count := input_count)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [sftp.c:2294](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/sftp.c#L2294) · [libssh2_sftp.h:267](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2_sftp.h#L267)


<a id="method-capi_bab9f4e3f5f3c953"></a>
## `libssh2_sign_sk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `sig` | `unsigned char * *` | Parameter of the source C declaration. |
| `sig_len` | `size_t *` | Parameter of the source C declaration. |
| `data` | `const unsigned char *` | Parameter of the source C declaration. |
| `data_len` | `size_t` | Parameter of the source C declaration. |
| `abstract` | `void * *` | Parameter of the source C declaration. |

```c
int libssh2_sign_sk ( LIBSSH2_SESSION * session , unsigned char * * sig , size_t * sig_len , const unsigned char * data , size_t data_len , void * * abstract )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\sign_sk(session := input_session; sig := input_sig; sig_len := input_sig_len; data := input_data; data_len := input_data_len; abstract := input_abstract)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:442](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L442)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b2920da4f2ecf27d"></a>
## `libssh2_trace`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `bitmask` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_trace ( LIBSSH2_SESSION * session , int bitmask )
```

NOTE NOTE NOTE libssh2_trace() has no function in builds that aren't built with debug enabled

**Native result:** `int`.

**Upstream usage excerpt:**

```c
            fprintf(stderr, "Authentication by public key failed.\n");
            goto shutdown;
        }
    }
#if 0
    libssh2_trace(session, LIBSSH2_TRACE_CONN);
#endif
    fprintf(stderr, "libssh2_sftp_init().\n");
    do {
        sftp_session = libssh2_sftp_init(session);

        if(!sftp_session) {
            if(libssh2_session_last_errno(session) == LIBSSH2_ERROR_EAGAIN) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\trace(session := input_session; bitmask := input_bitmask)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:1487](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1487) · [libssh2.h:1491](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1491) · [sftp_nonblock.c:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp_nonblock.c#L218)


<a id="method-capi_d3d7d932e64b5a15"></a>
## `libssh2_trace_sethandler`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `context` | `void *` | Parameter of the source C declaration. |
| `callback` | `libssh2_trace_handler_func` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_trace_sethandler ( LIBSSH2_SESSION * session , void * context , libssh2_trace_handler_func callback )
```

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\trace_sethandler(session := input_session; context := input_context; callback := input_callback)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:1506](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1506)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dcbe8b7dab6343f5"></a>
## `libssh2_userauth_authenticated`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_authenticated ( LIBSSH2_SESSION * session )
```

libssh2_userauth_authenticated

**Result:** 0 if not yet authenticated
1 if already authenticated

**Call shape:**

```lm2
net\ssh\libssh2\userauth_authenticated(session := input_session)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [userauth.c:271](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L271) · [libssh2.h:714](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L714)


<a id="method-capi_2f63f6fe3c1e96a0"></a>
## `libssh2_userauth_banner`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `banner` | `char * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_banner ( LIBSSH2_SESSION * session , char * * banner )
```

libssh2_userauth_banner

Retrieve banner message from server, if available.
When no such message is sent by server or if no authentication attempt has
been made, this function returns LIBSSH2_ERROR_MISSING_AUTH_BANNER.

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\userauth_banner(session := input_session; banner := input_banner)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [userauth.c:247](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L247) · [libssh2.h:712](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L712)


<a id="method-capi_7f2103dcb411aac4"></a>
## `libssh2_userauth_hostbased_fromfile_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `unsigned int` | Parameter of the source C declaration. |
| `publickey` | `const char *` | Parameter of the source C declaration. |
| `privatekey` | `const char *` | Parameter of the source C declaration. |
| `passphrase` | `const char *` | Parameter of the source C declaration. |
| `hostname` | `const char *` | Parameter of the source C declaration. |
| `hostname_len` | `unsigned int` | Parameter of the source C declaration. |
| `local_username` | `const char *` | Parameter of the source C declaration. |
| `local_username_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_hostbased_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase , const char * hostname , unsigned int hostname_len , const char * local_username , unsigned int local_username_len )
```

libssh2_userauth_hostbased_fromfile_ex Authenticate using a keypair found in the named files

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\userauth_hostbased_fromfile_ex(session := input_session; username := input_username; username_len := input_username_len; publickey := input_publickey; privatekey := input_privatekey; passphrase := input_passphrase; hostname := input_hostname; hostname_len := input_hostname_len; local_username := input_local_username; local_username_len := input_local_username_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [userauth.c:1235](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L1235) · [libssh2.h:756](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L756)


<a id="method-capi_5c25bd71c5fa0b69"></a>
## `libssh2_userauth_keyboard_interactive_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `unsigned int` | Parameter of the source C declaration. |
| `response_callback` | `LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * ) )` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_keyboard_interactive_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * response_callback ) ) )
```

response_callback is provided with filled by library prompts array, but client must allocate and fill individual responses. Responses array is already allocated. Responses data will be freed by libssh2 after callback return, but before subsequent callback invocation.

libssh2_userauth_keyboard_interactive_ex

Authenticate using a challenge-response authentication

**Native result:** `int`.

**Call form:** argument response_callback: compound C declarator needs source resolution

Source: [userauth.c:2368](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2368) · [libssh2.h:788](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L788) · [libssh2.h:795](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L795)


<a id="method-capi_39c7acb5656ff490"></a>
## `libssh2_userauth_list`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `unsigned int` | Parameter of the source C declaration. |

```c
LIBSSH2_API char * libssh2_userauth_list ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len )
```

Userauth API

libssh2_userauth_list

List authentication methods
Will yield successful login if "none" happens to be allowable for this user
Not a common configuration for any SSH server though
username should be NULL, or a null terminated string

**Native result:** `char *`.

**Upstream usage excerpt:**

```c
    fprintf(stderr, "%02X ", (unsigned char)fingerprint[i]);
}
fprintf(stderr, "\n");

/* check what authentication methods are available */
userauthlist = libssh2_userauth_list(session, username,
                                     (unsigned int)strlen(username));
if(userauthlist) {
    fprintf(stderr, "Authentication methods: %s\n", userauthlist);
    if(strstr(userauthlist, "password")) {
        auth_pw |= 1;
    }
    if(strstr(userauthlist, "keyboard-interactive")) {
```

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-3-Clause. Execution: NOT_RUN. Source prerequisites: Свой SSH-сервер, доступная учётная запись, пароль или поддерживаемый приватный ключ; команды/пути задаются исходником и argv.

**Call shape:**

```lm2
net\ssh\libssh2\userauth_list(session := input_session; username := input_username; username_len := input_username_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [userauth.c:230](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L230) · [libssh2.h:708](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L708) · [libssh2.h:709](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L709) · [sftp.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/libssh2/example/sftp.c#L186)


<a id="method-capi_6d47999b1b28d253"></a>
## `libssh2_userauth_password_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `unsigned int` | Parameter of the source C declaration. |
| `password` | `const char *` | Parameter of the source C declaration. |
| `password_len` | `unsigned int` | Parameter of the source C declaration. |
| `passwd_change_cb` | `LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * ) )` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_password_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * password , unsigned int password_len , LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * passwd_change_cb ) ) )
```

libssh2_userauth_password_ex

Plain ol' login

**Native result:** `int`.

**Call form:** argument passwd_change_cb: compound C declarator needs source resolution

Source: [userauth.c:541](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L541) · [libssh2.h:717](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L717)


<a id="method-capi_80c74a563918c3b1"></a>
## `libssh2_userauth_publickey`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `pubkeydata` | `const unsigned char *` | Parameter of the source C declaration. |
| `pubkeydata_len` | `size_t` | Parameter of the source C declaration. |
| `abstract` | `LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * ) )` | Parameter of the source C declaration. |
| `abstract` | `void * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_publickey ( LIBSSH2_SESSION * session , const char * username , const unsigned char * pubkeydata , size_t pubkeydata_len , LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

libssh2_userauth_publickey_ex Authenticate using an external callback function

**Native result:** `int`.

**Call form:** argument sign_callback: compound C declarator needs source resolution

Source: [userauth.c:2068](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2068) · [libssh2.h:747](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L747)


<a id="method-capi_4c6e8a25c016e258"></a>
## `libssh2_userauth_publickey_fromfile_ex`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `unsigned int` | Parameter of the source C declaration. |
| `publickey` | `const char *` | Parameter of the source C declaration. |
| `privatekey` | `const char *` | Parameter of the source C declaration. |
| `passphrase` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_publickey_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase )
```

libssh2_userauth_publickey_fromfile_ex Authenticate using a keypair found in the named files

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\userauth_publickey_fromfile_ex(session := input_session; username := input_username; username_len := input_username_len; publickey := input_publickey; privatekey := input_privatekey; passphrase := input_passphrase)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [userauth.c:2043](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2043) · [libssh2.h:732](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L732)


<a id="method-capi_53d7382f4479ca49"></a>
## `libssh2_userauth_publickey_frommemory`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `size_t` | Parameter of the source C declaration. |
| `publickeyfiledata` | `const char *` | Parameter of the source C declaration. |
| `publickeyfiledata_len` | `size_t` | Parameter of the source C declaration. |
| `privatekeyfiledata` | `const char *` | Parameter of the source C declaration. |
| `privatekeyfiledata_len` | `size_t` | Parameter of the source C declaration. |
| `passphrase` | `const char *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_publickey_frommemory ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const char * publickeyfiledata , size_t publickeyfiledata_len , const char * privatekeyfiledata , size_t privatekeyfiledata_len , const char * passphrase )
```

libssh2_userauth_publickey_frommemory Authenticate using a keypair from memory

**Native result:** `int`.

**Call shape:**

```lm2
net\ssh\libssh2\userauth_publickey_frommemory(session := input_session; username := input_username; username_len := input_username_len; publickeyfiledata := input_publickeyfiledata; publickeyfiledata_len := input_publickeyfiledata_len; privatekeyfiledata := input_privatekeyfiledata; privatekeyfiledata_len := input_privatekeyfiledata_len; passphrase := input_passphrase)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [userauth.c:2013](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2013) · [libssh2.h:779](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L779)


<a id="method-capi_440751f915e4f005"></a>
## `libssh2_userauth_publickey_sk`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `session` | `LIBSSH2_SESSION *` | Parameter of the source C declaration. |
| `username` | `const char *` | Parameter of the source C declaration. |
| `username_len` | `size_t` | Parameter of the source C declaration. |
| `pubkeydata` | `const unsigned char *` | Parameter of the source C declaration. |
| `pubkeydata_len` | `size_t` | Parameter of the source C declaration. |
| `privatekeydata` | `const char *` | Parameter of the source C declaration. |
| `privatekeydata_len` | `size_t` | Parameter of the source C declaration. |
| `passphrase` | `const char *` | Parameter of the source C declaration. |
| `abstract` | `LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * ) )` | Parameter of the source C declaration. |
| `abstract` | `void * *` | Parameter of the source C declaration. |

```c
LIBSSH2_API int libssh2_userauth_publickey_sk ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const unsigned char * pubkeydata , size_t pubkeydata_len , const char * privatekeydata , size_t privatekeydata_len , const char * passphrase , LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

libssh2_userauth_publickey_sk

Authenticate using an external callback function

**Native result:** `int`.

**Call form:** argument sign_callback: compound C declarator needs source resolution

Source: [userauth.c:2387](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/src/userauth.c#L2387) · [libssh2.h:808](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L808)


<a id="method-capi_9de08b4af9d25c94"></a>
## `libssh2_version`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `req_version_num` | `int` | Parameter of the source C declaration. |

```c
LIBSSH2_API const char * libssh2_version ( int req_version_num )
```

**Native result:** `const char *`.

**Call shape:**

```lm2
net\ssh\libssh2\version(req_version_num := input_req_version_num)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [libssh2.h:1076](https://github.com/libssh2/libssh2/blob/a312b43325e3383c865a87bb1d26cb52e3292641/include/libssh2.h#L1076)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
