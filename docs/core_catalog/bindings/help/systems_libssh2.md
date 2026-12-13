# systems:libssh2 — method reference

Pinned source version: `libssh2-1.11.1`. License: BSD-3-Clause.

<a id="example"></a>
## LMX example · `libssh2_session_get_blocking`

Disable blocking on a fresh libssh2 session by calling `libssh2_session_set_blocking` with 0. Check the chosen mode.

```lm2
IsNonblocking:
    @net\ssh\libssh2\LIBSSH2_SESSION: session
    return: int
    run:
        int: blocking := net\ssh\libssh2\session_get_blocking(session)
        return: blocking = 0
```

A zero blocking flag means an operation can return control immediately when data is unavailable.

[`libssh2_session_get_blocking`](#method-capi_a6a231b558cfc21e)

## Practical examples

- [Check a host key against known_hosts](#scenario-more_systems_ssh_known_host)

## Function examples

[`libssh2_agent_get_identity_path`](#worked-capi_6278d81e00628fa5) · [`libssh2_agent_init`](#worked-capi_227f387c01fc0796) · [`libssh2_agent_set_identity_path`](#worked-capi_ac1ee00684dbfb77) · [`libssh2_channel_eof`](#worked-capi_4bbed693c5d12453)

[`libssh2_channel_free`](#worked-capi_f1699f30b1988a24) · [`libssh2_channel_set_blocking`](#worked-capi_076f159eff9774af) · [`libssh2_publickey_shutdown`](#worked-capi_4a312f4dbe0b3300) · [`libssh2_session_banner_get`](#worked-capi_6e6338cbe1ee54d4)

[`libssh2_session_banner_set`](#worked-capi_d49326b6895bfa61) · [`libssh2_session_free`](#worked-capi_b648ae195fcbd073) · [`libssh2_session_handshake`](#worked-capi_0f77e79cdd32c328) · [`libssh2_sftp_get_channel`](#worked-capi_1f9eb3e647267e4f)

[`libssh2_sftp_init`](#worked-capi_dcb0478dd26d6763) · [`libssh2_sftp_shutdown`](#worked-capi_366f8f706ec4ad61) · [`libssh2_sftp_tell`](#worked-capi_94d3e65703ee3026) · [`libssh2_userauth_authenticated`](#worked-capi_dcbe8b7dab6343f5)

[`libssh2_version`](#worked-capi_9de08b4af9d25c94) · [`session_init_ex`](#worked-capi_1db83bfcf9a7d16e)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_f4a34fad7704030c"></a>
## `libssh2_agent_connect`

libssh2_agent_connect()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_agent_connect ( LIBSSH2_AGENT * agent )
```

**Native result:** `int`.

**Call shape [`libssh2_agent_connect`](../net.lm2#L31333):**

```lm2
net\ssh\libssh2\agent_connect(input_agent)
```

<details>
<summary>Details from the library documentation</summary>

Connect to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_connect

Connect to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

</details>

**C implementation:** [agent.c:816](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-816)

Source: [agent.c:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-808) · [libssh2.h:1355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1355) · [LMX adapter: net.lm2:31327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31327) · [libssh2.h:1363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1363) · [LMX adapter: net.lm2:31327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31327)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_connect](https://libssh2.org/libssh2_agent_connect.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1ecb223bb7401e6e"></a>
## `libssh2_agent_disconnect`

libssh2_agent_disconnect()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_agent_disconnect ( LIBSSH2_AGENT * agent )
```

**Native result:** `int`.

**Call shape [`libssh2_agent_disconnect`](../net.lm2#L31339):**

```lm2
net\ssh\libssh2\agent_disconnect(input_agent)
```

<details>
<summary>Details from the library documentation</summary>

Close a connection to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_disconnect

Close a connection to an ssh-agent.

Returns 0 if succeeded, or a negative value for error.

</details>

**C implementation:** [agent.c:970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-970)

Source: [agent.c:962](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-962) · [libssh2.h:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1421) · [LMX adapter: net.lm2:31327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31327) · [libssh2.h:1429](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1429) · [LMX adapter: net.lm2:31327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31327)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_disconnect](https://libssh2.org/libssh2_agent_disconnect.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a612651f2d8bd1a7"></a>
## `libssh2_agent_free`

libssh2_agent_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |

```c
LIBSSH2_API void libssh2_agent_free ( LIBSSH2_AGENT * agent )
```

**Native result:** `void`.

**Call shape [`libssh2_agent_free`](../net.lm2#L31354):**

```lm2
net\ssh\libssh2\agent_free(input_agent)
```

<details>
<summary>Details from the library documentation</summary>

Free an ssh-agent handle.  This function also frees the internal
collection of public keys.

libssh2_agent_free

Free an ssh-agent handle.  This function also frees the internal
collection of public keys.

</details>

**C implementation:** [agent.c:984](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-984)

Source: [agent.c:977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-977) · [libssh2.h:1431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1431) · [LMX adapter: net.lm2:31349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31349) · [libssh2.h:1438](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1438) · [LMX adapter: net.lm2:31349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31349)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_free](https://libssh2.org/libssh2_agent_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c8fb2fa8cd8e04e5"></a>
## `libssh2_agent_get_identity`

libssh2_agent_get_identity()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |
| `store` | `@@struct_libssh2_agent_publickey` | Receives the next public-key identity held by the SSH agent. † |
| `prev` | `@struct_libssh2_agent_publickey` | Previous agent identity, or the starting sentinel, for enumeration. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_agent_get_identity ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * * store , struct libssh2_agent_publickey * prev )
```

**Result:** 0 if a fine public key was stored in 'store'
1 if end of public keys
[negative] on errors

**Call shape [`libssh2_agent_get_identity`](../net.lm2#L29888):**

```lm2
net\ssh\libssh2\agent_get_identity(input_agent input_store input_prev)
```

<details>
<summary>Details from the library documentation</summary>

Traverse the internal list of public keys. Pass NULL to 'prev' to get
the first one. Or pass a pointer to the previously returned one to get the
next.

libssh2_agent_get_identity

Traverse the internal list of public keys. Pass NULL to 'prev' to get
the first one. Or pass a pointer to the previously returned one to get the
next.

</details>

**C implementation:** [agent.c:857](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-857)

Source: [agent.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-844) · [libssh2.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1375) · [LMX adapter: net.lm2:29877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29877) · [libssh2.h:1388](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1388) · [LMX adapter: net.lm2:29877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29877) · [agent.c:844](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-844) · [libssh2.h:1375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1375) · [LMX adapter: net.lm2:29877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29877)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_get_identity](https://libssh2.org/libssh2_agent_get_identity.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6278d81e00628fa5"></a>
## `libssh2_agent_get_identity_path`

libssh2_agent_get_identity_path()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |

**LMX result type:** `const: @char`.

```c
LIBSSH2_API const char * libssh2_agent_get_identity_path ( LIBSSH2_AGENT * agent )
```

**Native result:** `const char *`.

**Call shape [`libssh2_agent_get_identity_path`](../net.lm2#L31323):**

```lm2
net\ssh\libssh2\agent_get_identity_path(input_agent)
```

<a id="worked-capi_6278d81e00628fa5"></a>
**LMX example · `libssh2_agent_get_identity_path`**

Save the address returned by `agent_get_identity_path` and check it before accessing the data.

```lm2
const: @char: address := net\ssh\libssh2\agent_get_identity_path(agent)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Returns the custom agent identity socket path if set

libssh2_agent_get_identity_path

Returns the custom agent socket path if set

</details>

**C implementation:** [agent.c:1029](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-1029)

Source: [agent.c:1023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-1023) · [libssh2.h:1450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1450) · [LMX adapter: net.lm2:31317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31317) · [libssh2.h:1457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1457) · [LMX adapter: net.lm2:31317](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31317)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_get_identity_path](https://libssh2.org/libssh2_agent_get_identity_path.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_227f387c01fc0796"></a>
## `libssh2_agent_init`

libssh2_agent_init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `@LIBSSH2_AGENT`.

```c
LIBSSH2_API LIBSSH2_AGENT * libssh2_agent_init ( LIBSSH2_SESSION * session )
```

**Native result:** `LIBSSH2_AGENT *`.

**Call shape [`libssh2_agent_init`](../net.lm2#L31522):**

```lm2
net\ssh\libssh2\agent_init(input_session)
```

<a id="worked-capi_227f387c01fc0796"></a>
**LMX example · `libssh2_agent_init`**

Save the address returned by `agent_init` and check it before accessing the data.

```lm2
@net\ssh\libssh2\LIBSSH2_AGENT: address := net\ssh\libssh2\agent_init(session)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

Init an ssh-agent handle. Returns the pointer to the handle.

libssh2_agent_init

Init an ssh-agent handle. Returns the pointer to the handle.

</details>

**C implementation:** [agent.c:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-784)

Source: [agent.c:777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-777) · [libssh2.h:1346](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1346) · [LMX adapter: net.lm2:31516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31516) · [libssh2.h:1353](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1353) · [LMX adapter: net.lm2:31516](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31516)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_init](https://libssh2.org/libssh2_agent_init.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3b175b5881bd333f"></a>
## `libssh2_agent_list_identities`

libssh2_agent_list_identities()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_agent_list_identities ( LIBSSH2_AGENT * agent )
```

**Native result:** `int`.

**Call shape [`libssh2_agent_list_identities`](../net.lm2#L31345):**

```lm2
net\ssh\libssh2\agent_list_identities(input_agent)
```

<details>
<summary>Details from the library documentation</summary>

Request an ssh-agent to list identities.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_list_identities

Request ssh-agent to list identities.

Returns 0 if succeeded, or a negative value for error.

</details>

**C implementation:** [agent.c:836](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-836)

Source: [agent.c:828](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-828) · [libssh2.h:1365](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1365) · [LMX adapter: net.lm2:31327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31327) · [libssh2.h:1373](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1373) · [LMX adapter: net.lm2:31327](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31327)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_list_identities](https://libssh2.org/libssh2_agent_list_identities.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_ac1ee00684dbfb77"></a>
## `libssh2_agent_set_identity_path`

libssh2_agent_set_identity_path()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

```c
LIBSSH2_API void libssh2_agent_set_identity_path ( LIBSSH2_AGENT * agent , const char * path )
```

**Native result:** `void`.

**Call shape [`libssh2_agent_set_identity_path`](../net.lm2#L29857):**

```lm2
net\ssh\libssh2\agent_set_identity_path(input_agent input_path)
```

<a id="worked-capi_ac1ee00684dbfb77"></a>
**LMX example · `libssh2_agent_set_identity_path`**

Call `agent_set_identity_path` only after a settings change.

```lm2
if: settingsChanged
    net\ssh\libssh2\agent_set_identity_path(agent path)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

<details>
<summary>Details from the library documentation</summary>

Allows a custom agent identity socket path beyond SSH_AUTH_SOCK env

libssh2_agent_set_identity_path

Allows a custom agent socket path beyond SSH_AUTH_SOCK env

</details>

**C implementation:** [agent.c:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-1005)

Source: [agent.c:998](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-998) · [libssh2.h:1440](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1440) · [LMX adapter: net.lm2:29850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29850) · [libssh2.h:1447](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1447) · [LMX adapter: net.lm2:29850](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29850)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_set_identity_path](https://libssh2.org/libssh2_agent_set_identity_path.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c14b67e02db40f2d"></a>
## `libssh2_agent_sign`

libssh2_agent_sign()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |
| `identity` | `@struct_libssh2_agent_publickey` | Agent-held key identity selected for authentication or signing. † |
| `sig` | `@@uchar` | Receives the generated signature bytes. † |
| `s_len` | `@size_t` | Receives the generated signature length in bytes. † |
| `data` | `const: @uchar` | Message bytes to sign with the selected authentication key. † |
| `d_len` | `size_t` | Length of the message to sign in bytes. † |
| `method` | `const: @char` | SSH signature algorithm name requested from the agent. † |
| `method_len` | `uint` | Length or extent of the data referenced by `method`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_agent_sign ( LIBSSH2_AGENT * agent , struct libssh2_agent_publickey * identity , unsigned char * * sig , size_t * s_len , const unsigned char * data , size_t d_len , const char * method , unsigned int method_len )
```

**Native result:** `int`.

**Call shape [`libssh2_agent_sign`](../net.lm2#L29913):**

```lm2
net\ssh\libssh2\agent_sign(input_agent input_identity input_sig input_s_len input_data input_d_len input_method input_method_len)
```

<details>
<summary>Details from the library documentation</summary>

Sign a payload using a system-installed ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_sign

Sign a payload using a system-installed ssh-agent.

Returns 0 if succeeded, or a negative value for error.

</details>

**C implementation:** [agent.c:919](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-919)

Source: [agent.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-911) · [libssh2.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1404) · [LMX adapter: net.lm2:29893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29893) · [libssh2.h:1412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1412) · [LMX adapter: net.lm2:29893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29893) · [agent.c:911](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-911) · [libssh2.h:1404](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1404) · [LMX adapter: net.lm2:29893](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29893)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_sign](https://libssh2.org/libssh2_agent_sign.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cef5e4bd797a009c"></a>
## `libssh2_agent_userauth`

libssh2_agent_userauth()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `agent` | `@LIBSSH2_AGENT` | Connection to the SSH authentication agent. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `identity` | `@struct_libssh2_agent_publickey` | Agent-held key identity selected for authentication or signing. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_agent_userauth ( LIBSSH2_AGENT * agent , const char * username , struct libssh2_agent_publickey * identity )
```

**Native result:** `int`.

**Call shape [`libssh2_agent_userauth`](../net.lm2#L29872):**

```lm2
net\ssh\libssh2\agent_userauth(input_agent input_username input_identity)
```

<details>
<summary>Details from the library documentation</summary>

Do publickey user authentication with the help of ssh-agent.

Returns 0 if succeeded, or a negative value for error.

libssh2_agent_userauth

Do publickey user authentication with the help of ssh-agent.

Returns 0 if succeeded, or a negative value for error.

</details>

**C implementation:** [agent.c:889](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-889)

Source: [agent.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-881) · [libssh2.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1392) · [LMX adapter: net.lm2:29862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29862) · [libssh2.h:1400](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1400) · [LMX adapter: net.lm2:29862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29862) · [agent.c:881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fagent.c&lang=en#line-881) · [libssh2.h:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1392) · [LMX adapter: net.lm2:29862](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29862)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_agent_userauth](https://libssh2.org/libssh2_agent_userauth.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cdf0133956abeb3e"></a>
## `libssh2_banner_set`

libssh2_banner_set Set the local banner. DEPRECATED VERSION

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `banner` | `const: @char` | SSH identification or authentication-banner text set or returned by this operation. † |

```c
LIBSSH2_DEPRECATED ( 1.4 . 0 , "Use libssh2_session_banner_set()" ) LIBSSH2_API int libssh2_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

**Native result:** `( 1.4 . 0 , "Use libssh2_session_banner_set()" ) int`.

**Call form `libssh2_banner_set`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [session.c:426](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-426)

Source: [session.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-422) · [libssh2.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-666) · [LMX description: systems_libssh2.lmx:100](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-100) · [session.c:422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-422)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_banner_set](https://libssh2.org/libssh2_banner_set.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cf3ddf31bace3461"></a>
## `libssh2_base64_decode`

DEPRECATED

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `dest` | `@@char` | Destination storage for the operation result. † |
| `dest_len` | `@uint` | Length or extent of the data referenced by `dest`. † |
| `src` | `const: @char` | Source data used by the operation. † |
| `src_len` | `uint` | Length or extent of the data referenced by `src`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_base64_decode ( LIBSSH2_SESSION * session , char * * dest , unsigned int * dest_len , const char * src , unsigned int src_len )
```

**Native result:** `int`.

**Call shape [`libssh2_base64_decode`](../net.lm2#L30979):**

```lm2
net\ssh\libssh2\base64_decode(input_session input_dest input_dest_len input_src input_src_len)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_base64_decode

Legacy public function. DEPRECATED.

</details>

**C implementation:** [misc.c:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-361)

Source: [misc.c:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-356) · [libssh2.h:1070](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1070) · [LMX adapter: net.lm2:30965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30965) · [libssh2.h:1071](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1071) · [LMX adapter: net.lm2:30965](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30965)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Base64](https://en.wikipedia.org/wiki/Base64) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_base64_decode](https://libssh2.org/libssh2_base64_decode.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_29cb60341dd84180"></a>
## `libssh2_channel_close`

libssh2_channel_close

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_close ( LIBSSH2_CHANNEL * channel )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_channel_close`](../net.lm2#L31365):**

```lm2
net\ssh\libssh2\channel_close(input_channel)
```

<details>
<summary>Details from the library documentation</summary>

Close a channel

</details>

**C implementation:** [channel.c:2735](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2735)

Source: [channel.c:2729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2729) · [libssh2.h:1045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1045) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359) · [ssh2_exec.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-276)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_close](https://libssh2.org/libssh2_channel_close.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_5b4de338abe80f04"></a>
## `libssh2_channel_direct_streamlocal_ex`

libssh2_channel_direct_streamlocal_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `socket_path` | `const: @char` | Remote Unix-domain socket path reached through the SSH direct-streamlocal channel. † |
| `shost` | `const: @char` | Originating host address reported for the forwarded connection. † |
| `sport` | `int` | Originating TCP port reported for the forwarded connection. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_streamlocal_ex ( LIBSSH2_SESSION * session , const char * socket_path , const char * shost , int sport )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_channel_direct_streamlocal_ex`](../net.lm2#L30497):**

```lm2
net\ssh\libssh2\channel_direct_streamlocal_ex(input_session input_socket_path input_shost input_sport)
```

<details>
<summary>Details from the library documentation</summary>

Tunnel TCP/IP connect through the SSH session to direct UNIX socket

</details>

**C implementation:** [channel.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-521)

Source: [channel.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-515) · [libssh2.h:856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-856) · [LMX adapter: net.lm2:30485](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30485) · [channel.c:515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-515)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_direct_streamlocal_ex](https://libssh2.org/libssh2_channel_direct_streamlocal_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_0d07ae9c9df07499"></a>
## `libssh2_channel_direct_tcpip_ex`

libssh2_channel_direct_tcpip_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `shost` | `const: @char` | Originating host address reported for the forwarded connection. † |
| `sport` | `int` | Originating TCP port reported for the forwarded connection. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_direct_tcpip_ex ( LIBSSH2_SESSION * session , const char * host , int port , const char * shost , int sport )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_channel_direct_tcpip_ex`](../net.lm2#L30516):**

```lm2
net\ssh\libssh2\channel_direct_tcpip_ex(input_session input_host input_port input_shost input_sport)
```

<details>
<summary>Details from the library documentation</summary>

Tunnel TCP/IP connect through the SSH session to direct host/port

</details>

**C implementation:** [channel.c:443](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-443)

Source: [channel.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-437) · [libssh2.h:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-850) · [LMX adapter: net.lm2:30502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30502) · [channel.c:437](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-437)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Transmission Control Protocol](https://en.wikipedia.org/wiki/Transmission_Control_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_direct_tcpip_ex](https://libssh2.org/libssh2_channel_direct_tcpip_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4bbed693c5d12453"></a>
## `libssh2_channel_eof`

libssh2_channel_eof

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_eof ( LIBSSH2_CHANNEL * channel )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_eof`](../net.lm2#L31371):**

```lm2
net\ssh\libssh2\channel_eof(input_channel)
```

<a id="worked-capi_4bbed693c5d12453"></a>
**LMX example · `libssh2_channel_eof`**

Compare the result of `channel_eof` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\channel_eof(channel)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Read channel's eof status

</details>

**C implementation:** [channel.c:2544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2544)

Source: [channel.c:2538](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2538) · [libssh2.h:1043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1043) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_eof](https://libssh2.org/libssh2_channel_eof.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c7a3771913413b26"></a>
## `libssh2_channel_flush_ex`

libssh2_channel_flush_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `streamid` | `int` | SSH channel data stream identifier, selecting ordinary or extended data such as stderr. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_flush_ex ( LIBSSH2_CHANNEL * channel , int streamid )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_flush_ex`](../net.lm2#L30039):**

```lm2
net\ssh\libssh2\channel_flush_ex(input_channel input_streamid)
```

<details>
<summary>Details from the library documentation</summary>

Flush data from one (or all) stream
Returns number of bytes flushed, or negative on failure

</details>

**C implementation:** [channel.c:1768](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1768)

Source: [channel.c:1761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1761) · [libssh2.h:1028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1028) · [LMX adapter: net.lm2:30031](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30031) · [channel.c:1761](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1761)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_flush_ex](https://libssh2.org/libssh2_channel_flush_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a7569e0363015ed4"></a>
## `libssh2_channel_forward_accept`

libssh2_channel_forward_accept

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `listener` | `@LIBSSH2_LISTENER` | Remote-forwarding listener holding pending SSH forwarded-channel connections. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_forward_accept ( LIBSSH2_LISTENER * listener )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_channel_forward_accept`](../net.lm2#L31438):**

```lm2
net\ssh\libssh2\channel_forward_accept(input_listener)
```

<details>
<summary>Details from the library documentation</summary>

Accept a connection

</details>

**C implementation:** [channel.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-865)

Source: [channel.c:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-859) · [libssh2.h:870](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-870) · [LMX adapter: net.lm2:31432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31432) · [channel.c:859](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-859)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_forward_accept](https://libssh2.org/libssh2_channel_forward_accept.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_84ab3728bf1adf4e"></a>
## `libssh2_channel_forward_cancel`

libssh2_channel_forward_cancel

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `listener` | `@LIBSSH2_LISTENER` | Remote-forwarding listener holding pending SSH forwarded-channel connections. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_forward_cancel ( LIBSSH2_LISTENER * listener )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_forward_cancel`](../net.lm2#L31428):**

```lm2
net\ssh\libssh2\channel_forward_cancel(input_listener)
```

<details>
<summary>Details from the library documentation</summary>

Stop listening on a remote port and free the listener
Toss out any pending (un-accept()ed) connections

Return 0 on success, LIBSSH2_ERROR_EAGAIN if would block, -1 on error

</details>

**C implementation:** [channel.c:809](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-809)

Source: [channel.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-800) · [libssh2.h:867](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-867) · [LMX adapter: net.lm2:31422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31422) · [channel.c:800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-800)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_forward_cancel](https://libssh2.org/libssh2_channel_forward_cancel.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_646dc8de5f49b8cb"></a>
## `libssh2_channel_forward_listen_ex`

libssh2_channel_forward_listen_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `bound_port` | `@int` | Receives the remote TCP port actually bound for channel forwarding. † |
| `queue_maxsize` | `int` | Maximum number of pending forwarded connections to queue. † |

**LMX result type:** `@LIBSSH2_LISTENER`.

```c
LIBSSH2_API LIBSSH2_LISTENER * libssh2_channel_forward_listen_ex ( LIBSSH2_SESSION * session , const char * host , int port , int * bound_port , int queue_maxsize )
```

**Native result:** `LIBSSH2_LISTENER *`.

**Call shape [`libssh2_channel_forward_listen_ex`](../net.lm2#L30556):**

```lm2
net\ssh\libssh2\channel_forward_listen_ex(input_session input_host input_port input_bound_port input_queue_maxsize)
```

<details>
<summary>Details from the library documentation</summary>

Bind a port on the remote host and listen for connections

</details>

**C implementation:** [channel.c:696](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-696)

Source: [channel.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-690) · [libssh2.h:861](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-861) · [LMX adapter: net.lm2:30542](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30542) · [channel.c:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-690)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_forward_listen_ex](https://libssh2.org/libssh2_channel_forward_listen_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_f1699f30b1988a24"></a>
## `libssh2_channel_free`

libssh2_channel_free

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_free ( LIBSSH2_CHANNEL * channel )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_channel_free`](../net.lm2#L31377):**

```lm2
net\ssh\libssh2\channel_free(input_channel)
```

<a id="worked-capi_f1699f30b1988a24"></a>
**LMX example · `libssh2_channel_free`**

Compare the result of `channel_free` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\channel_free(channel)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Make sure a channel is closed, then remove the channel from the session
and free its resource(s)

Returns 0 on success, negative on failure

</details>

**C implementation:** [channel.c:2902](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2902)

Source: [channel.c:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2893) · [libssh2.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1047) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359) · [ssh2_exec.c:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-291)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_free](https://libssh2.org/libssh2_channel_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c869d83719fe01ea"></a>
## `libssh2_channel_get_exit_signal`

libssh2_channel_get_exit_signal

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `exitsignal` | `@@char` | Receives the remote process terminating signal name. † |
| `exitsignal_len` | `@size_t` | Length or extent of the data referenced by `exitsignal`. † |
| `errmsg` | `@@char` | Receives the remote process exit-error explanation. † |
| `errmsg_len` | `@size_t` | Length or extent of the data referenced by `errmsg`. † |
| `langtag` | `@@char` | Receives the language tag associated with the remote exit-error text. † |
| `langtag_len` | `@size_t` | Length or extent of the data referenced by `langtag`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_get_exit_signal ( LIBSSH2_CHANNEL * channel , char * * exitsignal , size_t * exitsignal_len , char * * errmsg , size_t * errmsg_len , char * * langtag , size_t * langtag_len )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_channel_get_exit_signal`](../net.lm2#L30133):**

```lm2
net\ssh\libssh2\channel_get_exit_signal(input_channel input_exitsignal input_exitsignal_len input_errmsg input_errmsg_len input_langtag input_langtag_len)
```

<details>
<summary>Details from the library documentation</summary>

Get exit signal (without leading "SIG"), error message, and language
tag into newly allocated buffers of indicated length.  Caller can
use NULL pointers to indicate that the value should not be set.  The
*_len variables are set if they are non-NULL even if the
corresponding string parameter is NULL.  Returns LIBSSH2_ERROR_NONE
on success, or an API error code.

</details>

**C implementation:** [channel.c:1808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1808)

Source: [channel.c:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1797) · [libssh2.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1035) · [LMX adapter: net.lm2:30115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30115) · [ssh2_exec.c:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-281) · [channel.c:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1797)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_get_exit_signal](https://libssh2.org/libssh2_channel_get_exit_signal.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_8c6a767239004f0c"></a>
## `libssh2_channel_get_exit_status`

libssh2_channel_get_exit_status

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_get_exit_status ( LIBSSH2_CHANNEL * channel )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_channel_get_exit_status`](../net.lm2#L31383):**

```lm2
net\ssh\libssh2\channel_get_exit_status(input_channel)
```

<details>
<summary>Details from the library documentation</summary>

Return the channel's program exit status. Note that the actual protocol
provides the full 32bit this function returns.  We cannot abuse it to
return error values in case of errors so we return a zero if channel is
NULL.

</details>

**C implementation:** [channel.c:1789](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1789)

Source: [channel.c:1780](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1780) · [libssh2.h:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1034) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359) · [ssh2_exec.c:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-280)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_get_exit_status](https://libssh2.org/libssh2_channel_get_exit_status.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a327227147429239"></a>
## `libssh2_channel_handle_extended_data`

libssh2_channel_handle_extended_data (DEPRECATED, DO NOT USE!)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `ignore_mode` | `int` | Policy for channel extended data: handle separately, merge with normal data or ignore it. † |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) LIBSSH2_API void libssh2_channel_handle_extended_data ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

**Native result:** `( 1.1 . 0 , "libssh2_channel_handle_extended_data2()" ) void`.

**Call form `libssh2_channel_handle_extended_data`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

<details>
<summary>Details from the library documentation</summary>

How should extended data look to the calling app?  Keep it in separate
channels[_read() _read_stdder()]? (NORMAL) Merge the extended data to the
standard data? [everything via _read()]? (MERGE) Ignore it entirely [toss
out packets as they come in]? (IGNORE)

</details>

**C implementation:** [channel.c:2051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2051)

Source: [channel.c:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2042) · [libssh2.h:1005](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1005) · [LMX description: systems_libssh2.lmx:119](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-119) · [channel.c:2042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2042)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_handle_extended_data](https://libssh2.org/libssh2_channel_handle_extended_data.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_efdfa59577d4b8a1"></a>
## `libssh2_channel_handle_extended_data2`

libssh2_channel_handle_extended_data2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `ignore_mode` | `int` | Policy for channel extended data: handle separately, merge with normal data or ignore it. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_handle_extended_data2 ( LIBSSH2_CHANNEL * channel , int ignore_mode )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_handle_extended_data2`](../net.lm2#L30027):**

```lm2
net\ssh\libssh2\channel_handle_extended_data2(input_channel input_ignore_mode)
```

**C implementation:** [channel.c:2028](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2028)

Source: [channel.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2023) · [libssh2.h:1008](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1008) · [LMX adapter: net.lm2:30019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30019) · [channel.c:2023](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2023)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_handle_extended_data2](https://libssh2.org/libssh2_channel_handle_extended_data2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_8795cf0e3701a886"></a>
## `libssh2_channel_open_ex`

Returned by any function that would block during a read/write operation

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `channel_type` | `const: @char` | SSH channel type string, such as session or direct-tcpip. † |
| `channel_type_len` | `uint` | Length or extent of the data referenced by `channel_type`. † |
| `window_size` | `uint` | Initial receive-window size offered when opening the SSH channel, in bytes. † |
| `packet_size` | `uint` | Maximum SSH channel data-packet size offered to the peer, in bytes. † |
| `message` | `const: @char` | Request-specific SSH channel payload, such as the command or subsystem name. † |
| `message_len` | `uint` | Length or extent of the data referenced by `message`. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_channel_open_ex ( LIBSSH2_SESSION * session , const char * channel_type , unsigned int channel_type_len , unsigned int window_size , unsigned int packet_size , const char * message , unsigned int message_len )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_channel_open_ex`](../net.lm2#L30705):**

```lm2
net\ssh\libssh2\channel_open_ex(input_session input_channel_type input_channel_type_len input_window_size input_packet_size input_message input_message_len)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_channel_open_ex

Establish a generic session channel

</details>

**C implementation:** [channel.c:358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-358)

Source: [channel.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-352) · [libssh2.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-835) · [LMX adapter: net.lm2:30687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30687) · [libssh2.h:839](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-839) · [LMX adapter: net.lm2:30687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30687) · [channel.c:352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-352) · [libssh2.h:835](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-835) · [LMX adapter: net.lm2:30687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30687)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_open_ex](https://libssh2.org/libssh2_channel_open_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_ae41489e08b6da18"></a>
## `libssh2_channel_process_startup`

libssh2_channel_process_startup

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `request` | `const: @char` | SSH channel request name, such as shell, exec or subsystem. † |
| `request_len` | `uint` | Length or extent of the data referenced by `request`. † |
| `message` | `const: @char` | Request-specific SSH channel payload, such as the command or subsystem name. † |
| `message_len` | `uint` | Length or extent of the data referenced by `message`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_process_startup ( LIBSSH2_CHANNEL * channel , const char * request , unsigned int request_len , const char * message , unsigned int message_len )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_process_startup`](../net.lm2#L29946):**

```lm2
net\ssh\libssh2\channel_process_startup(input_channel input_request input_request_len input_message input_message_len)
```

<details>
<summary>Details from the library documentation</summary>

Primitive for libssh2_channel_(shell|exec|subsystem)

</details>

**C implementation:** [channel.c:1634](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1634)

Source: [channel.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1628) · [libssh2.h:922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-922) · [LMX adapter: net.lm2:29932](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29932) · [channel.c:1628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1628)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_process_startup](https://libssh2.org/libssh2_channel_process_startup.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_201906a64d697ce9"></a>
## `libssh2_channel_read_ex`

libssh2_channel_read_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `stream_id` | `int` | SSH channel data stream identifier, selecting ordinary or extended data such as stderr. † |
| `buf` | `@char` | Destination for bytes read from the selected SSH channel stream. † |
| `buflen` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_channel_read_ex ( LIBSSH2_CHANNEL * channel , int stream_id , char * buf , size_t buflen )
```

**Native result:** `ssize_t`.

**Call shape [`libssh2_channel_read_ex`](../net.lm2#L30110):**

```lm2
net\ssh\libssh2\channel_read_ex(input_channel input_stream_id input_buf input_buflen)
```

<details>
<summary>Details from the library documentation</summary>

Read data from a channel (blocking or non-blocking depending on set state)

When this is done non-blocking, it is important to not return 0 until the
currently read channel is complete. If we read stuff from the wire but it
was no payload data to fill in the buffer with, we MUST make sure to return
LIBSSH2_ERROR_EAGAIN.

This function will first make sure there's a receive window enough to
receive a full buffer's wort of contents. An application may choose to
adjust the receive window more to increase transfer performance.

</details>

**C implementation:** [channel.c:2242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2242)

Source: [channel.c:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2227) · [libssh2.h:938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-938) · [LMX adapter: net.lm2:30098](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30098) · [channel.c:2227](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2227)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_read_ex](https://libssh2.org/libssh2_channel_read_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6aca0076577e2710"></a>
## `libssh2_channel_receive_window_adjust`

libssh2_channel_receive_window_adjust (DEPRECATED, DO NOT USE!)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `adjustment` | `ulong` | Number of bytes by which to increase the peer send allowance in this channel receive window. † |
| `force` | `uchar` | Whether to transmit the window adjustment immediately rather than accumulating it. † |

```c
LIBSSH2_DEPRECATED ( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) LIBSSH2_API unsigned long libssh2_channel_receive_window_adjust ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force )
```

**Native result:** `( 1.1 . 0 , "Use libssh2_channel_receive_window_adjust2()" ) unsigned long`.

**Call form `libssh2_channel_receive_window_adjust`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

<details>
<summary>Details from the library documentation</summary>

Adjust the receive window for a channel by adjustment bytes. If the amount
to be adjusted is less than LIBSSH2_CHANNEL_MINADJUST and force is 0 the
adjustment amount will be queued for a later packet.

Returns the new size of the receive window (as understood by remote end).
Note that it might return EAGAIN too which is highly stupid.

</details>

**C implementation:** [channel.c:1946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1946)

Source: [channel.c:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1934) · [libssh2.h:961](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-961) · [LMX description: systems_libssh2.lmx:128](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-128) · [channel.c:1934](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1934)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_receive_window_adjust](https://libssh2.org/libssh2_channel_receive_window_adjust.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_557b5bc57d5cd720"></a>
## `libssh2_channel_receive_window_adjust2`

libssh2_channel_receive_window_adjust2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `adjustment` | `ulong` | Number of bytes by which to increase the peer send allowance in this channel receive window. † |
| `force` | `uchar` | Whether to transmit the window adjustment immediately rather than accumulating it. † |
| `storewindow` | `@uint` | Receives the resulting channel receive-window size. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_receive_window_adjust2 ( LIBSSH2_CHANNEL * channel , unsigned long adjustment , unsigned char force , unsigned int * storewindow )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_receive_window_adjust2`](../net.lm2#L30180):**

```lm2
net\ssh\libssh2\channel_receive_window_adjust2(input_channel input_adjustment input_force input_storewindow)
```

<details>
<summary>Details from the library documentation</summary>

Adjust the receive window for a channel by adjustment bytes. If the amount
to be adjusted is less than LIBSSH2_CHANNEL_MINADJUST and force is 0 the
adjustment amount will be queued for a later packet.

Stores the new size of the receive window in the data 'window' points to.

Returns the "normal" error code: 0 for success, negative for failure.

</details>

**C implementation:** [channel.c:1979](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1979)

Source: [channel.c:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1967) · [libssh2.h:966](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-966) · [LMX adapter: net.lm2:30167](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30167) · [channel.c:1967](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1967)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_receive_window_adjust2](https://libssh2.org/libssh2_channel_receive_window_adjust2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1a92a97867dee381"></a>
## `libssh2_channel_request_auth_agent`

libssh2_channel_request_auth_agent

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_request_auth_agent ( LIBSSH2_CHANNEL * channel )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_request_auth_agent`](../net.lm2#L31389):**

```lm2
net\ssh\libssh2\channel_request_auth_agent(input_channel)
```

<details>
<summary>Details from the library documentation</summary>

Requests that agent forwarding be enabled for the session. The
request must be sent over a specific channel, which starts the agent
listener on the remote side. Once the channel is closed, the agent
listener continues to exist.

</details>

**C implementation:** [channel.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1222)

Source: [channel.c:1213](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1213) · [libssh2.h:883](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-883) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_request_auth_agent](https://libssh2.org/libssh2_channel_request_auth_agent.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d46838c0bd6285d1"></a>
## `libssh2_channel_request_pty_ex`

libssh2_channel_request_pty_ex Duh... Request a PTY

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `term` | `const: @char` | Terminal type name requested for the remote pseudo-terminal. † |
| `term_len` | `uint` | Length or extent of the data referenced by `term`. † |
| `modes` | `const: @char` | Encoded SSH terminal-mode settings for the remote pseudo-terminal. † |
| `modes_len` | `uint` | Length or extent of the data referenced by `modes`. † |
| `width` | `int` | Requested pseudo-terminal width in columns or height in rows. † |
| `height` | `int` | Requested pseudo-terminal width in columns or height in rows. † |
| `width_px` | `int` | Requested pseudo-terminal width or height in pixels. † |
| `height_px` | `int` | Requested pseudo-terminal width or height in pixels. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_request_pty_ex ( LIBSSH2_CHANNEL * channel , const char * term , unsigned int term_len , const char * modes , unsigned int modes_len , int width , int height , int width_px , int height_px )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_request_pty_ex`](../net.lm2#L29991):**

```lm2
net\ssh\libssh2\channel_request_pty_ex(input_channel input_term input_term_len input_modes input_modes_len input_width input_height input_width_px input_height_px)
```

**C implementation:** [channel.c:1272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1272)

Source: [channel.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1267) · [libssh2.h:885](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-885) · [LMX adapter: net.lm2:29969](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29969) · [channel.c:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1267)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_request_pty_ex](https://libssh2.org/libssh2_channel_request_pty_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b28aafd557264b20"></a>
## `libssh2_channel_request_pty_size_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `width` | `int` | Requested pseudo-terminal width in columns or height in rows. † |
| `height` | `int` | Requested pseudo-terminal width in columns or height in rows. † |
| `width_px` | `int` | Requested pseudo-terminal width or height in pixels. † |
| `height_px` | `int` | Requested pseudo-terminal width or height in pixels. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_request_pty_size_ex ( LIBSSH2_CHANNEL * channel , int width , int height , int width_px , int height_px )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_request_pty_size_ex`](../net.lm2#L30093):**

```lm2
net\ssh\libssh2\channel_request_pty_size_ex(input_channel input_width input_height input_width_px input_height_px)
```

**C implementation:** [channel.c:1348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1348)

Source: [libssh2.h:901](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-901) · [LMX adapter: net.lm2:30080](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30080)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_request_pty_size_ex](https://libssh2.org/libssh2_channel_request_pty_size_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c7dea1e9c895aacf"></a>
## `libssh2_channel_send_eof`

libssh2_channel_send_eof

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_send_eof ( LIBSSH2_CHANNEL * channel )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_send_eof`](../net.lm2#L31395):**

```lm2
net\ssh\libssh2\channel_send_eof(input_channel)
```

<details>
<summary>Details from the library documentation</summary>

Send EOF on channel

</details>

**C implementation:** [channel.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2527)

Source: [channel.c:2521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2521) · [libssh2.h:1042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1042) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_send_eof](https://libssh2.org/libssh2_channel_send_eof.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_076f159eff9774af"></a>
## `libssh2_channel_set_blocking`

libssh2_channel_set_blocking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `blocking` | `int` | Whether the SSH session/channel uses blocking I/O. † |

```c
LIBSSH2_API void libssh2_channel_set_blocking ( LIBSSH2_CHANNEL * channel , int blocking )
```

**Native result:** `void`.

**Call shape [`libssh2_channel_set_blocking`](../net.lm2#L30003):**

```lm2
net\ssh\libssh2\channel_set_blocking(input_channel input_blocking)
```

<a id="worked-capi_076f159eff9774af"></a>
**LMX example · `libssh2_channel_set_blocking`**

Call `channel_set_blocking` only after a settings change.

```lm2
if: settingsChanged
    net\ssh\libssh2\channel_set_blocking(channel blocking)
    settingsChanged := 0
```

The next pass skips the call. Set the flag again when the settings change.

<details>
<summary>Details from the library documentation</summary>

Set a channel's BEHAVIOR blocking on or off. The socket will remain non-
blocking.

</details>

**C implementation:** [channel.c:1657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1657)

Source: [channel.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1650) · [libssh2.h:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-992) · [LMX adapter: net.lm2:29996](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29996) · [channel.c:1650](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1650)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_set_blocking](https://libssh2.org/libssh2_channel_set_blocking.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a893b43d8abf410e"></a>
## `libssh2_channel_setenv_ex`

libssh2_channel_setenv_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `varname` | `const: @char` | Environment-variable name to set in the remote channel session. † |
| `varname_len` | `uint` | Length or extent of the data referenced by `varname`. † |
| `value` | `const: @char` | Environment-variable value to send to the remote session. † |
| `value_len` | `uint` | Length or extent of the data referenced by `value`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_setenv_ex ( LIBSSH2_CHANNEL * channel , const char * varname , unsigned int varname_len , const char * value , unsigned int value_len )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_setenv_ex`](../net.lm2#L29964):**

```lm2
net\ssh\libssh2\channel_setenv_ex(input_channel input_varname input_varname_len input_value input_value_len)
```

<details>
<summary>Details from the library documentation</summary>

Set an environment variable prior to requesting a shell/program/subsystem

</details>

**C implementation:** [channel.c:992](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-992)

Source: [channel.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-986) · [libssh2.h:872](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-872) · [LMX adapter: net.lm2:29950](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29950) · [channel.c:986](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-986)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_setenv_ex](https://libssh2.org/libssh2_channel_setenv_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_617e229cdc8a9574"></a>
## `libssh2_channel_signal_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `signame` | `const: @char` | Signal name to send to the remote channel process. † |
| `signame_len` | `size_t` | Length or extent of the data referenced by `signame`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_signal_ex ( LIBSSH2_CHANNEL * channel , const char * signame , size_t signame_len )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_signal_ex`](../net.lm2#L29927):**

```lm2
net\ssh\libssh2\channel_signal_ex(input_channel input_signame input_signame_len)
```

**C implementation:** [channel.c:3063](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-3063)

Source: [libssh2.h:916](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-916) · [LMX adapter: net.lm2:29918](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29918)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_signal_ex](https://libssh2.org/libssh2_channel_signal_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_bc98da778b57d7d3"></a>
## `libssh2_channel_wait_closed`

libssh2_channel_wait_closed

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_wait_closed ( LIBSSH2_CHANNEL * channel )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_wait_closed`](../net.lm2#L31401):**

```lm2
net\ssh\libssh2\channel_wait_closed(input_channel)
```

<details>
<summary>Details from the library documentation</summary>

Awaiting channel close after EOF

</details>

**C implementation:** [channel.c:2796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2796)

Source: [channel.c:2790](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2790) · [libssh2.h:1046](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1046) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_wait_closed](https://libssh2.org/libssh2_channel_wait_closed.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_f4f7fb14a0a26456"></a>
## `libssh2_channel_wait_eof`

libssh2_channel_wait_eof

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_wait_eof ( LIBSSH2_CHANNEL * channel )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_wait_eof`](../net.lm2#L31407):**

```lm2
net\ssh\libssh2\channel_wait_eof(input_channel)
```

<details>
<summary>Details from the library documentation</summary>

Awaiting channel EOF

</details>

**C implementation:** [channel.c:2635](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2635)

Source: [channel.c:2629](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2629) · [libssh2.h:1044](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1044) · [LMX adapter: net.lm2:31359](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31359)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_wait_eof](https://libssh2.org/libssh2_channel_wait_eof.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_00a091b3db677d48"></a>
## `libssh2_channel_window_read_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `read_avail` | `@ulong` | Receives the number of channel bytes currently available for reading. † |
| `window_size_initial` | `@ulong` | Receives the initially negotiated channel flow-control window size in bytes. † |

**LMX result type:** `ulong`.

```c
LIBSSH2_API unsigned long libssh2_channel_window_read_ex ( LIBSSH2_CHANNEL * channel , unsigned long * read_avail , unsigned long * window_size_initial )
```

**Native result:** `unsigned long`.

**Call shape [`libssh2_channel_window_read_ex`](../net.lm2#L30162):**

```lm2
net\ssh\libssh2\channel_window_read_ex(input_channel input_read_avail input_window_size_initial)
```

**C implementation:** [channel.c:2922](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2922)

Source: [libssh2.h:952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-952) · [LMX adapter: net.lm2:30152](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30152)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_window_read_ex](https://libssh2.org/libssh2_channel_window_read_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_98c75183f8d2440e"></a>
## `libssh2_channel_window_write_ex`

libssh2_channel_window_write_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `window_size_initial` | `@ulong` | Receives the initially negotiated channel flow-control window size in bytes. † |

**LMX result type:** `ulong`.

```c
LIBSSH2_API unsigned long libssh2_channel_window_write_ex ( LIBSSH2_CHANNEL * channel , unsigned long * window_size_initial )
```

**Native result:** `unsigned long`.

**Call shape [`libssh2_channel_window_write_ex`](../net.lm2#L30147):**

```lm2
net\ssh\libssh2\channel_window_write_ex(input_channel input_window_size_initial)
```

<details>
<summary>Details from the library documentation</summary>

Check the status of the write window Returns the number of bytes which may
be safely written on the channel without blocking window_size_initial (if
passed) will be populated with the size of the initial window as defined by
the channel_open request

</details>

**C implementation:** [channel.c:2978](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2978)

Source: [channel.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2969) · [libssh2.h:983](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-983) · [LMX adapter: net.lm2:30138](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30138) · [channel.c:2969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2969)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_window_write_ex](https://libssh2.org/libssh2_channel_window_write_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_33ed26c8697e55d6"></a>
## `libssh2_channel_write_ex`

libssh2_channel_write_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `stream_id` | `int` | SSH channel data stream identifier, selecting ordinary or extended data such as stderr. † |
| `buf` | `const: @char` | Source bytes to send through the selected SSH channel stream. † |
| `buflen` | `size_t` | Length or extent of the data referenced by `buf`. † |

**LMX result type:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_channel_write_ex ( LIBSSH2_CHANNEL * channel , int stream_id , const char * buf , size_t buflen )
```

**Native result:** `ssize_t`.

**Call shape [`libssh2_channel_write_ex`](../net.lm2#L30075):**

```lm2
net\ssh\libssh2\channel_write_ex(input_channel input_stream_id input_buf input_buflen)
```

<details>
<summary>Details from the library documentation</summary>

Send data to a channel

</details>

**C implementation:** [channel.c:2476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2476)

Source: [channel.c:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2470) · [libssh2.h:971](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-971) · [LMX adapter: net.lm2:30063](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30063) · [channel.c:2470](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-2470)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_write_ex](https://libssh2.org/libssh2_channel_write_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_313bc317232d20b7"></a>
## `libssh2_channel_x11_req_ex`

libssh2_channel_x11_req_ex Request X11 forwarding

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `single_connection` | `int` | Whether the X11 forwarding request allows only one connection. † |
| `auth_proto` | `const: @char` | X11 authentication protocol name. † |
| `auth_cookie` | `const: @char` | X11 authentication cookie supplied to forwarded clients. † |
| `screen_number` | `int` | X11 display screen number for forwarding. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_channel_x11_req_ex ( LIBSSH2_CHANNEL * channel , int single_connection , const char * auth_proto , const char * auth_cookie , int screen_number )
```

**Native result:** `int`.

**Call shape [`libssh2_channel_x11_req_ex`](../net.lm2#L30058):**

```lm2
net\ssh\libssh2\channel_x11_req_ex(input_channel input_single_connection input_auth_proto input_auth_cookie input_screen_number)
```

**C implementation:** [channel.c:1504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1504)

Source: [channel.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1499) · [libssh2.h:908](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-908) · [LMX adapter: net.lm2:30044](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30044) · [channel.c:1499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fchannel.c&lang=en#line-1499)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_channel_x11_req_ex](https://libssh2.org/libssh2_channel_x11_req_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d2ae6c00b02086bd"></a>
## `libssh2_crypto_engine`

### Arguments

No arguments.

**LMX result type:** `libssh2_crypto_engine_t`.

```c
LIBSSH2_API libssh2_crypto_engine_t libssh2_crypto_engine ( void )
```

**Native result:** `libssh2_crypto_engine_t`.

**Call shape [`libssh2_crypto_engine`](../net.lm2#L31304):**

```lm2
net\ssh\libssh2\crypto_engine()
```

**C implementation:** [version.c:51](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=en#line-51)

Source: [libssh2.h:1088](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1088) · [LMX adapter: net.lm2:31299](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31299)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_crypto_engine](https://libssh2.org/libssh2_crypto_engine.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1b35217636878d6a"></a>
## `libssh2_exit`

libssh2_exit()

### Arguments

No arguments.

```c
LIBSSH2_API void libssh2_exit ( void )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_exit`](../net.lm2#L31312):**

```lm2
net\ssh\libssh2\exit()
```

<details>
<summary>Details from the library documentation</summary>

Exit the libssh2 functions and free's all memory used internal.

</details>

**C implementation:** [global.c:60](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=en#line-60)

Source: [libssh2.h:616](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-616) · [LMX adapter: net.lm2:31307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31307) · [libssh2.h:621](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-621) · [LMX adapter: net.lm2:31307](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31307) · [sftp.c:302](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-302)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_exit](https://libssh2.org/libssh2_exit.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_09cc2e799c91c792"></a>
## `libssh2_free`

libssh2_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `ptr` | `@` | Memory returned by libssh2 to release with this session allocator. † |

```c
LIBSSH2_API void libssh2_free ( LIBSSH2_SESSION * session , void * ptr )
```

**Native result:** `void`.

**Call shape [`libssh2_free`](../net.lm2#L30903):**

```lm2
net\ssh\libssh2\free(input_session input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

Deallocate memory allocated by earlier call to libssh2 functions.

---- End of Base64 Encoding ----

</details>

**C implementation:** [misc.c:512](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-512)

Source: [misc.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-509) · [libssh2.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-623) · [LMX adapter: net.lm2:30896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30896) · [libssh2.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-628) · [LMX adapter: net.lm2:30896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30896) · [misc.c:509](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-509) · [libssh2.h:623](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-623) · [LMX adapter: net.lm2:30896](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30896)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_free](https://libssh2.org/libssh2_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b29d195275c1b6a0"></a>
## `libssh2_hostkey_hash`

libssh2_hostkey_hash

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `hash_type` | `int` | Hash algorithm selecting the requested host-key fingerprint representation. † |

**LMX result type:** `const: @char`.

```c
LIBSSH2_API const char * libssh2_hostkey_hash ( LIBSSH2_SESSION * session , int hash_type )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_hostkey_hash`](../net.lm2#L30741):**

```lm2
net\ssh\libssh2\hostkey_hash(input_session input_hash_type)
```

<details>
<summary>Details from the library documentation</summary>

Returns hash signature
Returned buffer should NOT be freed
Length of buffer is determined by hash type
i.e. MD5 == 16, SHA1 == 20, SHA256 == 32

</details>

**C implementation:** [hostkey.c:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1392)

Source: [hostkey.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1383) · [libssh2.h:684](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-684) · [LMX adapter: net.lm2:30733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30733) · [sftp.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-178) · [hostkey.c:1383](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1383)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_hostkey_hash](https://libssh2.org/libssh2_hostkey_hash.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d2e2a72555aba9ee"></a>
## `libssh2_init`

libssh2_init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `flags` | `int` | Global library-initialization flags controlling libssh2 setup. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_init ( int flags )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_init`](../net.lm2#L29746):**

```lm2
net\ssh\libssh2\init(input_flags)
```

<details>
<summary>Details from the library documentation</summary>

Initialize the libssh2 functions.  This typically initialize the
crypto library.  It uses a global state, and is not thread safe --
you must make sure this function is not called concurrently.

Flags can be:
0:                              Normal initialize
LIBSSH2_INIT_NO_CRYPTO:         Do not initialize the crypto library (ie.
OPENSSL_add_cipher_algoritms() for OpenSSL

Returns 0 if succeeded, or a negative value for error.

</details>

**C implementation:** [global.c:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fglobal.c&lang=en#line-47)

Source: [libssh2.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-600) · [LMX adapter: net.lm2:29740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29740) · [libssh2.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-614) · [LMX adapter: net.lm2:29740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29740) · [sftp.c:130](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-130) · [libssh2.h:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-600) · [LMX adapter: net.lm2:29740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29740)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_init](https://libssh2.org/libssh2_init.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)

<a id="scenario-more_systems_ssh_known_host"></a>
**Check a host key against known_hosts**

Load one known_hosts line containing an Ed25519 key for example.test. The list is checked locally without an SSH connection.

```lm3
include: "../bindings/net.lm2"
include: "../bindings/standard.lm2"
include: "../bindings/extensions/systems_libssh2.lm2"

MoreSystemsSshKnownHost:
    return: int
    run:
        []char: key := "AAAAC3NzaC1lZDI1NTE5AAAAIAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8g"
        []char: line := "example.test ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIAECAwQFBgcICQoLDA0ODxAREhMUFRYXGBkaGxwdHh8g"
        Standard\assert(net\ssh\libssh2\init(0) = 0)
        @net\ssh\libssh2\LIBSSH2_SESSION: session := SshNative\createSession()
        Standard\assert(session != 0)
        @net\ssh\libssh2\LIBSSH2_KNOWNHOSTS: hosts := net\ssh\libssh2\knownhost_init(session)
        Standard\assert(hosts != 0)
        Standard\assert(net\ssh\libssh2\knownhost_readline(hosts @line[0] Standard\strlen(@line[0]) SshNative\LIBSSH2_KNOWNHOST_FILE_OPENSSH()) = 0)
        int: flags := SshNative\LIBSSH2_KNOWNHOST_TYPE_PLAIN() | SshNative\LIBSSH2_KNOWNHOST_KEYENC_BASE64() | SshNative\LIBSSH2_KNOWNHOST_KEY_ED25519()
        Standard\assert(net\ssh\libssh2\knownhost_check(hosts "example.test" @key[0] Standard\strlen(@key[0]) flags 0) = SshNative\LIBSSH2_KNOWNHOST_CHECK_MATCH())
        Standard\assert(net\ssh\libssh2\knownhost_check(hosts "other.test" @key[0] Standard\strlen(@key[0]) flags 0) = SshNative\LIBSSH2_KNOWNHOST_CHECK_NOTFOUND())
        net\ssh\libssh2\knownhost_free(hosts)
        Standard\assert(net\ssh\libssh2\session_free(session) = 0)
        net\ssh\libssh2\exit()
        Standard\puts("known_hosts: example.test matches; other.test absent")
        return: 0
```

The same host and key match, while a different host name has no entry. Release the known-host collection before the session.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ssh_known_host.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_ssh_known_host.lm3&lang=en&ref=main#line-1)


<a id="method-capi_922b44198dec93cf"></a>
## `libssh2_keepalive_config`

libssh2_keepalive_config()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `want_reply` | `int` | Whether keepalive requests should ask the SSH peer for a reply. † |
| `interval` | `uint` | SSH keepalive interval in seconds. † |

```c
LIBSSH2_API void libssh2_keepalive_config ( LIBSSH2_SESSION * session , int want_reply , unsigned int interval )
```

**Native result:** `void`.

**Call shape [`libssh2_keepalive_config`](../net.lm2#L30858):**

```lm2
net\ssh\libssh2\keepalive_config(input_session input_want_reply input_interval)
```

<details>
<summary>Details from the library documentation</summary>

Set how often keepalive messages should be sent.  WANT_REPLY
indicates whether the keepalive messages should request a response
from the server.  INTERVAL is number of seconds that can pass
without any I/O, use 0 (the default) to disable keepalives.  To
avoid some busy-loop corner-cases, if you specify an interval of 1
it will be treated as 2.

Note that non-blocking applications are responsible for sending the
keepalive messages using libssh2_keepalive_send().

Keep-alive stuff.

</details>

**C implementation:** [keepalive.c:46](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=en#line-46)

Source: [keepalive.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=en#line-43) · [libssh2.h:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1459) · [LMX adapter: net.lm2:30849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30849) · [libssh2.h:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1472) · [LMX adapter: net.lm2:30849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30849) · [keepalive.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=en#line-43) · [libssh2.h:1459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1459) · [LMX adapter: net.lm2:30849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30849)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_keepalive_config](https://libssh2.org/libssh2_keepalive_config.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b3e06160e6e38e7b"></a>
## `libssh2_keepalive_send`

libssh2_keepalive_send()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `seconds_to_next` | `@int` | Receives the seconds until the next keepalive should be sent. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_keepalive_send ( LIBSSH2_SESSION * session , int * seconds_to_next )
```

**Native result:** `int`.

**Call shape [`libssh2_keepalive_send`](../net.lm2#L30930):**

```lm2
net\ssh\libssh2\keepalive_send(input_session input_seconds_to_next)
```

<details>
<summary>Details from the library documentation</summary>

Send a keepalive message if needed.  SECONDS_TO_NEXT indicates how
many seconds you can sleep after this call before you need to call
it again.  Returns 0 on success, or LIBSSH2_ERROR_SOCKET_SEND on
I/O errors.

</details>

**C implementation:** [keepalive.c:58](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkeepalive.c&lang=en#line-58)

Source: [libssh2.h:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1476) · [LMX adapter: net.lm2:30922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30922) · [libssh2.h:1484](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1484) · [LMX adapter: net.lm2:30922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30922) · [libssh2.h:1476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1476) · [LMX adapter: net.lm2:30922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30922)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_keepalive_send](https://libssh2.org/libssh2_keepalive_send.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_25c6910a61a3edcb"></a>
## `libssh2_knownhost_add`

libssh2_knownhost_add

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `salt` | `const: @char` | Salt used with a hashed known-host name. † |
| `key` | `const: @char` | Server host public-key data to store or compare. † |
| `keylen` | `size_t` | Length or extent of the data referenced by `key`. † |
| `typemask` | `int` | Mask describing host-name hashing, key encoding and public-key algorithm. † |
| `store` | `@@struct_libssh2_knownhost` | Receives the known-host entry added or selected by the operation. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_add ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * store )
```

**Native result:** `int`.

**Call shape [`libssh2_knownhost_add`](../net.lm2#L30230):**

```lm2
net\ssh\libssh2\knownhost_add(input_hosts input_host input_salt input_key input_keylen input_typemask input_store)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [knownhost.c:284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-284)

Source: [knownhost.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-261) · [libssh2.h:1158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1158) · [LMX adapter: net.lm2:30212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30212) · [knownhost.c:261](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-261)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_add](https://libssh2.org/libssh2_knownhost_add.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b36be01363a6c0ad"></a>
## `libssh2_knownhost_addc`

libssh2_knownhost_addc()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `salt` | `const: @char` | Salt used with a hashed known-host name. † |
| `key` | `const: @char` | Server host public-key data to store or compare. † |
| `keylen` | `size_t` | Length or extent of the data referenced by `key`. † |
| `comment` | `const: @char` | Comment text attached to the stored known-host entry. † |
| `commentlen` | `size_t` | Length or extent of the data referenced by `comment`. † |
| `typemask` | `int` | Mask describing host-name hashing, key encoding and public-key algorithm. † |
| `store` | `@@struct_libssh2_knownhost` | Receives the known-host entry added or selected by the operation. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_addc ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * salt , const char * key , size_t keylen , const char * comment , size_t commentlen , int typemask , struct libssh2_knownhost * * store )
```

**Native result:** `int`.

**Call shape [`libssh2_knownhost_addc`](../net.lm2#L30207):**

```lm2
net\ssh\libssh2\knownhost_addc(input_hosts input_host input_salt input_key input_keylen input_comment input_commentlen input_typemask input_store)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [knownhost.c:322](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-322)

Source: [knownhost.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-294) · [libssh2.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1164) · [LMX adapter: net.lm2:30185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30185) · [libssh2.h:1192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1192) · [LMX adapter: net.lm2:30185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30185) · [knownhost.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-294) · [libssh2.h:1164](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1164) · [LMX adapter: net.lm2:30185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30185)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_addc](https://libssh2.org/libssh2_knownhost_addc.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_7dabfdfc1ca7606c"></a>
## `libssh2_knownhost_check`

libssh2_knownhost_check()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `key` | `const: @char` | Server host public-key data to store or compare. † |
| `keylen` | `size_t` | Length or extent of the data referenced by `key`. † |
| `typemask` | `int` | Mask describing host-name hashing, key encoding and public-key algorithm. † |
| `knownhost` | `@@struct_libssh2_knownhost` | Receives the matching or conflicting known-host entry found during verification. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_check ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )
```

**Result:** LIBSSH2_KNOWNHOST_CHECK_* values, see below

LIBSSH2_KNOWNHOST_CHECK_FAILURE
LIBSSH2_KNOWNHOST_CHECK_NOTFOUND
LIBSSH2_KNOWNHOST_CHECK_MATCH
LIBSSH2_KNOWNHOST_CHECK_MISMATCH

**Call shape [`libssh2_knownhost_check`](../net.lm2#L30254):**

```lm2
net\ssh\libssh2\knownhost_check(input_hosts input_host input_key input_keylen input_typemask input_knownhost)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [knownhost.c:518](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-518)

Source: [knownhost.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-499) · [libssh2.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1199) · [LMX adapter: net.lm2:30235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30235) · [libssh2.h:1224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1224) · [LMX adapter: net.lm2:30235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30235) · [knownhost.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-499) · [libssh2.h:1199](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1199) · [LMX adapter: net.lm2:30235](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30235)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_check](https://libssh2.org/libssh2_knownhost_check.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4bf9e2b984771692"></a>
## `libssh2_knownhost_checkp`

this function is identital to the above one, but also takes a port argument that allows libssh2 to do a better check

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `host` | `const: @char` | Host name or network address of the peer. † |
| `port` | `int` | Network port number for the endpoint. † |
| `key` | `const: @char` | Server host public-key data to store or compare. † |
| `keylen` | `size_t` | Length or extent of the data referenced by `key`. † |
| `typemask` | `int` | Mask describing host-name hashing, key encoding and public-key algorithm. † |
| `knownhost` | `@@struct_libssh2_knownhost` | Receives the matching or conflicting known-host entry found during verification. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_checkp ( LIBSSH2_KNOWNHOSTS * hosts , const char * host , int port , const char * key , size_t keylen , int typemask , struct libssh2_knownhost * * knownhost )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_knownhost_checkp`](../net.lm2#L30304):**

```lm2
net\ssh\libssh2\knownhost_checkp(input_hosts input_host input_port input_key input_keylen input_typemask input_knownhost)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [knownhost.c:551](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-551)

Source: [knownhost.c:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-527) · [libssh2.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1229) · [LMX adapter: net.lm2:30282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30282) · [libssh2.h:1232](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1232) · [LMX adapter: net.lm2:30282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30282) · [ssh2_exec.c:178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-178) · [knownhost.c:527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-527) · [libssh2.h:1229](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1229) · [LMX adapter: net.lm2:30282](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30282)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_checkp](https://libssh2.org/libssh2_knownhost_checkp.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2bfbf83ba1fdf475"></a>
## `libssh2_knownhost_del`

libssh2_knownhost_del()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `entry` | `@struct_libssh2_knownhost` | Known-host entry used as the enumeration predecessor or selected record for removal/serialization. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_del ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * entry )
```

**Native result:** `int`.

**Call shape [`libssh2_knownhost_del`](../net.lm2#L30352):**

```lm2
net\ssh\libssh2\knownhost_del(input_hosts input_entry)
```

<details>
<summary>Details from the library documentation</summary>

Remove a host from the collection of known hosts. The 'entry' struct is
retrieved by a call to libssh2_knownhost_check().

libssh2_knownhost_del

Remove a host from the collection of known hosts.

</details>

**C implementation:** [knownhost.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-569)

Source: [knownhost.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-562) · [libssh2.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1238) · [LMX adapter: net.lm2:30343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30343) · [libssh2.h:1246](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1246) · [LMX adapter: net.lm2:30343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30343) · [knownhost.c:562](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-562) · [libssh2.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1238) · [LMX adapter: net.lm2:30343](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30343)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_del](https://libssh2.org/libssh2_knownhost_del.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_16a9392296e547b5"></a>
## `libssh2_knownhost_free`

libssh2_knownhost_free()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |

```c
LIBSSH2_API void libssh2_knownhost_free ( LIBSSH2_KNOWNHOSTS * hosts )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_knownhost_free`](../net.lm2#L31417):**

```lm2
net\ssh\libssh2\knownhost_free(input_hosts)
```

<details>
<summary>Details from the library documentation</summary>

Free an entire collection of known hosts.

libssh2_knownhost_free

Free an entire collection of known hosts.

</details>

**C implementation:** [knownhost.c:602](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-602)

Source: [knownhost.c:595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-595) · [libssh2.h:1249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1249) · [LMX adapter: net.lm2:31412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31412) · [libssh2.h:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1256) · [LMX adapter: net.lm2:31412](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31412) · [ssh2_exec.c:197](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-197)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_free](https://libssh2.org/libssh2_knownhost_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_df235e6d19d02f1c"></a>
## `libssh2_knownhost_get`

libssh2_knownhost_get()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `store` | `@@struct_libssh2_knownhost` | Receives the known-host entry added or selected by the operation. † |
| `prev` | `@struct_libssh2_knownhost` | Known-host entry used as the enumeration predecessor or selected record for removal/serialization. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_get ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * * store , struct libssh2_knownhost * prev )
```

**Result:** 0 if a fine host was stored in 'store'
1 if end of hosts
[negative] on errors

**Call shape [`libssh2_knownhost_get`](../net.lm2#L30338):**

```lm2
net\ssh\libssh2\knownhost_get(input_hosts input_store input_prev)
```

<details>
<summary>Details from the library documentation</summary>

Traverse the internal list of known hosts. Pass NULL to 'prev' to get
the first one. Or pass a pointer to the previously returned one to get the
next.

libssh2_knownhost_get

Traverse the internal list of known hosts. Pass NULL to 'prev' to get
the first one.

</details>

**C implementation:** [knownhost.c:1257](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1257)

Source: [knownhost.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1245) · [libssh2.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1319) · [LMX adapter: net.lm2:30326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30326) · [libssh2.h:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1332) · [LMX adapter: net.lm2:30326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30326) · [knownhost.c:1245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1245) · [libssh2.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1319) · [LMX adapter: net.lm2:30326](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30326)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_get](https://libssh2.org/libssh2_knownhost_get.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6c838e22d303555a"></a>
## `libssh2_knownhost_init`

libssh2_knownhost_init()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `@LIBSSH2_KNOWNHOSTS`.

```c
LIBSSH2_API LIBSSH2_KNOWNHOSTS * libssh2_knownhost_init ( LIBSSH2_SESSION * session )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_knownhost_init`](../net.lm2#L31532):**

```lm2
net\ssh\libssh2\knownhost_init(input_session)
```

<details>
<summary>Details from the library documentation</summary>

Init a collection of known hosts. Returns the pointer to a collection.

libssh2_knownhost_init

Init a collection of known hosts. Returns the pointer to a collection.

</details>

**C implementation:** [knownhost.c:94](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-94)

Source: [knownhost.c:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-87) · [libssh2.h:1103](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1103) · [LMX adapter: net.lm2:31526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31526) · [libssh2.h:1110](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1110) · [LMX adapter: net.lm2:31526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31526) · [ssh2_exec.c:161](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-161)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_init](https://libssh2.org/libssh2_knownhost_init.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_fb03d0be8dc139a2"></a>
## `libssh2_knownhost_readfile`

libssh2_knownhost_readfile()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `int` | Known-host file format selector, such as OpenSSH. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_readfile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_knownhost_readfile`](../net.lm2#L30269):**

```lm2
net\ssh\libssh2\knownhost_readfile(input_hosts input_filename input_type)
```

<details>
<summary>Details from the library documentation</summary>

Add hosts+key pairs from a given file.

Returns a negative value for error or number of successfully added hosts.

This implementation currently only knows one 'type' (openssh), all others
are reserved for future use.

libssh2_knownhost_readfile

Read hosts+key pairs from a given file.

Returns a negative value for error or number of successfully added hosts.

</details>

**C implementation:** [knownhost.c:960](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-960)

Source: [knownhost.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-950) · [libssh2.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1270) · [LMX adapter: net.lm2:30259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30259) · [libssh2.h:1284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1284) · [LMX adapter: net.lm2:30259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30259) · [ssh2_exec.c:168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-168) · [knownhost.c:950](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-950) · [libssh2.h:1270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1270) · [LMX adapter: net.lm2:30259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_readfile](https://libssh2.org/libssh2_knownhost_readfile.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3d2af56b34609659"></a>
## `libssh2_knownhost_readline`

libssh2_knownhost_readline()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `line` | `const: @char` | One serialized known-host record to parse. † |
| `len` | `size_t` | Length of the known-host input line in bytes. † |
| `type` | `int` | Known-host file format selector, such as OpenSSH. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_readline ( LIBSSH2_KNOWNHOSTS * hosts , const char * line , size_t len , int type )
```

**Native result:** `int`.

**Call shape [`libssh2_knownhost_readline`](../net.lm2#L30321):**

```lm2
net\ssh\libssh2\knownhost_readline(input_hosts input_line input_len input_type)
```

<details>
<summary>Details from the library documentation</summary>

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

</details>

**C implementation:** [knownhost.c:879](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-879)

Source: [knownhost.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-850) · [libssh2.h:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1258) · [LMX adapter: net.lm2:30309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30309) · [libssh2.h:1267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1267) · [LMX adapter: net.lm2:30309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30309) · [knownhost.c:850](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-850) · [libssh2.h:1258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1258) · [LMX adapter: net.lm2:30309](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30309)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_readline](https://libssh2.org/libssh2_knownhost_readline.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2c138bfd0cd9a675"></a>
## `libssh2_knownhost_writefile`

libssh2_knownhost_writefile()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `type` | `int` | Known-host file format selector, such as OpenSSH. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_writefile ( LIBSSH2_KNOWNHOSTS * hosts , const char * filename , int type )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_knownhost_writefile`](../net.lm2#L30277):**

```lm2
net\ssh\libssh2\knownhost_writefile(input_hosts input_filename input_type)
```

<details>
<summary>Details from the library documentation</summary>

Write hosts+key pairs to a given file.

This implementation currently only knows one 'type' (openssh), all others
are reserved for future use.

libssh2_knownhost_writefile

Write hosts+key pairs to the given file.

</details>

**C implementation:** [knownhost.c:1200](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1200)

Source: [knownhost.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1194) · [libssh2.h:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1306) · [LMX adapter: net.lm2:30259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30259) · [libssh2.h:1316](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1316) · [LMX adapter: net.lm2:30259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30259) · [ssh2_exec.c:172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-172) · [knownhost.c:1194](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1194) · [libssh2.h:1306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1306) · [LMX adapter: net.lm2:30259](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30259)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_writefile](https://libssh2.org/libssh2_knownhost_writefile.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_959f615e4685c70b"></a>
## `libssh2_knownhost_writeline`

libssh2_knownhost_writeline()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hosts` | `@LIBSSH2_KNOWNHOSTS` | Collection of known SSH host keys. † |
| `known` | `@struct_libssh2_knownhost` | Known-host entry used as the enumeration predecessor or selected record for removal/serialization. † |
| `buffer` | `@char` | Destination for the serialized known-host line. † |
| `buflen` | `size_t` | Capacity of the output line buffer in bytes. † |
| `outlen` | `@size_t` | the amount of written data |
| `type` | `int` | Known-host file format selector, such as OpenSSH. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_knownhost_writeline ( LIBSSH2_KNOWNHOSTS * hosts , struct libssh2_knownhost * known , char * buffer , size_t buflen , size_t * outlen , int type )
```

**Native result:** `int`.

**Call shape [`libssh2_knownhost_writeline`](../net.lm2#L30374):**

```lm2
net\ssh\libssh2\knownhost_writeline(input_hosts input_known input_buffer input_buflen input_outlen input_type)
```

<details>
<summary>Details from the library documentation</summary>

Ask libssh2 to convert a known host to an output line for storage.

Note that this function returns LIBSSH2_ERROR_BUFFER_TOO_SMALL if the given
output buffer is too small to hold the desired output.

This implementation currently only knows one 'type' (openssh), all others
are reserved for future use.

</details>

**C implementation:** [knownhost.c:1177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fknownhost.c&lang=en#line-1177)

Source: [libssh2.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1287) · [LMX adapter: net.lm2:30357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30357) · [libssh2.h:1300](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1300) · [LMX adapter: net.lm2:30357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30357) · [libssh2.h:1287](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1287) · [LMX adapter: net.lm2:30357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30357) · [libssh2.h:1303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1303) · [LMX adapter: net.lm2:30357](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30357)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_knownhost_writeline](https://libssh2.org/libssh2_knownhost_writeline.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_11a50de4e7a9fece"></a>
## `libssh2_poll`

libssh2_poll

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `fds` | `@LIBSSH2_POLLFD` | Descriptor records containing SSH channels/listeners or sockets, requested events and returned readiness bits. † |
| `nfds` | `uint` | Number of entries in `fds`. † |
| `timeout` | `long` | Maximum poll wait in milliseconds. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_poll ( LIBSSH2_POLLFD * fds , unsigned int nfds , long timeout )
```

**Native result:** `int`.

**Call shape [`libssh2_poll`](../net.lm2#L30390):**

```lm2
net\ssh\libssh2\poll(input_fds input_nfds input_timeout)
```

<details>
<summary>Details from the library documentation</summary>

Poll sockets, channels, and listeners for activity

</details>

**C implementation:** [session.c:1596](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1596)

Source: [session.c:1590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1590) · [libssh2.h:820](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-820) · [LMX adapter: net.lm2:30379](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30379) · [session.c:1590](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1590)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_poll](https://libssh2.org/libssh2_poll.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_ced40319b1b973c0"></a>
## `libssh2_poll_channel_read`

libssh2_poll_channel_read

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `channel` | `@LIBSSH2_CHANNEL` | Logical channel within an SSH session. † |
| `extended` | `int` | Selects polling of extended channel data instead of the ordinary data stream. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_poll_channel_read ( LIBSSH2_CHANNEL * channel , int extended )
```

**Native result:** `int`.

**Call shape [`libssh2_poll_channel_read`](../net.lm2#L30015):**

```lm2
net\ssh\libssh2\poll_channel_read(input_channel input_extended)
```

<details>
<summary>Details from the library documentation</summary>

Returns 0 if no data is waiting on channel,
non-0 if data is available

</details>

**C implementation:** [session.c:1532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1532)

Source: [session.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1525) · [libssh2.h:948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-948) · [LMX adapter: net.lm2:30007](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30007) · [session.c:1525](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1525)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Event-driven programming](https://en.wikipedia.org/wiki/Event-driven_programming) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_poll_channel_read](https://libssh2.org/libssh2_poll_channel_read.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_c8fc0a4d736106dd"></a>
## `libssh2_publickey_add_ex`

libssh2_publickey_add_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | SSH public-key subsystem state used to register, remove and enumerate server-side public keys. † |
| `name` | `const: @uchar` | SSH public-key algorithm name associated with the key blob. † |
| `name_len` | `ulong` | Length or extent of the data referenced by `name`. † |
| `blob` | `const: @uchar` | Encoded public-key data to register or remove on the server. † |
| `blob_len` | `ulong` | Length or extent of the data referenced by `blob`. † |
| `overwrite` | `char` | Whether an existing matching server-side key may be replaced. † |
| `num_attrs` | `ulong` | Number of entries in `attrs`. † |
| `attrs` | `const: @[]libssh2_publickey_attribute` | Attribute records containing names, values and mandatory flags for the public-key registration. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_publickey_add_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len , char overwrite , unsigned long num_attrs , const libssh2_publickey_attribute attrs [ ] )
```

**Native result:** `int`.

**Call shape [`libssh2_publickey_add_ex`](../net.lm2#L30417):**

```lm2
net\ssh\libssh2\publickey_add_ex(input_pkey input_name input_name_len input_blob input_blob_len input_overwrite input_num_attrs input_attrs)
```

<details>
<summary>Details from the library documentation</summary>

Add a new public key entry

</details>

**C implementation:** [publickey.c:589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-589)

Source: [publickey.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-583) · [libssh2_publickey.h:90](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-90) · [LMX adapter: net.lm2:30395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30395) · [publickey.c:583](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-583)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_add_ex](https://libssh2.org/libssh2_publickey_add_ex.html) · [C source: libssh2_publickey.h:90 (libssh2: libssh2_publickey_add_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-90) · [LMX adapter: net.lm2:30395](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30395)


<a id="method-capi_46bcbc15085bfab4"></a>
## `libssh2_publickey_init`

Publickey Subsystem

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `@LIBSSH2_PUBLICKEY`.

```c
LIBSSH2_API LIBSSH2_PUBLICKEY * libssh2_publickey_init ( LIBSSH2_SESSION * session )
```

**Native result:** `LIBSSH2_PUBLICKEY *`.

**Call shape [`libssh2_publickey_init`](../net.lm2#L31542):**

```lm2
net\ssh\libssh2\publickey_init(input_session)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_publickey_init

Startup the publickey subsystem

</details>

**C implementation:** [publickey.c:572](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-572)

Source: [publickey.c:566](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-566) · [libssh2_publickey.h:85](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-85) · [LMX adapter: net.lm2:31536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31536) · [libssh2_publickey.h:87](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-87) · [LMX adapter: net.lm2:31536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31536)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_init](https://libssh2.org/libssh2_publickey_init.html) · [C source: libssh2_publickey.h:87 (libssh2: libssh2_publickey_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-87) · [LMX adapter: net.lm2:31536](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31536)


<a id="method-capi_b5dba35622047202"></a>
## `libssh2_publickey_list_fetch`

libssh2_publickey_list_fetch Fetch a list of supported public key from a server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | SSH public-key subsystem state used to register, remove and enumerate server-side public keys. † |
| `num_keys` | `@ulong` | Receives the number of public-key records returned by the server. † |
| `pkey_list` | `@@libssh2_publickey_list` | Receives the array of server public keys and their attributes. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_publickey_list_fetch ( LIBSSH2_PUBLICKEY * pkey , unsigned long * num_keys , libssh2_publickey_list * * pkey_list )
```

**Native result:** `int`.

**Call shape [`libssh2_publickey_list_fetch`](../net.lm2#L30467):**

```lm2
net\ssh\libssh2\publickey_list_fetch(input_pkey input_num_keys input_pkey_list)
```

**C implementation:** [publickey.c:822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-822)

Source: [publickey.c:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-818) · [libssh2_publickey.h:115](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-115) · [LMX adapter: net.lm2:30456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30456) · [publickey.c:818](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-818)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_list_fetch](https://libssh2.org/libssh2_publickey_list_fetch.html) · [C source: libssh2_publickey.h:115 (libssh2: libssh2_publickey_list_fetch)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-115) · [LMX adapter: net.lm2:30456](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30456)


<a id="method-capi_12c83ff6bd789d63"></a>
## `libssh2_publickey_list_free`

libssh2_publickey_list_free Free a previously fetched list of public keys

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | SSH public-key subsystem state used to register, remove and enumerate server-side public keys. † |
| `pkey_list` | `@libssh2_publickey_list` | Previously fetched public-key list whose storage is to be released. † |

```c
LIBSSH2_API void libssh2_publickey_list_free ( LIBSSH2_PUBLICKEY * pkey , libssh2_publickey_list * pkey_list )
```

**Native result:** `void`.

**Call shape [`libssh2_publickey_list_free`](../net.lm2#L30451):**

```lm2
net\ssh\libssh2\publickey_list_free(input_pkey input_pkey_list)
```

**C implementation:** [publickey.c:1222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1222)

Source: [publickey.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1218) · [libssh2_publickey.h:119](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-119) · [LMX adapter: net.lm2:30443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30443) · [publickey.c:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1218)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_list_free](https://libssh2.org/libssh2_publickey_list_free.html) · [C source: libssh2_publickey.h:119 (libssh2: libssh2_publickey_list_free)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-119) · [LMX adapter: net.lm2:30443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30443)


<a id="method-capi_787cf16e0a8d3973"></a>
## `libssh2_publickey_remove_ex`

libssh2_publickey_remove_ex Remove an existing publickey so that authentication can no longer be performed using it

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | SSH public-key subsystem state used to register, remove and enumerate server-side public keys. † |
| `name` | `const: @uchar` | SSH public-key algorithm name associated with the key blob. † |
| `name_len` | `ulong` | Length or extent of the data referenced by `name`. † |
| `blob` | `const: @uchar` | Encoded public-key data to register or remove on the server. † |
| `blob_len` | `ulong` | Length or extent of the data referenced by `blob`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_publickey_remove_ex ( LIBSSH2_PUBLICKEY * pkey , const unsigned char * name , unsigned long name_len , const unsigned char * blob , unsigned long blob_len )
```

**Native result:** `int`.

**Call shape [`libssh2_publickey_remove_ex`](../net.lm2#L30438):**

```lm2
net\ssh\libssh2\publickey_remove_ex(input_pkey input_name input_name_len input_blob input_blob_len)
```

**C implementation:** [publickey.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-737)

Source: [publickey.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-732) · [libssh2_publickey.h:104](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-104) · [LMX adapter: net.lm2:30422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30422) · [publickey.c:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-732)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_remove_ex](https://libssh2.org/libssh2_publickey_remove_ex.html) · [C source: libssh2_publickey.h:104 (libssh2: libssh2_publickey_remove_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-104) · [LMX adapter: net.lm2:30422](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30422)


<a id="method-capi_4a312f4dbe0b3300"></a>
## `libssh2_publickey_shutdown`

libssh2_publickey_shutdown Shutdown the publickey subsystem

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `pkey` | `@LIBSSH2_PUBLICKEY` | SSH public-key subsystem state used to register, remove and enumerate server-side public keys. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_publickey_shutdown ( LIBSSH2_PUBLICKEY * pkey )
```

**Native result:** `int`.

**Call shape [`libssh2_publickey_shutdown`](../net.lm2#L31450):**

```lm2
net\ssh\libssh2\publickey_shutdown(input_pkey)
```

<a id="worked-capi_4a312f4dbe0b3300"></a>
**LMX example · `libssh2_publickey_shutdown`**

Compare the result of `publickey_shutdown` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\publickey_shutdown(pkey)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [publickey.c:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1248)

Source: [publickey.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1244) · [libssh2_publickey.h:122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-122) · [LMX adapter: net.lm2:31443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31443) · [publickey.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fpublickey.c&lang=en#line-1244)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_publickey_shutdown](https://libssh2.org/libssh2_publickey_shutdown.html) · [C source: libssh2_publickey.h:122 (libssh2: libssh2_publickey_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_publickey.h&lang=en#line-122) · [LMX adapter: net.lm2:31443](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31443)


<a id="method-capi_f28f18025ebd8d5b"></a>
## `libssh2_scp_recv`

libssh2_scp_recv

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `sb` | `@struct_stat` | Receives metadata of the remote file announced by the SCP sender. † |

```c
LIBSSH2_DEPRECATED ( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv ( LIBSSH2_SESSION * session , const char * path , struct stat * sb )
```

**Native result:** `( 1.7 . 0 , "Use libssh2_scp_recv2()" ) LIBSSH2_CHANNEL *`.

**Call form `libssh2_scp_recv`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

<details>
<summary>Details from the library documentation</summary>

DEPRECATED

Open a channel and request a remote file via SCP.  This receives files
larger than 2 GB, but is unable to report the proper size on platforms
where the st_size member of struct stat is limited to 2 GB (e.g. windows).

</details>

**C implementation:** [scp.c:807](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-807)

Source: [scp.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-796) · [libssh2.h:1051](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1051) · [LMX description: systems_libssh2.lmx:185](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-185) · [scp.c:796](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-796)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_recv](https://libssh2.org/libssh2_scp_recv.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_10b582d6f0c5d488"></a>
## `libssh2_scp_recv2`

Use libssh2_scp_recv2() for large (> 2GB) file support on windows

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `sb` | `@libssh2_struct_stat` | Receives metadata of the remote file announced by the SCP sender. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_recv2 ( LIBSSH2_SESSION * session , const char * path , libssh2_struct_stat * sb )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_scp_recv2`](../net.lm2#L30592):**

```lm2
net\ssh\libssh2\scp_recv2(input_session input_path input_sb)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_scp_recv2

Open a channel and request a remote file via SCP.  This supports files > 2GB
on platforms that support it.

</details>

**C implementation:** [scp.c:842](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-842)

Source: [scp.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-834) · [libssh2.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1055) · [LMX adapter: net.lm2:30582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30582) · [libssh2.h:1056](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1056) · [LMX adapter: net.lm2:30582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30582) · [scp.c:834](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-834) · [libssh2.h:1055](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1055) · [LMX adapter: net.lm2:30582](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30582)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_recv2](https://libssh2.org/libssh2_scp_recv2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_f7c5ff43bfaa6a6e"></a>
## `libssh2_scp_send64`

libssh2_scp_send64

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mode` | `int` | POSIX permission bits to assign to the transferred remote file. † |
| `size` | `libssh2_int64_t` | Total file-content size advertised to the SCP receiver, in bytes. † |
| `mtime` | `time_t` | File modification time to send in the SCP timestamp record, in Unix seconds. † |
| `atime` | `time_t` | File access time to send in the SCP timestamp record, in Unix seconds. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send64 ( LIBSSH2_SESSION * session , const char * path , int mode , libssh2_int64_t size , time_t mtime , time_t atime )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_scp_send64`](../net.lm2#L30537):**

```lm2
net\ssh\libssh2\scp_send64(input_session input_path input_mode input_size input_mtime input_atime)
```

<details>
<summary>Details from the library documentation</summary>

Send a file using SCP

</details>

**C implementation:** [scp.c:1178](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1178)

Source: [scp.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1172) · [libssh2.h:1064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1064) · [LMX adapter: net.lm2:30521](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30521) · [scp.c:1172](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1172)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_send64](https://libssh2.org/libssh2_scp_send64.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_bdd56adb547cf008"></a>
## `libssh2_scp_send_ex`

libssh2_scp_send_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `mode` | `int` | POSIX permission bits to assign to the transferred remote file. † |
| `size` | `size_t` | Total file-content size advertised to the SCP receiver, in bytes. † |
| `mtime` | `long` | File modification time to send in the SCP timestamp record, in Unix seconds. † |
| `atime` | `long` | File access time to send in the SCP timestamp record, in Unix seconds. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_scp_send_ex ( LIBSSH2_SESSION * session , const char * path , int mode , size_t size , long mtime , long atime )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_scp_send_ex`](../net.lm2#L30577):**

```lm2
net\ssh\libssh2\scp_send_ex(input_session input_path input_mode input_size input_mtime input_atime)
```

<details>
<summary>Details from the library documentation</summary>

Send a file using SCP. Old API.

</details>

**C implementation:** [scp.c:1162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1162)

Source: [scp.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1156) · [libssh2.h:1059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1059) · [LMX adapter: net.lm2:30561](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30561) · [scp.c:1156](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fscp.c&lang=en#line-1156)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Secure copy protocol](https://en.wikipedia.org/wiki/Secure_copy_protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_scp_send_ex](https://libssh2.org/libssh2_scp_send_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_47aa38ff0fa10c0f"></a>
## `libssh2_session_abstract`

libssh2_session_abstract Retrieve a pointer to the abstract property

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `@@`.

```c
LIBSSH2_API void * * libssh2_session_abstract ( LIBSSH2_SESSION * session )
```

**Native result:** `void * *`.

**Call shape [`libssh2_session_abstract`](../net.lm2#L31562):**

```lm2
net\ssh\libssh2\session_abstract(input_session)
```

**C implementation:** [session.c:1327](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1327)

Source: [session.c:1323](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1323) · [libssh2.h:651](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-651) · [LMX adapter: net.lm2:31556](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31556)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_abstract](https://libssh2.org/libssh2_session_abstract.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6e6338cbe1ee54d4"></a>
## `libssh2_session_banner_get`

libssh2_session_banner_get Get the remote banner (server ID string)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `const: @char`.

```c
LIBSSH2_API const char * libssh2_session_banner_get ( LIBSSH2_SESSION * session )
```

**Native result:** `const char *`.

**Call shape [`libssh2_session_banner_get`](../net.lm2#L31461):**

```lm2
net\ssh\libssh2\session_banner_get(input_session)
```

<a id="worked-capi_6e6338cbe1ee54d4"></a>
**LMX example · `libssh2_session_banner_get`**

Save the address returned by `session_banner_get` and check it before accessing the data.

```lm2
const: @char: address := net\ssh\libssh2\session_banner_get(session)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [session.c:1948](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1948)

Source: [session.c:1943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1943) · [libssh2.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-706) · [LMX adapter: net.lm2:31455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31455)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_banner_get](https://libssh2.org/libssh2_session_banner_get.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d49326b6895bfa61"></a>
## `libssh2_session_banner_set`

libssh2_session_banner_set Set the local banner to use in the server handshake.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `banner` | `const: @char` | SSH identification or authentication-banner text set or returned by this operation. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_banner_set ( LIBSSH2_SESSION * session , const char * banner )
```

**Native result:** `int`.

**Call shape [`libssh2_session_banner_set`](../net.lm2#L30480):**

```lm2
net\ssh\libssh2\session_banner_set(input_session input_banner)
```

<a id="worked-capi_d49326b6895bfa61"></a>
**LMX example · `libssh2_session_banner_set`**

Compare the result of `session_banner_set` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\session_banner_set(session banner)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [session.c:390](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-390)

Source: [session.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-386) · [libssh2.h:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-662) · [LMX adapter: net.lm2:30472](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30472) · [session.c:386](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-386)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_banner_set](https://libssh2.org/libssh2_session_banner_set.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_155648a6f97585a5"></a>
## `libssh2_session_block_directions`

libssh2_session_block_directions

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_block_directions ( LIBSSH2_SESSION * session )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_block_directions`](../net.lm2#L31471):**

```lm2
net\ssh\libssh2\session_block_directions(input_session)
```

<details>
<summary>Details from the library documentation</summary>

Get blocked direction when a function returns LIBSSH2_ERROR_EAGAIN
Returns LIBSSH2_SOCKET_BLOCK_INBOUND if recv() blocked
or LIBSSH2_SOCKET_BLOCK_OUTBOUND if send() blocked

</details>

**C implementation:** [session.c:1938](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1938)

Source: [session.c:1930](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1930) · [libssh2.h:702](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-702) · [LMX adapter: net.lm2:31465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31465) · [sftp_nonblock.c:78](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp_nonblock.c&lang=en#line-78)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_block_directions](https://libssh2.org/libssh2_session_block_directions.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d434939f4decbffd"></a>
## `libssh2_session_callback_set`

'type cast': from function pointer to data pointer

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `cbtype` | `int` | Session callback category to install or replace. † |
| `callback` | `@` | Callback function implementing the selected session callback category. † |

```c
LIBSSH2_DEPRECATED ( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) LIBSSH2_API void * libssh2_session_callback_set ( LIBSSH2_SESSION * session , int cbtype , void * callback )
```

**Native result:** `( 1.11 . 1 , "Use libssh2_session_callback_set2()" ) void *`.

**Call form `libssh2_session_callback_set`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

**C implementation:** [session.c:576](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-576)

Source: [session.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-569) · [libssh2.h:660](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-660) · [LMX description: systems_libssh2.lmx:194](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-194) · [session.c:569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-569)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_callback_set](https://libssh2.org/libssh2_session_callback_set.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_41d2708655d39350"></a>
## `libssh2_session_callback_set2`

libssh2_session_callback_set2

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `cbtype` | `int` | Session callback category to install or replace. † |
| `callback` | `@libssh2_cb_generic` | Callback function implementing the selected session callback category. † |

**LMX result type:** `@libssh2_cb_generic`.

```c
LIBSSH2_API libssh2_cb_generic * libssh2_session_callback_set2 ( LIBSSH2_SESSION * session , int cbtype , libssh2_cb_generic * callback )
```

**Native result:** `libssh2_cb_generic *`.

**Call shape [`libssh2_session_callback_set2`](../net.lm2#L30844):**

```lm2
net\ssh\libssh2\session_callback_set2(input_session input_cbtype input_callback)
```

<details>
<summary>Details from the library documentation</summary>

Set (or reset) a callback function
Returns the prior address

</details>

**C implementation:** [session.c:492](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-492)

Source: [session.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-485) · [libssh2.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-656) · [LMX adapter: net.lm2:30834](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30834) · [session.c:485](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-485)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_callback_set2](https://libssh2.org/libssh2_session_callback_set2.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b2a6c5a7294a0702"></a>
## `libssh2_session_disconnect_ex`

libssh2_session_disconnect_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `reason` | `int` | SSH disconnect reason code sent to the peer. † |
| `description` | `const: @char` | Human-readable SSH disconnect explanation sent to the peer. † |
| `lang` | `const: @char` | Language tag for the disconnect explanation. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_disconnect_ex ( LIBSSH2_SESSION * session , int reason , const char * description , const char * lang )
```

**Native result:** `int`.

**Call shape [`libssh2_session_disconnect_ex`](../net.lm2#L30799):**

```lm2
net\ssh\libssh2\session_disconnect_ex(input_session input_reason input_description input_lang)
```

**C implementation:** [session.c:1244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1244)

Source: [session.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1240) · [libssh2.h:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-674) · [LMX adapter: net.lm2:30787](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30787) · [session.c:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1240)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_disconnect_ex](https://libssh2.org/libssh2_session_disconnect_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b1ea56fab3b87cda"></a>
## `libssh2_session_flag`

libssh2_session_flag

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `flag` | `int` | Session behaviour flag whose value is being changed. † |
| `value` | `int` | New Boolean setting for the selected session behaviour flag. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_flag ( LIBSSH2_SESSION * session , int flag , int value )
```

**Native result:** `int`.

**Call shape [`libssh2_session_flag`](../net.lm2#L30829):**

```lm2
net\ssh\libssh2\session_flag(input_session input_flag input_value)
```

<details>
<summary>Details from the library documentation</summary>

Set/Get session flags

Return error code.

</details>

**C implementation:** [session.c:1421](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1421)

Source: [session.c:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1414) · [libssh2.h:704](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-704) · [LMX adapter: net.lm2:30819](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30819) · [session.c:1414](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1414)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_flag](https://libssh2.org/libssh2_session_flag.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b648ae195fcbd073"></a>
## `libssh2_session_free`

libssh2_session_free

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_free ( LIBSSH2_SESSION * session )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_free`](../net.lm2#L31477):**

```lm2
net\ssh\libssh2\session_free(input_session)
```

<a id="worked-capi_b648ae195fcbd073"></a>
**LMX example · `libssh2_session_free`**

Compare the result of `session_free` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\session_free(session)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

<details>
<summary>Details from the library documentation</summary>

Frees the memory allocated to the session
Also closes and frees any channels attached to this session

</details>

**C implementation:** [session.c:1176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1176)

Source: [session.c:1169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1169) · [libssh2.h:682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-682) · [LMX adapter: net.lm2:31465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31465) · [sftp.c:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-292)

**Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_free](https://libssh2.org/libssh2_session_free.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_a6a231b558cfc21e"></a>
## `libssh2_session_get_blocking`

libssh2_session_get_blocking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_get_blocking ( LIBSSH2_SESSION * session )
```

**Native result:** `int`.

**Call shape [`libssh2_session_get_blocking`](../net.lm2#L31483):**

```lm2
net\ssh\libssh2\session_get_blocking(input_session)
```

<details>
<summary>Details from the library documentation</summary>

Returns a session's blocking mode on or off

</details>

**C implementation:** [session.c:1474](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1474)

Source: [session.c:1469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1469) · [libssh2.h:990](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-990) · [LMX adapter: net.lm2:31465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31465)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_get_blocking](https://libssh2.org/libssh2_session_get_blocking.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4b844768fb82112d"></a>
## `libssh2_session_get_read_timeout`

libssh2_session_get_read_timeout

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `long`.

```c
LIBSSH2_API long libssh2_session_get_read_timeout ( LIBSSH2_SESSION * session )
```

**Native result:** `long`.

**Call shape [`libssh2_session_get_read_timeout`](../net.lm2#L31506):**

```lm2
net\ssh\libssh2\session_get_read_timeout(input_session)
```

<details>
<summary>Details from the library documentation</summary>

Returns a session's timeout. Default is 60 seconds.

</details>

**C implementation:** [session.c:1520](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1520)

Source: [session.c:1515](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1515) · [libssh2.h:1001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1001) · [LMX adapter: net.lm2:31500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31500)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_get_read_timeout](https://libssh2.org/libssh2_session_get_read_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_9804452fd85ac2ba"></a>
## `libssh2_session_get_timeout`

libssh2_session_get_timeout

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `long`.

```c
LIBSSH2_API long libssh2_session_get_timeout ( LIBSSH2_SESSION * session )
```

**Native result:** `long`.

**Call shape [`libssh2_session_get_timeout`](../net.lm2#L31512):**

```lm2
net\ssh\libssh2\session_get_timeout(input_session)
```

<details>
<summary>Details from the library documentation</summary>

Returns a session's timeout, or 0 if disabled

</details>

**C implementation:** [session.c:1496](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1496)

Source: [session.c:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1491) · [libssh2.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-997) · [LMX adapter: net.lm2:31500](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31500)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_get_timeout](https://libssh2.org/libssh2_session_get_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_0f77e79cdd32c328"></a>
## `libssh2_session_handshake`

libssh2_session_handshake

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | LIBSSH2_SESSION struct allocated and owned by the calling program |
| `sock` | `libssh2_socket_t` | *must* be populated with an opened and connected socket. |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_handshake ( LIBSSH2_SESSION * session , libssh2_socket_t sock )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_handshake`](../net.lm2#L30872):**

```lm2
net\ssh\libssh2\session_handshake(input_session input_sock)
```

<a id="worked-capi_0f77e79cdd32c328"></a>
**LMX example · `libssh2_session_handshake`**

Check whether `session_handshake` succeeded.

```lm2
int: status := net\ssh\libssh2\session_handshake(session sock)
int: succeeded := status = 0
```

Success gives 1. On failure `status` retains the original diagnostic code.

**C implementation:** [session.c:874](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-874)

Source: [session.c:865](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-865) · [libssh2.h:672](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-672) · [LMX adapter: net.lm2:30863](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30863) · [sftp.c:167](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-167) · [session.c:868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-868) · [session.c:869](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-869)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_handshake](https://libssh2.org/libssh2_session_handshake.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1ca62bf4663872fe"></a>
## `libssh2_session_hostkey`

libssh2_session_hostkey

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `len` | `@size_t` | Receives the length of the remote host public-key blob in bytes. † |
| `type` | `@int` | Receives the algorithm/type identifier of the remote host key. † |

**LMX result type:** `const: @char`.

```c
LIBSSH2_API const char * libssh2_session_hostkey ( LIBSSH2_SESSION * session , size_t * len , int * type )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_hostkey`](../net.lm2#L31014):**

```lm2
net\ssh\libssh2\session_hostkey(input_session input_len input_type)
```

<details>
<summary>Details from the library documentation</summary>

Returns the server key and length.

</details>

**C implementation:** [hostkey.c:1479](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1479)

Source: [hostkey.c:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1472) · [libssh2.h:687](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-687) · [LMX adapter: net.lm2:31004](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31004) · [ssh2_exec.c:175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-175) · [hostkey.c:1472](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fhostkey.c&lang=en#line-1472)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_hostkey](https://libssh2.org/libssh2_session_hostkey.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3ec512da8f82916d"></a>
## `libssh2_session_last_errno`

libssh2_session_last_errno

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_last_errno ( LIBSSH2_SESSION * session )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_last_errno`](../net.lm2#L31489):**

```lm2
net\ssh\libssh2\session_last_errno(input_session)
```

<details>
<summary>Details from the library documentation</summary>

Returns error code

</details>

**C implementation:** [session.c:1392](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1392)

Source: [session.c:1387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1387) · [libssh2.h:698](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-698) · [LMX adapter: net.lm2:31465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31465) · [sftp_nonblock.c:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp_nonblock.c&lang=en#line-225)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_last_errno](https://libssh2.org/libssh2_session_last_errno.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_0ce0e800cd9a0091"></a>
## `libssh2_session_last_error`

libssh2_session_last_error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `errmsg` | `@@char` | Receives the session last-error text according to the selected buffer policy. † |
| `errmsg_len` | `@int` | Length or extent of the data referenced by `errmsg`. † |
| `want_buf` | `int` | Whether to return an allocated copy of the error text instead of the session internal buffer. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_last_error ( LIBSSH2_SESSION * session , char * * errmsg , int * errmsg_len , int want_buf )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_last_error`](../net.lm2#L30960):**

```lm2
net\ssh\libssh2\session_last_error(input_session input_errmsg input_errmsg_len input_want_buf)
```

<details>
<summary>Details from the library documentation</summary>

Returns error code and populates an error string into errmsg If want_buf is
non-zero then the string placed into errmsg must be freed by the calling
program. Otherwise it is assumed to be owned by libssh2

</details>

**C implementation:** [session.c:1339](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1339)

Source: [session.c:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1332) · [libssh2.h:695](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-695) · [LMX adapter: net.lm2:30948](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30948) · [ssh2_exec.c:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fssh2_exec.c&lang=en#line-228) · [session.c:1332](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1332)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_last_error](https://libssh2.org/libssh2_session_last_error.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_719b0229e833d928"></a>
## `libssh2_session_method_pref`

libssh2_session_method_pref Set preferred method

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `method_type` | `int` | SSH algorithm category selecting key exchange, host keys, ciphers, MACs or compression. † |
| `prefs` | `const: @char` | Comma-separated preference list of SSH algorithms for the selected category. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_method_pref ( LIBSSH2_SESSION * session , int method_type , const char * prefs )
```

**Native result:** `int`.

**Call shape [`libssh2_session_method_pref`](../net.lm2#L30782):**

```lm2
net\ssh\libssh2\session_method_pref(input_session input_method_type input_prefs)
```

**C implementation:** [kex.c:4192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4192)

Source: [kex.c:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4188) · [libssh2.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-690) · [LMX adapter: net.lm2:30772](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30772) · [kex.c:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4188)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_method_pref](https://libssh2.org/libssh2_session_method_pref.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_acda8a99e838a70d"></a>
## `libssh2_session_methods`

libssh2_session_methods

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `method_type` | `int` | SSH algorithm category selecting key exchange, host keys, ciphers, MACs or compression. † |

**LMX result type:** `const: @char`.

```c
LIBSSH2_API const char * libssh2_session_methods ( LIBSSH2_SESSION * session , int method_type )
```

**Native result:** `const char *`.

**Call shape [`libssh2_session_methods`](../net.lm2#L30753):**

```lm2
net\ssh\libssh2\session_methods(input_session input_method_type)
```

<details>
<summary>Details from the library documentation</summary>

Return the currently active methods for method_type

NOTE: Currently lang_cs and lang_sc are ALWAYS set to empty string
regardless of actual negotiation Strings should NOT be freed

</details>

**C implementation:** [session.c:1264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1264)

Source: [session.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1256) · [libssh2.h:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-693) · [LMX adapter: net.lm2:30745](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30745) · [session.c:1256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1256)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_methods](https://libssh2.org/libssh2_session_methods.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_dec40dc1cf20fe86"></a>
## `libssh2_session_set_blocking`

libssh2_session_set_blocking

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `blocking` | `int` | Whether the SSH session/channel uses blocking I/O. † |

```c
LIBSSH2_API void libssh2_session_set_blocking ( LIBSSH2_SESSION * session , int blocking )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_session_set_blocking`](../net.lm2#L30729):**

```lm2
net\ssh\libssh2\session_set_blocking(input_session input_blocking)
```

<details>
<summary>Details from the library documentation</summary>

Set a channel's blocking mode on or off, similar to a socket's
fcntl(fd, F_SETFL, O_NONBLOCK); type command

</details>

**C implementation:** [session.c:1464](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1464)

Source: [session.c:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1458) · [libssh2.h:988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-988) · [LMX adapter: net.lm2:30722](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30722) · [sftp.c:162](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-162) · [session.c:1458](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1458)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_blocking](https://libssh2.org/libssh2_session_set_blocking.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_08db38349e9ff476"></a>
## `libssh2_session_set_last_error`

libssh2_session_set_last_error

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `errcode` | `int` | libssh2 error code to store on the session. † |
| `errmsg` | `const: @char` | Diagnostic text to store with the session error. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_set_last_error ( LIBSSH2_SESSION * session , int errcode , const char * errmsg )
```

**Native result:** `int`.

**Call shape [`libssh2_session_set_last_error`](../net.lm2#L30768):**

```lm2
net\ssh\libssh2\session_set_last_error(input_session input_errcode input_errmsg)
```

<details>
<summary>Details from the library documentation</summary>

Sets the internal error code for the session.

This function is available specifically to be used by high level
language wrappers (i.e. Python or Perl) that may extend the library
features while still relying on its error reporting mechanism.

</details>

**C implementation:** [session.c:1406](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1406)

Source: [session.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1397) · [libssh2.h:699](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-699) · [LMX adapter: net.lm2:30758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30758) · [session.c:1397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1397)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_last_error](https://libssh2.org/libssh2_session_set_last_error.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_206ddc39c1b4d003"></a>
## `libssh2_session_set_read_timeout`

libssh2_session_set_read_timeout

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `timeout` | `long` | Packet-read timeout in seconds; a nonpositive value selects the library default of 60 seconds. † |

```c
LIBSSH2_API void libssh2_session_set_read_timeout ( LIBSSH2_SESSION * session , long timeout )
```

**Native result:** `void`.

**Call shape [`libssh2_session_set_read_timeout`](../net.lm2#L30884):**

```lm2
net\ssh\libssh2\session_set_read_timeout(input_session input_timeout)
```

<details>
<summary>Details from the library documentation</summary>

Set a session's timeout (in sec) when reading packets,
or 0 to use default of 60 seconds.

</details>

**C implementation:** [session.c:1507](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1507)

Source: [session.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1501) · [libssh2.h:999](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-999) · [LMX adapter: net.lm2:30877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30877) · [session.c:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1501) · [session.c:1503](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1503)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_read_timeout](https://libssh2.org/libssh2_session_set_read_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_3c73ef10426fa31a"></a>
## `libssh2_session_set_timeout`

libssh2_session_set_timeout

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `timeout` | `long` | Blocking API timeout in milliseconds; zero disables this timeout. † |

```c
LIBSSH2_API void libssh2_session_set_timeout ( LIBSSH2_SESSION * session , long timeout )
```

**Native result:** `void`.

**Call shape [`libssh2_session_set_timeout`](../net.lm2#L30891):**

```lm2
net\ssh\libssh2\session_set_timeout(input_session input_timeout)
```

<details>
<summary>Details from the library documentation</summary>

Set a session's timeout (in msec) for blocking mode,
or 0 to disable timeouts.

</details>

**C implementation:** [session.c:1486](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1486)

Source: [session.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1480) · [libssh2.h:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-995) · [LMX adapter: net.lm2:30877](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30877) · [session.c:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-1480)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_set_timeout](https://libssh2.org/libssh2_session_set_timeout.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2e7e2cc2bee2615a"></a>
## `libssh2_session_startup`

libssh2_session_startup

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | LIBSSH2_SESSION struct allocated and owned by the calling program |
| `sock` | `int` | *must* be populated with an opened and connected socket. |

```c
LIBSSH2_DEPRECATED ( 1.2 . 8 , "Use libssh2_session_handshake()" ) LIBSSH2_API int libssh2_session_startup ( LIBSSH2_SESSION * session , int sock )
```

**Result:** 0 on success, or non-zero on failure

**Call form `libssh2_session_startup`:** the extracted source declaration is unresolved; result: C type needs a resolved declaration

<details>
<summary>Details from the library documentation</summary>

DEPRECATED. Use libssh2_session_handshake() instead! This function is not
portable enough.

</details>

**C implementation:** [session.c:896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-896)

Source: [session.c:884](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-884) · [libssh2.h:670](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-670) · [LMX description: systems_libssh2.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-215) · [session.c:890](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-890) · [session.c:891](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-891)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_startup](https://libssh2.org/libssh2_session_startup.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_cfa87105ea531c6e"></a>
## `libssh2_session_supported_algs`

libssh2_session_supported_algs()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `method_type` | `int` | SSH algorithm category selecting key exchange, host keys, ciphers, MACs or compression. † |
| `algs` | `const: @@@char` | Receives the list of supported SSH algorithm names in the selected category. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_session_supported_algs ( LIBSSH2_SESSION * session , int method_type , const char * * * algs )
```

**Native result:** `int`.

**Call shape [`libssh2_session_supported_algs`](../net.lm2#L30814):**

```lm2
net\ssh\libssh2\session_supported_algs(input_session input_method_type input_algs)
```

<details>
<summary>Details from the library documentation</summary>

Fills algs with a list of supported acryptographic algorithms. Returns a
non-negative number (number of supported algorithms) on success or a
negative number (an error code) on failure.

NOTE: on success, algs must be deallocated (by calling libssh2_free) when
not needed anymore

libssh2_session_supported_algs
returns a number of returned algorithms (a positive number) on success,
a negative number on failure

</details>

**C implementation:** [kex.c:4331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4331)

Source: [kex.c:4325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4325) · [libssh2.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-630) · [LMX adapter: net.lm2:30804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30804) · [libssh2.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-640) · [LMX adapter: net.lm2:30804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30804) · [kex.c:4325](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fkex.c&lang=en#line-4325) · [libssh2.h:630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-630) · [LMX adapter: net.lm2:30804](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30804)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_supported_algs](https://libssh2.org/libssh2_session_supported_algs.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_e16496f5ee64722b"></a>
## `libssh2_sftp_close_handle`

libssh2_sftp_close_handle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_close_handle ( LIBSSH2_SFTP_HANDLE * handle )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_close_handle`](../net.lm2#L31604):**

```lm2
net\ssh\libssh2\sftp_close_handle(input_handle)
```

<details>
<summary>Details from the library documentation</summary>

Close a file or directory handle
Also frees handle resource and unlinks it from the SFTP structure

</details>

**C implementation:** [sftp.c:2766](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2766)

Source: [sftp.c:2760](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2760) · [libssh2_sftp.h:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-271) · [LMX adapter: net.lm2:31598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31598)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_close_handle](https://libssh2.org/libssh2_sftp_close_handle.html) · [C source: libssh2_sftp.h:271 (libssh2: libssh2_sftp_close_handle)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-271) · [LMX adapter: net.lm2:31598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31598)


<a id="method-capi_bcd4fd3e5b3d0d83"></a>
## `libssh2_sftp_fstat_ex`

libssh2_sftp_fstat_ex Get or Set stat on a file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | File attributes to set, or storage receiving queried attributes, as selected by the operation selector. † |
| `setstat` | `int` | Selects whether file attributes are written to the remote handle or retrieved from it. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_fstat_ex ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_ATTRIBUTES * attrs , int setstat )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_fstat_ex`](../net.lm2#L31057):**

```lm2
net\ssh\libssh2\sftp_fstat_ex(input_handle input_attrs input_setstat)
```

**C implementation:** [sftp.c:2527](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2527)

Source: [sftp.c:2523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2523) · [libssh2_sftp.h:283](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-283) · [LMX adapter: net.lm2:31046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31046) · [sftp.c:2523](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2523)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_fstat_ex](https://libssh2.org/libssh2_sftp_fstat_ex.html) · [C source: libssh2_sftp.h:283 (libssh2: libssh2_sftp_fstat_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-283) · [LMX adapter: net.lm2:31046](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31046)


<a id="method-capi_4271df1d8bf7937a"></a>
## `libssh2_sftp_fstatvfs`

libssh2_sftp_fstatvfs Get filesystem space and inode utilization (requires fstatvfs@openssh.com support on the server)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `st` | `@LIBSSH2_SFTP_STATVFS` | Destination for remote-filesystem capacity, block-size and availability statistics. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_fstatvfs ( LIBSSH2_SFTP_HANDLE * handle , LIBSSH2_SFTP_STATVFS * st )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_fstatvfs`](../net.lm2#L31072):**

```lm2
net\ssh\libssh2\sftp_fstatvfs(input_handle input_st)
```

**C implementation:** [sftp.c:3277](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3277)

Source: [sftp.c:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3272) · [libssh2_sftp.h:321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-321) · [LMX adapter: net.lm2:31062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31062) · [sftp.c:3272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3272)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_fstatvfs](https://libssh2.org/libssh2_sftp_fstatvfs.html) · [C source: libssh2_sftp.h:321 (libssh2: libssh2_sftp_fstatvfs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-321) · [LMX adapter: net.lm2:31062](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31062)


<a id="method-capi_e5b955b2b6204c5a"></a>
## `libssh2_sftp_fsync`

libssh2_sftp_fsync Commit data on the handle to disk.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_fsync ( LIBSSH2_SFTP_HANDLE * handle )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_fsync`](../net.lm2#L31610):**

```lm2
net\ssh\libssh2\sftp_fsync(input_handle)
```

**C implementation:** [sftp.c:2403](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2403)

Source: [sftp.c:2399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2399) · [libssh2_sftp.h:269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-269) · [LMX adapter: net.lm2:31598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31598)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_fsync](https://libssh2.org/libssh2_sftp_fsync.html) · [C source: libssh2_sftp.h:269 (libssh2: libssh2_sftp_fsync)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-269) · [LMX adapter: net.lm2:31598](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31598)


<a id="method-capi_1f9eb3e647267e4f"></a>
## `libssh2_sftp_get_channel`

libssh2_sftp_get_channel Return the channel of sftp, then caller can control the channel's behavior.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |

**LMX result type:** `@LIBSSH2_CHANNEL`.

```c
LIBSSH2_API LIBSSH2_CHANNEL * libssh2_sftp_get_channel ( LIBSSH2_SFTP * sftp )
```

**Native result:** `LIBSSH2_CHANNEL *`.

**Call shape [`libssh2_sftp_get_channel`](../net.lm2#L31583):**

```lm2
net\ssh\libssh2\sftp_get_channel(input_sftp)
```

<a id="worked-capi_1f9eb3e647267e4f"></a>
**LMX example · `libssh2_sftp_get_channel`**

Save the address returned by `sftp_get_channel` and check it before accessing the data.

```lm2
@net\ssh\libssh2\LIBSSH2_CHANNEL: address := net\ssh\libssh2\sftp_get_channel(sftp)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [sftp.c:3968](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3968)

Source: [sftp.c:3964](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3964) · [libssh2_sftp.h:226](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-226) · [LMX adapter: net.lm2:31577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31577)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_get_channel](https://libssh2.org/libssh2_sftp_get_channel.html) · [C source: libssh2_sftp.h:226 (libssh2: libssh2_sftp_get_channel)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-226) · [LMX adapter: net.lm2:31577](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31577)


<a id="method-capi_dcb0478dd26d6763"></a>
## `libssh2_sftp_init`

SFTP API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `@LIBSSH2_SFTP`.

```c
LIBSSH2_API LIBSSH2_SFTP * libssh2_sftp_init ( LIBSSH2_SESSION * session )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_sftp_init`](../net.lm2#L31552):**

```lm2
net\ssh\libssh2\sftp_init(input_session)
```

<a id="worked-capi_dcb0478dd26d6763"></a>
**LMX example · `libssh2_sftp_init`**

Save the address returned by `sftp_init` and check it before accessing the data.

```lm2
@net\ssh\libssh2\LIBSSH2_SFTP: address := net\ssh\libssh2\sftp_init(session)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

libssh2_sftp_init
Startup an SFTP session

</details>

**C implementation:** [sftp.c:1034](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1034)

Source: [sftp.c:1031](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1031) · [libssh2_sftp.h:222](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-222) · [LMX adapter: net.lm2:31546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31546) · [libssh2_sftp.h:223](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-223) · [LMX adapter: net.lm2:31546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31546) · [sftp.c:252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-252)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_init](https://libssh2.org/libssh2_sftp_init.html) · [C source: libssh2_sftp.h:223 (libssh2: libssh2_sftp_init)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-223) · [LMX adapter: net.lm2:31546](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31546)


<a id="method-capi_2179e8f3ca5e952b"></a>
## `libssh2_sftp_last_error`

libssh2_sftp_last_error Returns the last error code reported by SFTP

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |

**LMX result type:** `ulong`.

```c
LIBSSH2_API unsigned long libssh2_sftp_last_error ( LIBSSH2_SFTP * sftp )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_sftp_last_error`](../net.lm2#L31593):**

```lm2
net\ssh\libssh2\sftp_last_error(input_sftp)
```

**C implementation:** [sftp.c:3956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3956)

Source: [sftp.c:3952](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3952) · [libssh2_sftp.h:225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-225) · [LMX adapter: net.lm2:31587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31587) · [sftp.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-265)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_last_error](https://libssh2.org/libssh2_sftp_last_error.html) · [C source: libssh2_sftp.h:225 (libssh2: libssh2_sftp_last_error)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-225) · [LMX adapter: net.lm2:31587](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31587)


<a id="method-capi_4b193c5b48d3f857"></a>
## `libssh2_sftp_mkdir_ex`

libssh2_sftp_mkdir_ex Create an SFTP directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `path_len` | `uint` | Length or extent of the data referenced by `path`. † |
| `mode` | `long` | Remote POSIX permission bits for the file or directory being created. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_mkdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , long mode )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_mkdir_ex`](../net.lm2#L31251):**

```lm2
net\ssh\libssh2\sftp_mkdir_ex(input_sftp input_path input_path_len input_mode)
```

**C implementation:** [sftp.c:3532](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3532)

Source: [sftp.c:3528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3528) · [libssh2_sftp.h:329](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-329) · [LMX adapter: net.lm2:31239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31239) · [sftp.c:3528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3528)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_mkdir_ex](https://libssh2.org/libssh2_sftp_mkdir_ex.html) · [C source: libssh2_sftp.h:329 (libssh2: libssh2_sftp_mkdir_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-329) · [LMX adapter: net.lm2:31239](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31239)


<a id="method-capi_447cc4fe1e29752f"></a>
## `libssh2_sftp_open_ex`

File / Directory Ops

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `filename_len` | `uint` | Length or extent of the data referenced by `filename`. † |
| `flags` | `ulong` | SFTP file-open access and creation flags, including read/write, append, create and truncate. † |
| `mode` | `long` | Remote POSIX permission bits for the file or directory being created. † |
| `open_type` | `int` | Whether the remote path is opened as a regular file or a directory. † |

**LMX result type:** `@LIBSSH2_SFTP_HANDLE`.

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len , unsigned long flags , long mode , int open_type )
```

**Native result:** `LIBSSH2_SFTP_HANDLE *`.

**Call shape [`libssh2_sftp_open_ex`](../net.lm2#L31295):**

```lm2
net\ssh\libssh2\sftp_open_ex(input_sftp input_filename input_filename_len input_flags input_mode input_open_type)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_sftp_open_ex

</details>

**C implementation:** [sftp.c:1364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1364)

Source: [sftp.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1361) · [libssh2_sftp.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-228) · [LMX adapter: net.lm2:31278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31278) · [libssh2_sftp.h:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-230) · [LMX adapter: net.lm2:31278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31278) · [sftp.c:1361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1361) · [libssh2_sftp.h:228](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-228) · [LMX adapter: net.lm2:31278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31278)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_open_ex](https://libssh2.org/libssh2_sftp_open_ex.html) · [C source: libssh2_sftp.h:230 (libssh2: libssh2_sftp_open_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-230) · [LMX adapter: net.lm2:31278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31278)


<a id="method-capi_85130bc48d4a9b2e"></a>
## `libssh2_sftp_open_ex_r`

libssh2_sftp_open_ex_r

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `filename_len` | `size_t` | Length or extent of the data referenced by `filename`. † |
| `flags` | `ulong` | SFTP file-open access and creation flags, including read/write, append, create and truncate. † |
| `mode` | `long` | Remote POSIX permission bits for the file or directory being created. † |
| `open_type` | `int` | Whether the remote path is opened as a regular file or a directory. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | Additional input attributes for the remote file-open request; permissions are taken from mode. † |

**LMX result type:** `@LIBSSH2_SFTP_HANDLE`.

```c
LIBSSH2_API LIBSSH2_SFTP_HANDLE * libssh2_sftp_open_ex_r ( LIBSSH2_SFTP * sftp , const char * filename , size_t filename_len , unsigned long flags , long mode , int open_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

**Native result:** `LIBSSH2_SFTP_HANDLE *`.

**Call shape [`libssh2_sftp_open_ex_r`](../net.lm2#L31163):**

```lm2
net\ssh\libssh2\sftp_open_ex_r(input_sftp input_filename input_filename_len input_flags input_mode input_open_type input_attrs)
```

**C implementation:** [sftp.c:1382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1382)

Source: [sftp.c:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1379) · [libssh2_sftp.h:244](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-244) · [LMX adapter: net.lm2:31143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31143) · [sftp.c:1379](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1379) · [sftp.c:1163](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1163)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_open_ex_r](https://libssh2.org/libssh2_sftp_open_ex_r.html) · [C source: libssh2_sftp.h:244 (libssh2: libssh2_sftp_open_ex_r)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-244) · [LMX adapter: net.lm2:31143](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31143)


<a id="method-capi_825dc0350b0b3808"></a>
## `libssh2_sftp_posix_rename_ex`

libssh2_sftp_posix_rename_ex Rename a file on the remote server using the posix-rename@openssh.com extension.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `source_filename` | `const: @char` | Existing remote path to rename or move. † |
| `srouce_filename_len` | `size_t` | Length of the source remote pathname in bytes; the misspelling is part of the C declaration. † |
| `dest_filename` | `const: @char` | New remote path for the renamed or moved entry. † |
| `dest_filename_len` | `size_t` | Length or extent of the data referenced by `dest_filename`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_posix_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , size_t srouce_filename_len , const char * dest_filename , size_t dest_filename_len )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_posix_rename_ex`](../net.lm2#L31119):**

```lm2
net\ssh\libssh2\sftp_posix_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len)
```

**C implementation:** [sftp.c:3137](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3137)

Source: [sftp.c:3132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3132) · [libssh2_sftp.h:306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-306) · [LMX adapter: net.lm2:31104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31104) · [sftp.c:3132](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3132)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_posix_rename_ex](https://libssh2.org/libssh2_sftp_posix_rename_ex.html) · [C source: libssh2_sftp.h:306 (libssh2: libssh2_sftp_posix_rename_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-306) · [LMX adapter: net.lm2:31104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31104)


<a id="method-capi_93a9ba4deae5aca9"></a>
## `libssh2_sftp_read`

libssh2_sftp_read Read from an SFTP file handle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `buffer` | `@char` | Destination for remote-file bytes or the next directory-entry name. † |
| `buffer_maxlen` | `size_t` | Capacity of the destination byte buffer for file data or a directory-entry name. † |

**LMX result type:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_sftp_read ( LIBSSH2_SFTP_HANDLE * handle , char * buffer , size_t buffer_maxlen )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_sftp_read`](../net.lm2#L31087):**

```lm2
net\ssh\libssh2\sftp_read(input_handle input_buffer input_buffer_maxlen)
```

**C implementation:** [sftp.c:1797](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1797)

Source: [sftp.c:1793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1793) · [libssh2_sftp.h:255](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-255) · [LMX adapter: net.lm2:31077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31077) · [sftp.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-276) · [sftp.c:1793](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1793)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_read](https://libssh2.org/libssh2_sftp_read.html) · [C source: libssh2_sftp.h:255 (libssh2: libssh2_sftp_read)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-255) · [LMX adapter: net.lm2:31077](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31077)


<a id="method-capi_57278a8942ada1d9"></a>
## `libssh2_sftp_readdir_ex`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `buffer` | `@char` | Destination for remote-file bytes or the next directory-entry name. † |
| `buffer_maxlen` | `size_t` | Capacity of the destination byte buffer for file data or a directory-entry name. † |
| `longentry` | `@char` | Destination for the server-provided long directory-entry description. † |
| `longentry_maxlen` | `size_t` | Capacity of the long directory-entry description buffer in bytes. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | Receives attributes reported for the returned directory entry. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_readdir_ex ( LIBSSH2_SFTP_HANDLE * handle , \ char * buffer , size_t buffer_maxlen , char * longentry , size_t longentry_maxlen , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

**Native result:** `int`.

**Call form `libssh2_sftp_readdir_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

**C implementation:** [sftp.c:2030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2030)

Source: [libssh2_sftp.h:258](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-258) · [LMX description: systems_libssh2.lmx:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-240)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_readdir_ex](https://libssh2.org/libssh2_sftp_readdir_ex.html) · [C source: libssh2_sftp.h:258 (libssh2: libssh2_sftp_readdir_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-258) · [LMX description: systems_libssh2.lmx:240](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-240)


<a id="method-capi_0a968e5e684d38e2"></a>
## `libssh2_sftp_rename_ex`

Miscellaneous Ops

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `source_filename` | `const: @char` | Existing remote path to rename or move. † |
| `srouce_filename_len` | `uint` | Length of the source remote pathname in bytes; the misspelling is part of the C declaration. † |
| `dest_filename` | `const: @char` | New remote path for the renamed or moved entry. † |
| `dest_filename_len` | `uint` | Length or extent of the data referenced by `dest_filename`. † |
| `flags` | `long` | SFTP rename policy flags, including overwrite, atomic and native rename requests. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_rename_ex ( LIBSSH2_SFTP * sftp , const char * source_filename , unsigned int srouce_filename_len , const char * dest_filename , unsigned int dest_filename_len , long flags )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_rename_ex`](../net.lm2#L31214):**

```lm2
net\ssh\libssh2\sftp_rename_ex(input_sftp input_source_filename input_srouce_filename_len input_dest_filename input_dest_filename_len input_flags)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_sftp_rename_ex
Rename a file on the remote server

</details>

**C implementation:** [sftp.c:3007](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3007)

Source: [sftp.c:3003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3003) · [libssh2_sftp.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-291) · [LMX adapter: net.lm2:31197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31197) · [libssh2_sftp.h:292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-292) · [LMX adapter: net.lm2:31197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31197) · [sftp.c:3003](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3003) · [libssh2_sftp.h:291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-291) · [LMX adapter: net.lm2:31197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31197)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_rename_ex](https://libssh2.org/libssh2_sftp_rename_ex.html) · [C source: libssh2_sftp.h:292 (libssh2: libssh2_sftp_rename_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-292) · [LMX adapter: net.lm2:31197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31197)


<a id="method-capi_4ad12504d74337fe"></a>
## `libssh2_sftp_rmdir_ex`

libssh2_sftp_rmdir_ex Remove a directory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `path_len` | `uint` | Length or extent of the data referenced by `path`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_rmdir_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_rmdir_ex`](../net.lm2#L31192):**

```lm2
net\ssh\libssh2\sftp_rmdir_ex(input_sftp input_path input_path_len)
```

**C implementation:** [sftp.c:3636](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3636)

Source: [sftp.c:3632](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3632) · [libssh2_sftp.h:335](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-335) · [LMX adapter: net.lm2:31182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31182)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_rmdir_ex](https://libssh2.org/libssh2_sftp_rmdir_ex.html) · [C source: libssh2_sftp.h:335 (libssh2: libssh2_sftp_rmdir_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-335) · [LMX adapter: net.lm2:31182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31182)


<a id="method-capi_b6a32bd3b0c4746a"></a>
## `libssh2_sftp_seek`

libssh2_sftp_seek Set the read/write pointer to an arbitrary position within the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `offset` | `size_t` | Absolute byte offset at which subsequent remote-file I/O starts. † |

```c
LIBSSH2_API void libssh2_sftp_seek ( LIBSSH2_SFTP_HANDLE * handle , size_t offset )
```

**Native result:** `void`.

**Call shape [`libssh2_sftp_seek`](../net.lm2#L31099):**

```lm2
net\ssh\libssh2\sftp_seek(input_handle input_offset)
```

**C implementation:** [sftp.c:2569](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2569)

Source: [sftp.c:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2565) · [libssh2_sftp.h:275](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-275) · [LMX adapter: net.lm2:31092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31092) · [sftp.c:2565](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2565)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_seek](https://libssh2.org/libssh2_sftp_seek.html) · [C source: libssh2_sftp.h:275 (libssh2: libssh2_sftp_seek)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-275) · [LMX adapter: net.lm2:31092](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31092)


<a id="method-capi_5d90aa1cc207e87c"></a>
## `libssh2_sftp_seek64`

libssh2_sftp_seek64 Set the read/write pointer to an arbitrary position within the file

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `offset` | `libssh2_uint64_t` | Absolute byte offset at which subsequent remote-file I/O starts. † |

```c
LIBSSH2_API void libssh2_sftp_seek64 ( LIBSSH2_SFTP_HANDLE * handle , libssh2_uint64_t offset )
```

**Native result:** `void`.

**Call shape [`libssh2_sftp_seek64`](../net.lm2#L31041):**

```lm2
net\ssh\libssh2\sftp_seek64(input_handle input_offset)
```

**C implementation:** [sftp.c:2543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2543)

Source: [sftp.c:2539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2539) · [libssh2_sftp.h:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-276) · [LMX adapter: net.lm2:31034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31034) · [sftp.c:2539](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2539)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_seek64](https://libssh2.org/libssh2_sftp_seek64.html) · [C source: libssh2_sftp.h:276 (libssh2: libssh2_sftp_seek64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-276) · [LMX adapter: net.lm2:31034](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31034)


<a id="method-capi_366f8f706ec4ad61"></a>
## `libssh2_sftp_shutdown`

libssh2_sftp_shutdown Shutsdown the SFTP subsystem

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_shutdown ( LIBSSH2_SFTP * sftp )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_sftp_shutdown`](../net.lm2#L31573):**

```lm2
net\ssh\libssh2\sftp_shutdown(input_sftp)
```

<a id="worked-capi_366f8f706ec4ad61"></a>
**LMX example · `libssh2_sftp_shutdown`**

Compare the result of `sftp_shutdown` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\sftp_shutdown(sftp)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [sftp.c:1129](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1129)

Source: [sftp.c:1125](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-1125) · [libssh2_sftp.h:224](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-224) · [LMX adapter: net.lm2:31567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31567) · [sftp.c:286](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-286)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_shutdown](https://libssh2.org/libssh2_sftp_shutdown.html) · [C source: libssh2_sftp.h:224 (libssh2: libssh2_sftp_shutdown)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-224) · [LMX adapter: net.lm2:31567](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31567)


<a id="method-capi_5ba3b6e6b339c446"></a>
## `libssh2_sftp_stat_ex`

libssh2_sftp_stat_ex Stat a file or symbolic link

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `path_len` | `uint` | Length or extent of the data referenced by `path`. † |
| `stat_type` | `int` | SFTP metadata operation: stat, lstat or setstat. † |
| `attrs` | `@LIBSSH2_SFTP_ATTRIBUTES` | File attributes to set, or storage receiving queried attributes, as selected by the operation selector. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_stat_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , int stat_type , LIBSSH2_SFTP_ATTRIBUTES * attrs )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_stat_ex`](../net.lm2#L31234):**

```lm2
net\ssh\libssh2\sftp_stat_ex(input_sftp input_path input_path_len input_stat_type input_attrs)
```

**C implementation:** [sftp.c:3777](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3777)

Source: [sftp.c:3773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3773) · [libssh2_sftp.h:341](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-341) · [LMX adapter: net.lm2:31219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31219) · [sftp.c:3773](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3773)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_stat_ex](https://libssh2.org/libssh2_sftp_stat_ex.html) · [C source: libssh2_sftp.h:341 (libssh2: libssh2_sftp_stat_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-341) · [LMX adapter: net.lm2:31219](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31219)


<a id="method-capi_84afa6da9808c7ce"></a>
## `libssh2_sftp_statvfs`

libssh2_sftp_statvfs_ex Get filesystem space and inode utilization (requires statvfs@openssh.com support on the server)

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `path_len` | `size_t` | Length or extent of the data referenced by `path`. † |
| `st` | `@LIBSSH2_SFTP_STATVFS` | Destination for remote-filesystem capacity, block-size and availability statistics. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_statvfs ( LIBSSH2_SFTP * sftp , const char * path , size_t path_len , LIBSSH2_SFTP_STATVFS * st )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_statvfs`](../net.lm2#L31138):**

```lm2
net\ssh\libssh2\sftp_statvfs(input_sftp input_path input_path_len input_st)
```

**C implementation:** [sftp.c:3412](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3412)

Source: [sftp.c:3407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3407) · [libssh2_sftp.h:324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-324) · [LMX adapter: net.lm2:31124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31124) · [sftp.c:3407](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3407)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_statvfs](https://libssh2.org/libssh2_sftp_statvfs.html) · [C source: libssh2_sftp.h:324 (libssh2: libssh2_sftp_statvfs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-324) · [LMX adapter: net.lm2:31124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31124)


<a id="method-capi_a3007cba8463940d"></a>
## `libssh2_sftp_symlink_ex`

libssh2_sftp_symlink_ex Read or set a symlink

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `path_len` | `uint` | Length or extent of the data referenced by `path`. † |
| `target` | `@char` | Link target supplied for symlink creation, or destination for the readlink/realpath result, selected by link_type. † |
| `target_len` | `uint` | Length or extent of the data referenced by `target`. † |
| `link_type` | `int` | Selects creation or reading of a symbolic link, or remote realpath resolution. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_symlink_ex ( LIBSSH2_SFTP * sftp , const char * path , unsigned int path_len , char * target , unsigned int target_len , int link_type )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_symlink_ex`](../net.lm2#L31273):**

```lm2
net\ssh\libssh2\sftp_symlink_ex(input_sftp input_path input_path_len input_target input_target_len input_link_type)
```

**C implementation:** [sftp.c:3939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3939)

Source: [sftp.c:3935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3935) · [libssh2_sftp.h:356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-356) · [LMX adapter: net.lm2:31256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31256) · [sftp.c:3935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-3935)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_symlink_ex](https://libssh2.org/libssh2_sftp_symlink_ex.html) · [C source: libssh2_sftp.h:356 (libssh2: libssh2_sftp_symlink_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-356) · [LMX adapter: net.lm2:31256](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31256)


<a id="method-capi_94d3e65703ee3026"></a>
## `libssh2_sftp_tell`

libssh2_sftp_tell Return the current read/write pointer's offset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |

**LMX result type:** `size_t`.

```c
LIBSSH2_API size_t libssh2_sftp_tell ( LIBSSH2_SFTP_HANDLE * handle )
```

**Native result:** `size_t`.

**Call shape [`libssh2_sftp_tell`](../net.lm2#L31630):**

```lm2
net\ssh\libssh2\sftp_tell(input_handle)
```

<a id="worked-capi_94d3e65703ee3026"></a>
**LMX example · `libssh2_sftp_tell`**

Compare the result of `sftp_tell` with a reference value `expected` of the same type.

```lm2
size_t: observed := net\ssh\libssh2\sftp_tell(handle)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [sftp.c:2578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2578)

Source: [sftp.c:2574](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2574) · [libssh2_sftp.h:280](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-280) · [LMX adapter: net.lm2:31624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31624)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_tell](https://libssh2.org/libssh2_sftp_tell.html) · [C source: libssh2_sftp.h:280 (libssh2: libssh2_sftp_tell)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-280) · [LMX adapter: net.lm2:31624](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31624)


<a id="method-capi_b507f35658462b24"></a>
## `libssh2_sftp_tell64`

libssh2_sftp_tell64 Return the current read/write pointer's offset

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |

**LMX result type:** `libssh2_uint64_t`.

```c
LIBSSH2_API libssh2_uint64_t libssh2_sftp_tell64 ( LIBSSH2_SFTP_HANDLE * handle )
```

**Native result:** `libssh2_uint64_t`.

**Call shape [`libssh2_sftp_tell64`](../net.lm2#L31620):**

```lm2
net\ssh\libssh2\sftp_tell64(input_handle)
```

**C implementation:** [sftp.c:2593](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2593)

Source: [sftp.c:2589](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2589) · [libssh2_sftp.h:281](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-281) · [LMX adapter: net.lm2:31614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31614)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_tell64](https://libssh2.org/libssh2_sftp_tell64.html) · [C source: libssh2_sftp.h:281 (libssh2: libssh2_sftp_tell64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-281) · [LMX adapter: net.lm2:31614](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31614)


<a id="method-capi_c5b364146b72541b"></a>
## `libssh2_sftp_unlink_ex`

libssh2_sftp_unlink_ex Delete a file from the remote server

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `sftp` | `@LIBSSH2_SFTP` | SFTP subsystem session used for remote file operations. † |
| `filename` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |
| `filename_len` | `uint` | Length or extent of the data referenced by `filename`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_sftp_unlink_ex ( LIBSSH2_SFTP * sftp , const char * filename , unsigned int filename_len )
```

**Native result:** `int`.

**Call shape [`libssh2_sftp_unlink_ex`](../net.lm2#L31178):**

```lm2
net\ssh\libssh2\sftp_unlink_ex(input_sftp input_filename input_filename_len)
```

**C implementation:** [sftp.c:2868](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2868)

Source: [sftp.c:2864](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2864) · [libssh2_sftp.h:315](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-315) · [LMX adapter: net.lm2:31168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31168)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_unlink_ex](https://libssh2.org/libssh2_sftp_unlink_ex.html) · [C source: libssh2_sftp.h:315 (libssh2: libssh2_sftp_unlink_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-315) · [LMX adapter: net.lm2:31168](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31168)


<a id="method-capi_f73e2d46aa018fb8"></a>
## `libssh2_sftp_write`

libssh2_sftp_write Write data to a file handle

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `handle` | `@LIBSSH2_SFTP_HANDLE` | Handle of a remote file or directory opened through SFTP. † |
| `buffer` | `const: @char` | File-content bytes to send to the remote file. † |
| `count` | `size_t` | Number of source file-content bytes offered for writing. † |

**LMX result type:** `native_ssize_t`.

```c
LIBSSH2_API ssize_t libssh2_sftp_write ( LIBSSH2_SFTP_HANDLE * handle , const char * buffer , size_t count )
```

**Native result:** `ssize_t`.

**Call shape [`libssh2_sftp_write`](../net.lm2#L31029):**

```lm2
net\ssh\libssh2\sftp_write(input_handle input_buffer input_count)
```

**C implementation:** [sftp.c:2298](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2298)

Source: [sftp.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2294) · [libssh2_sftp.h:267](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-267) · [LMX adapter: net.lm2:31019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31019) · [sftp.c:2294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsftp.c&lang=en#line-2294)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH File Transfer Protocol](https://en.wikipedia.org/wiki/SSH_File_Transfer_Protocol) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sftp_write](https://libssh2.org/libssh2_sftp_write.html) · [C source: libssh2_sftp.h:267 (libssh2: libssh2_sftp_write)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2_sftp.h&lang=en#line-267) · [LMX adapter: net.lm2:31019](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31019)


<a id="method-capi_bab9f4e3f5f3c953"></a>
## `libssh2_sign_sk`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `sig` | `@@uchar` | Receives the generated signature bytes. † |
| `sig_len` | `@size_t` | Length or extent of the data referenced by `sig`. † |
| `data` | `const: @uchar` | Message bytes to sign with the selected authentication key. † |
| `data_len` | `size_t` | Length or extent of the data referenced by `data`. † |
| `abstract` | `@@` | Address of application signing context passed through the signing callback contract. † |

**LMX result type:** `int`.

```c
int libssh2_sign_sk ( LIBSSH2_SESSION * session , unsigned char * * sig , size_t * sig_len , const unsigned char * data , size_t data_len , void * * abstract )
```

**Native result:** `int`.

**Call shape [`libssh2_sign_sk`](../net.lm2#L30999):**

```lm2
net\ssh\libssh2\sign_sk(input_session input_sig input_sig_len input_data input_data_len input_abstract)
```

**C implementation:** [userauth.c:903](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-903)

Source: [libssh2.h:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-442) · [LMX adapter: net.lm2:30984](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30984)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_sign_sk](https://libssh2.org/libssh2_sign_sk.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_b2920da4f2ecf27d"></a>
## `libssh2_trace`

NOTE NOTE NOTE libssh2_trace() has no function in builds that aren't built with debug enabled

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `bitmask` | `int` | Mask of libssh2 trace/debug categories to enable. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_trace ( LIBSSH2_SESSION * session , int bitmask )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_trace`](../net.lm2#L30718):**

```lm2
net\ssh\libssh2\trace(input_session input_bitmask)
```

**C implementation — source variants:** [misc.c:521](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-521) · [misc.c:603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-603)

Source: [libssh2.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1487) · [LMX adapter: net.lm2:30710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30710) · [libssh2.h:1491](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1491) · [LMX adapter: net.lm2:30710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30710) · [sftp_nonblock.c:218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp_nonblock.c&lang=en#line-218) · [libssh2.h:1487](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1487) · [LMX adapter: net.lm2:30710](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30710)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_trace](https://libssh2.org/libssh2_trace.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_d3d7d932e64b5a15"></a>
## `libssh2_trace_sethandler`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `context` | `@` | Application context passed to the SSH trace handler. † |
| `callback` | `libssh2_trace_handler_func` | Callback receiving libssh2 trace output. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_trace_sethandler ( LIBSSH2_SESSION * session , void * context , libssh2_trace_handler_func callback )
```

**Native result:** `int`.

**Call shape [`libssh2_trace_sethandler`](../net.lm2#L30917):**

```lm2
net\ssh\libssh2\trace_sethandler(input_session input_context input_callback)
```

**C implementation — source variants:** [misc.c:528](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-528) · [misc.c:611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fmisc.c&lang=en#line-611)

Source: [libssh2.h:1506](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1506) · [LMX adapter: net.lm2:30908](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30908)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_trace_sethandler](https://libssh2.org/libssh2_trace_sethandler.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_dcbe8b7dab6343f5"></a>
## `libssh2_userauth_authenticated`

libssh2_userauth_authenticated

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_authenticated ( LIBSSH2_SESSION * session )
```

**Result:** 0 if not yet authenticated
1 if already authenticated

**Call shape [`libssh2_userauth_authenticated`](../net.lm2#L31496):**

```lm2
net\ssh\libssh2\userauth_authenticated(input_session)
```

<a id="worked-capi_dcbe8b7dab6343f5"></a>
**LMX example · `libssh2_userauth_authenticated`**

Compare the result of `userauth_authenticated` with a reference value `expected` of the same type.

```lm2
int: observed := net\ssh\libssh2\userauth_authenticated(session)
int: matches := observed = expected
```

The call runs once. On a mismatch both the actual and expected values remain available.

**C implementation:** [userauth.c:278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-278)

Source: [userauth.c:271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-271) · [libssh2.h:714](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-714) · [LMX adapter: net.lm2:31465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-31465)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_authenticated](https://libssh2.org/libssh2_userauth_authenticated.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_2f63f6fe3c1e96a0"></a>
## `libssh2_userauth_banner`

libssh2_userauth_banner

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `banner` | `@@char` | SSH identification or authentication-banner text set or returned by this operation. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_banner ( LIBSSH2_SESSION * session , char * * banner )
```

**Native result:** `int`.

**Call shape [`libssh2_userauth_banner`](../net.lm2#L30943):**

```lm2
net\ssh\libssh2\userauth_banner(input_session input_banner)
```

<details>
<summary>Details from the library documentation</summary>

Retrieve banner message from server, if available.
When no such message is sent by server or if no authentication attempt has
been made, this function returns LIBSSH2_ERROR_MISSING_AUTH_BANNER.

</details>

**C implementation:** [userauth.c:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-254)

Source: [userauth.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-247) · [libssh2.h:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-712) · [LMX adapter: net.lm2:30935](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30935) · [userauth.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-247)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_banner](https://libssh2.org/libssh2_userauth_banner.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_7f2103dcb411aac4"></a>
## `libssh2_userauth_hostbased_fromfile_ex`

libssh2_userauth_hostbased_fromfile_ex Authenticate using a keypair found in the named files

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `uint` | Length or extent of the data referenced by `username`. † |
| `publickey` | `const: @char` | Local public-key file used for SSH authentication. † |
| `privatekey` | `const: @char` | Local private-key file used to create the SSH authentication signature. † |
| `passphrase` | `const: @char` | Passphrase used to decrypt the supplied private key, when it is encrypted. † |
| `hostname` | `const: @char` | Host name or network address of the peer. † |
| `hostname_len` | `uint` | Length or extent of the data referenced by `hostname`. † |
| `local_username` | `const: @char` | Local account name asserted in host-based SSH authentication. † |
| `local_username_len` | `uint` | Length or extent of the data referenced by `local_username`. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_hostbased_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase , const char * hostname , unsigned int hostname_len , const char * local_username , unsigned int local_username_len )
```

**Native result:** `int`.

**Call shape [`libssh2_userauth_hostbased_fromfile_ex`](../net.lm2#L30682):**

```lm2
net\ssh\libssh2\userauth_hostbased_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase input_hostname input_hostname_len input_local_username input_local_username_len)
```

**C implementation:** [userauth.c:1239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-1239)

Source: [userauth.c:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-1235) · [libssh2.h:756](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-756) · [LMX adapter: net.lm2:30658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30658) · [userauth.c:1235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-1235)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_hostbased_fromfile_ex](https://libssh2.org/libssh2_userauth_hostbased_fromfile_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_5c25bd71c5fa0b69"></a>
## `libssh2_userauth_keyboard_interactive_ex`

response_callback is provided with filled by library prompts array, but client must allocate and fill individual responses. Responses array is already allocated. Responses data will be freed by libssh2 after callback return, but before subsequent callback invocation.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `uint` | Length or extent of the data referenced by `username`. † |
| `response_callback` | `LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC` | Callback supplying responses to the server keyboard-interactive prompts. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_keyboard_interactive_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , LIBSSH2_USERAUTH_KBDINT_RESPONSE_FUNC ( ( * response_callback ) ) )
```

**Native result:** `int`.

**Call form `libssh2_userauth_keyboard_interactive_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

<details>
<summary>Details from the library documentation</summary>

libssh2_userauth_keyboard_interactive_ex

Authenticate using a challenge-response authentication

</details>

**C implementation:** [userauth.c:2374](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2374)

Source: [userauth.c:2368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2368) · [libssh2.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-788) · [LMX description: systems_libssh2.lmx:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-271) · [libssh2.h:795](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-795) · [LMX description: systems_libssh2.lmx:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-271) · [userauth.c:2368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2368) · [libssh2.h:788](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-788) · [LMX description: systems_libssh2.lmx:271](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-271)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_keyboard_interactive_ex](https://libssh2.org/libssh2_userauth_keyboard_interactive_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_39c7acb5656ff490"></a>
## `libssh2_userauth_list`

Userauth API

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `uint` | Length or extent of the data referenced by `username`. † |

**LMX result type:** `@char`.

```c
LIBSSH2_API char * libssh2_userauth_list ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len )
```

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

Use your own SSH server and valid credentials. Check the commands and paths in the source and arguments. Example license — BSD-3-Clause.

**Call shape [`libssh2_userauth_list`](../net.lm2#L30632):**

```lm2
net\ssh\libssh2\userauth_list(input_session input_username input_username_len)
```

<details>
<summary>Details from the library documentation</summary>

libssh2_userauth_list

List authentication methods
Will yield successful login if "none" happens to be allowable for this user
Not a common configuration for any SSH server though
username should be NULL, or a null terminated string

</details>

**C implementation:** [userauth.c:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-238)

Source: [userauth.c:230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-230) · [libssh2.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-708) · [LMX adapter: net.lm2:30622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30622) · [libssh2.h:709](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-709) · [LMX adapter: net.lm2:30622](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30622) · [sftp.c:186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Flibssh2%2Fexample%2Fsftp.c&lang=en#line-186)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_list](https://libssh2.org/libssh2_userauth_list.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_6d47999b1b28d253"></a>
## `libssh2_userauth_password_ex`

libssh2_userauth_password_ex

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `uint` | Length or extent of the data referenced by `username`. † |
| `password` | `const: @char` | Password supplied to the authentication or key-derivation operation. † |
| `password_len` | `uint` | Length or extent of the data referenced by `password`. † |
| `passwd_change_cb` | `LIBSSH2_PASSWD_CHANGEREQ_FUNC` | Callback supplying a replacement password when the server requests a password change. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_password_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * password , unsigned int password_len , LIBSSH2_PASSWD_CHANGEREQ_FUNC ( ( * passwd_change_cb ) ) )
```

**Native result:** `int`.

**Call form `libssh2_userauth_password_ex`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

<details>
<summary>Details from the library documentation</summary>

Plain ol' login

</details>

**C implementation:** [userauth.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-548)

Source: [userauth.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-541) · [libssh2.h:717](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-717) · [LMX description: systems_libssh2.lmx:274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-274) · [userauth.c:541](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-541)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_password_ex](https://libssh2.org/libssh2_userauth_password_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_80c74a563918c3b1"></a>
## `libssh2_userauth_publickey`

libssh2_userauth_publickey_ex Authenticate using an external callback function

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `pubkeydata` | `const: @uchar` | Encoded public key offered to the server for authentication. † |
| `pubkeydata_len` | `size_t` | Length or extent of the data referenced by `pubkeydata`. † |
| `sign_callback` | `LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC` | Application signing callback invoked to produce the authentication signature. † |
| `abstract` | `@@` | Address of application signing context passed through the signing callback contract. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey ( LIBSSH2_SESSION * session , const char * username , const unsigned char * pubkeydata , size_t pubkeydata_len , LIBSSH2_USERAUTH_PUBLICKEY_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

**Native result:** `int`.

**Call form `libssh2_userauth_publickey`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

**C implementation:** [userauth.c:2072](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2072)

Source: [userauth.c:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2068) · [libssh2.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-747) · [LMX description: systems_libssh2.lmx:275](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-275) · [userauth.c:2068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2068)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey](https://libssh2.org/libssh2_userauth_publickey.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_4c6e8a25c016e258"></a>
## `libssh2_userauth_publickey_fromfile_ex`

libssh2_userauth_publickey_fromfile_ex Authenticate using a keypair found in the named files

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `uint` | Length or extent of the data referenced by `username`. † |
| `publickey` | `const: @char` | Local public-key file used for SSH authentication. † |
| `privatekey` | `const: @char` | Local private-key file used to create the SSH authentication signature. † |
| `passphrase` | `const: @char` | Passphrase used to decrypt the supplied private key, when it is encrypted. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey_fromfile_ex ( LIBSSH2_SESSION * session , const char * username , unsigned int username_len , const char * publickey , const char * privatekey , const char * passphrase )
```

**Native result:** `int`.

**Call shape [`libssh2_userauth_publickey_fromfile_ex`](../net.lm2#L30653):**

```lm2
net\ssh\libssh2\userauth_publickey_fromfile_ex(input_session input_username input_username_len input_publickey input_privatekey input_passphrase)
```

**C implementation:** [userauth.c:2047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2047)

Source: [userauth.c:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2043) · [libssh2.h:732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-732) · [LMX adapter: net.lm2:30637](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30637) · [userauth.c:2043](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2043)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey_fromfile_ex](https://libssh2.org/libssh2_userauth_publickey_fromfile_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_53d7382f4479ca49"></a>
## `libssh2_userauth_publickey_frommemory`

libssh2_userauth_publickey_frommemory Authenticate using a keypair from memory

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `size_t` | Length or extent of the data referenced by `username`. † |
| `publickeyfiledata` | `const: @char` | In-memory contents of the public-key file for authentication. † |
| `publickeyfiledata_len` | `size_t` | Length or extent of the data referenced by `publickeyfiledata`. † |
| `privatekeyfiledata` | `const: @char` | In-memory contents of the private-key file for signing. † |
| `privatekeyfiledata_len` | `size_t` | Length or extent of the data referenced by `privatekeyfiledata`. † |
| `passphrase` | `const: @char` | Passphrase used to decrypt the supplied private key, when it is encrypted. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey_frommemory ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const char * publickeyfiledata , size_t publickeyfiledata_len , const char * privatekeyfiledata , size_t privatekeyfiledata_len , const char * passphrase )
```

**Native result:** `int`.

**Call shape [`libssh2_userauth_publickey_frommemory`](../net.lm2#L30617):**

```lm2
net\ssh\libssh2\userauth_publickey_frommemory(input_session input_username input_username_len input_publickeyfiledata input_publickeyfiledata_len input_privatekeyfiledata input_privatekeyfiledata_len input_passphrase)
```

**C implementation:** [userauth.c:2017](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2017)

Source: [userauth.c:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2013) · [libssh2.h:779](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-779) · [LMX adapter: net.lm2:30597](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-30597) · [userauth.c:2013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2013)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey_frommemory](https://libssh2.org/libssh2_userauth_publickey_frommemory.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_440751f915e4f005"></a>
## `libssh2_userauth_publickey_sk`

libssh2_userauth_publickey_sk

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `session` | `@LIBSSH2_SESSION` | SSH session and its negotiated protocol state. † |
| `username` | `const: @char` | User name supplied for authentication or connection setup. † |
| `username_len` | `size_t` | Length or extent of the data referenced by `username`. † |
| `pubkeydata` | `const: @uchar` | Encoded public key offered to the server for authentication. † |
| `pubkeydata_len` | `size_t` | Length or extent of the data referenced by `pubkeydata`. † |
| `privatekeydata` | `const: @char` | In-memory security-key private-key metadata used for authentication. † |
| `privatekeydata_len` | `size_t` | Length or extent of the data referenced by `privatekeydata`. † |
| `passphrase` | `const: @char` | Passphrase used to decrypt the supplied private key, when it is encrypted. † |
| `sign_callback` | `LIBSSH2_USERAUTH_SK_SIGN_FUNC` | Application signing callback invoked to produce the authentication signature. † |
| `abstract` | `@@` | Address of application signing context passed through the signing callback contract. † |

**LMX result type:** `int`.

```c
LIBSSH2_API int libssh2_userauth_publickey_sk ( LIBSSH2_SESSION * session , const char * username , size_t username_len , const unsigned char * pubkeydata , size_t pubkeydata_len , const char * privatekeydata , size_t privatekeydata_len , const char * passphrase , LIBSSH2_USERAUTH_SK_SIGN_FUNC ( ( * sign_callback ) ) , void * * abstract )
```

**Native result:** `int`.

**Call form `libssh2_userauth_publickey_sk`:** source types are resolved; a native adapter body and its admission have not been generated for this retained contract

<details>
<summary>Details from the library documentation</summary>

Authenticate using an external callback function

</details>

**C implementation:** [userauth.c:2393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2393)

Source: [userauth.c:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2387) · [libssh2.h:808](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-808) · [LMX description: systems_libssh2.lmx:279](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fsystems_libssh2.lmx&lang=en#line-279) · [userauth.c:2387](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fuserauth.c&lang=en#line-2387)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_userauth_publickey_sk](https://libssh2.org/libssh2_userauth_publickey_sk.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_9de08b4af9d25c94"></a>
## `libssh2_version`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `req_version_num` | `int` | Minimum libssh2 version required, encoded as the numeric version constant. † |

**LMX result type:** `const: @char`.

```c
LIBSSH2_API const char * libssh2_version ( int req_version_num )
```

**Native result:** `const char *`.

**Call shape [`libssh2_version`](../net.lm2#L29755):**

```lm2
net\ssh\libssh2\version(input_req_version_num)
```

<a id="worked-capi_9de08b4af9d25c94"></a>
**LMX example · `libssh2_version`**

Save the address returned by `version` and check it before accessing the data.

```lm2
const: @char: address := net\ssh\libssh2\version(req_version_num)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [version.c:43](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fversion.c&lang=en#line-43)

Source: [libssh2.h:1076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Finclude%2Flibssh2.h&lang=en#line-1076) · [LMX adapter: net.lm2:29750](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fnet.lm2&lang=en#line-29750)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_version](https://libssh2.org/libssh2_version.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)


<a id="method-capi_1db83bfcf9a7d16e"></a>
## `session_init_ex`

Allocates an SSH session with optional allocation, release and reallocation callbacks and their shared context.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `my_alloc` | `LIBSSH2_ALLOC_FUNC` | Memory allocation function. |
| `my_free` | `LIBSSH2_FREE_FUNC` | Memory release function. |
| `my_realloc` | `LIBSSH2_REALLOC_FUNC` | Function that resizes an allocation. |
| `abstract` | `@` | Application data passed to the session callbacks. |

**LMX result type:** `@LIBSSH2_SESSION`.

```c
libssh2_session_init_ex(my_alloc, my_free, my_realloc, abstract);
```

**Call shape [`session_init_ex`](../typed/net.lm2#L75):**

```lm2
net\ssh\libssh2\session_init_ex(input_my_alloc input_my_free input_my_realloc input_abstract)
```

<a id="worked-capi_1db83bfcf9a7d16e"></a>
**LMX example · `session_init_ex`**

After initializing libssh2, create an SSH session using its default allocator. Pass three null function pointers and a null context.

```lm2
@net\ssh\libssh2\LIBSSH2_SESSION: session := net\ssh\libssh2\session_init_ex(0 0 0 0)
int: created := session != 0
```

A nonzero address means the session exists. Connecting to a server is a separate step. Call session_free when finished.

**C implementation** [session.c:442 (libssh2_session_init_ex)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibssh2%2Fsrc%2Fsession.c&lang=en#line-442)

**Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: SSH](https://en.wikipedia.org/wiki/SSH) · [Documentation: libssh2_session_init_ex](https://libssh2.org/libssh2_session_init_ex.html) · [Repository: libssh2](https://github.com/libssh2/libssh2)
