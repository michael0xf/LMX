# SSH connections

SSH connections — the libssh2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\ssh`.

Establish an SSH session, verify the remote peer’s key and authenticate the user. Then open command or data channels; SFTP provides a separate file-operation interface over the session.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libssh2 | [Help](../../docs/core_catalog/bindings/systems_libssh2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_libssh2.lm3) | SSH2 connections, remote commands and SCP/SFTP file transfer. |

## Contents

- [Sessions and connections](#purpose-session)
- [Authentication and keys](#purpose-authentication)
- [Channels and commands](#purpose-channels)
- [File transfer](#purpose-files)
- [Configuration, resources and diagnostics](#purpose-resources)

<a id="purpose-session"></a>
## Sessions and connections

Create an SSH session over the transport and perform a handshake before authentication and channel creation.

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `banner`, `blocking` | session is the SSH session to configure; banner supplies the greeting and blocking selects blocking mode. |
| `cbtype`, `callback`, `errcode`, `errmsg` | cbtype selects the callback role. Set_last_error stores errcode and errmsg in the session. |
| `want_reply`, `interval`, `timeout` | want_reply requests a keepalive reply; interval is seconds between checks. Set_timeout takes milliseconds and 0 disables the timeout. Set_read_timeout takes seconds; a value ≤ 0 selects 60 seconds. |

- [`net\ssh\libssh2_keepalive_config`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1886)
- [`net\ssh\libssh2_session_banner_set`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2296)
- [`net\ssh\libssh2_session_callback_set`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2321)
- [`net\ssh\libssh2_session_callback_set2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2335)
- [`net\ssh\libssh2_session_set_blocking`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2522)
- [`net\ssh\libssh2_session_set_last_error`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2535)
- [`net\ssh\libssh2_session_set_read_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2549)
- [`net\ssh\libssh2_session_set_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2562)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `sock`, `flag`, `value` | session is the SSH session; handshake/startup uses the already connected socket sock. flag/value selects and sets a session property. |
| `reason`, `description`, `lang`, `seconds_to_next` | Disconnect sends the reason code, description, and message language. Keepalive_send returns seconds until the next check through seconds_to_next. |
| `errmsg`, `errmsg_len`, `want_buf` | Last_error returns text and its byte length; want_buf requests an allocated copy instead of the internal pointer. Release the copy with libssh2_free. |
| `method_type`, `prefs`, `algs` | method_type selects an algorithm category. prefs supplies preferences, methods returns the negotiated algorithm, and supported_algs returns available names through algs. |

- [`net\ssh\libssh2_keepalive_send`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1900)
- [`net\ssh\libssh2_session_abstract`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2272)
- [`net\ssh\libssh2_session_disconnect_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2349)
- [`net\ssh\libssh2_session_flag`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2364)
- [`net\ssh\libssh2_session_handshake`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2426)
- [`net\ssh\libssh2_session_last_errno`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2468)
- [`net\ssh\libssh2_session_last_error`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2480)
- [`net\ssh\libssh2_session_method_pref`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2495)
- [`net\ssh\libssh2_session_methods`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2509)
- [`net\ssh\libssh2_session_startup`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2575)
- [`net\ssh\libssh2_session_supported_algs`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2588)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`session` is an existing session; the query returns its banner, blocking mode, or timeout. Get_timeout returns milliseconds; get_read_timeout returns seconds.

- [`net\ssh\libssh2_session_banner_get`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2284)
- [`net\ssh\libssh2_session_get_blocking`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2390)
- [`net\ssh\libssh2_session_get_read_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2402)
- [`net\ssh\libssh2_session_get_timeout`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2414)

<a id="example-capi_a6a231b558cfc21e"></a>
#### Example: `net\ssh\libssh2_session_get_blocking`

Set a fresh session to nonblocking mode and read back the mode flag.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_libssh2\capi_a6a231b558cfc21e(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_session` | A valid newly allocated LIBSSH2_SESSION after libssh2_session_set_blocking(session,0). |

Conditions of this example:

- Initialize the library and allocate the session successfully. No socket, handshake or remote host is needed for this accessor.
- The fixture owns the session and frees it through libssh2_session_free before ending the library lifecycle.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L45) · [LMX test](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L62)


### Completion and release

Completion operations close an exchange or release resources owned by an object.

`session` is the SSH session to free; a successful return ends its lifetime.

- [`net\ssh\libssh2_session_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2378)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `my_alloc`, `my_free`, `my_realloc` | Optional allocation, release, and resizing functions for the new session; NULL selects the default function. |
| `abstract` | User pointer associated with the session and supplied to its callbacks. |

- [`net\ssh\libssh2_session_init_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2453)

<a id="purpose-authentication"></a>
## Authentication and keys

The selected authentication method associates a user with a password, key or responses to server challenges.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `agent`, `channel`, `pkey`, `hosts` | Session, agent connection, channel, public-key subsystem, and known-host collection select the operation object. |
| `identity`, `username`, `username_len`, `password`, `password_len`, `passphrase`, `hostname`, `hostname_len`, `local_username`, `local_username_len` | identity selects an agent key. User/host names and password carry byte lengths where supplied; passphrase unlocks an encrypted private key. |
| `publickey`, `privatekey`, `publickeyfiledata`, `publickeyfiledata_len`, `privatekeyfiledata`, `privatekeyfiledata_len`, `pubkeydata`, `pubkeydata_len`, `privatekeydata`, `privatekeydata_len` | In fromfile, publickey/privatekey are file paths. In frommemory and variants with pubkeydata/privatekeydata, the inputs are key bytes with separate lengths. |
| `passwd_change_cb`, `response_callback`, `sign_callback`, `abstract` | Callbacks handle password changes, keyboard-interactive responses, and signing; abstract associates user data with the signing callback. |
| `data`, `d_len`, `method`, `method_len`, `sig`, `s_len`, `hash_type` | Agent_sign signs d_len bytes of data using method and returns an allocated signature through sig and its length through s_len. hash_type selects the server-key hash. |
| `host`, `port`, `salt`, `key`, `keylen`, `typemask`, `store`, `knownhost`, `entry` | Host/port and a key of the supplied length identify the record to check. typemask specifies host/key encoding; salt is used for a hashed host. Add/check returns the record through store/knownhost; del takes entry. |
| `filename`, `line`, `len`, `type`, `known`, `buffer`, `buflen`, `outlen`, `comment`, `commentlen` | Readfile/writeline reads or writes records in format type; line/comment have byte lengths. Writeline formats known into buffer of capacity buflen and reports outlen. For session_hostkey, len/type are key-length/type outputs. |
| `name`, `name_len`, `blob`, `blob_len`, `attrs`, `num_attrs`, `overwrite`, `num_keys`, `pkey_list`, `banner` | Public-key management takes a name, binary data, and num_attrs attributes; overwrite permits replacement. List_fetch returns num_keys records through pkey_list. Userauth_banner returns a greeting through banner. |

- [`net\ssh\libssh2_agent_connect`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1249)
- [`net\ssh\libssh2_agent_disconnect`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1261)
- [`net\ssh\libssh2_agent_list_identities`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1323)
- [`net\ssh\libssh2_agent_sign`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1348)
- [`net\ssh\libssh2_agent_userauth`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1367)
- [`net\ssh\libssh2_channel_request_auth_agent`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1664)
- [`net\ssh\libssh2_hostkey_hash`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1873)
- [`net\ssh\libssh2_knownhost_add`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1913)
- [`net\ssh\libssh2_knownhost_addc`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1931)
- [`net\ssh\libssh2_knownhost_check`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1951)
- [`net\ssh\libssh2_knownhost_checkp`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1968)
- [`net\ssh\libssh2_knownhost_del`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1986)
- [`net\ssh\libssh2_knownhost_readfile`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2037)
- [`net\ssh\libssh2_knownhost_readline`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2051)
- [`net\ssh\libssh2_knownhost_writefile`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2066)
- [`net\ssh\libssh2_knownhost_writeline`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2080)
- [`net\ssh\libssh2_publickey_add_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2124)
- [`net\ssh\libssh2_publickey_list_fetch`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2155)
- [`net\ssh\libssh2_publickey_remove_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2182)
- [`net\ssh\libssh2_session_hostkey`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2439)
- [`net\ssh\libssh2_userauth_authenticated`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2999)
- [`net\ssh\libssh2_userauth_banner`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3011)
- [`net\ssh\libssh2_userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3024)
- [`net\ssh\libssh2_userauth_keyboard_interactive_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3045)
- [`net\ssh\libssh2_userauth_list`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3060)
- [`net\ssh\libssh2_userauth_password_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3074)
- [`net\ssh\libssh2_userauth_publickey`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3091)
- [`net\ssh\libssh2_userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3108)
- [`net\ssh\libssh2_userauth_publickey_frommemory`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3125)
- [`net\ssh\libssh2_userauth_publickey_sk`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3144)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `agent`, `hosts` | Agent object or known-host collection released by the corresponding free function. |
| `pkey`, `pkey_list` | List_free releases pkey_list obtained from subsystem pkey; shutdown closes the subsystem itself. |

- [`net\ssh\libssh2_agent_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1273)
- [`net\ssh\libssh2_knownhost_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1999)
- [`net\ssh\libssh2_publickey_list_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2169)
- [`net\ssh\libssh2_publickey_shutdown`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2198)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `agent`, `hosts` | Agent object or known-host collection to enumerate; get_identity_path returns the agent socket path. |
| `prev`, `store` | prev is the previous record, or NULL to start enumeration; store receives the next record. |

- [`net\ssh\libssh2_agent_get_identity`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1285)
- [`net\ssh\libssh2_agent_get_identity_path`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1299)
- [`net\ssh\libssh2_knownhost_get`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2011)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`session` is the session associated with the new agent, known-host collection, or public-key subsystem.

- [`net\ssh\libssh2_agent_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1311)
- [`net\ssh\libssh2_knownhost_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2025)
- [`net\ssh\libssh2_publickey_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2143)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`agent` is the agent object; `path` supplies its socket path for the subsequent connection.

- [`net\ssh\libssh2_agent_set_identity_path`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1335)

<a id="purpose-channels"></a>
## Channels and commands

A channel retains an individual exchange inside an SSH session, including commands, shells and forwarding.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel` is the channel: close starts closing it, wait_closed waits for completion, and free releases the channel object.

- [`net\ssh\libssh2_channel_close`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1410)
- [`net\ssh\libssh2_channel_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1518)
- [`net\ssh\libssh2_channel_wait_closed`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1767)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `channel`, `listener` | The session creates channels; channel is an active channel, while listener accepts or cancels remote forwarding. |
| `host`, `port`, `socket_path`, `shost`, `sport`, `bound_port`, `queue_maxsize` | host/port or socket_path selects the destination; shost/sport describes the connection origin. Listen returns the bound port through bound_port, and queue_maxsize limits the queue. |
| `channel_type`, `channel_type_len`, `window_size`, `packet_size`, `request`, `request_len`, `message`, `message_len` | Open takes the channel type, initial window, and maximum packet size. Process_startup supplies request, such as exec; message holds request data. String lengths and sizes are bytes. |
| `stream_id`, `streamid`, `buf`, `buflen`, `extended`, `ignore_mode` | Read fills buf and write reads it; buflen is bytes. stream_id/streamid selects a channel stream; extended selects extended data and ignore_mode controls its handling. |
| `adjustment`, `force`, `storewindow`, `read_avail`, `window_size_initial` | adjustment increases the receive window in bytes; force requests immediate transmission of the change. Outputs report the new/initial window and available readable bytes. |
| `term`, `term_len`, `modes`, `modes_len`, `width`, `height`, `width_px`, `height_px` | PTY takes a terminal name and encoded modes with byte lengths; width/height are columns/rows and width_px/height_px are pixels. |
| `signame`, `signame_len`, `single_connection`, `auth_proto`, `auth_cookie`, `screen_number` | signame identifies the signal to send. For X11, single_connection limits connections, auth_proto/auth_cookie supplies authentication, and screen_number selects the screen. |

- [`net\ssh\libssh2_channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1422)
- [`net\ssh\libssh2_channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1437)
- [`net\ssh\libssh2_channel_eof`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1453)
- [`net\ssh\libssh2_channel_flush_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1465)
- [`net\ssh\libssh2_channel_forward_accept`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1478)
- [`net\ssh\libssh2_channel_forward_cancel`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1490)
- [`net\ssh\libssh2_channel_forward_listen_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1502)
- [`net\ssh\libssh2_channel_handle_extended_data`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1560)
- [`net\ssh\libssh2_channel_handle_extended_data2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1573)
- [`net\ssh\libssh2_channel_open_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1586)
- [`net\ssh\libssh2_channel_process_startup`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1604)
- [`net\ssh\libssh2_channel_read_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1620)
- [`net\ssh\libssh2_channel_receive_window_adjust`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1635)
- [`net\ssh\libssh2_channel_receive_window_adjust2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1649)
- [`net\ssh\libssh2_channel_request_pty_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1676)
- [`net\ssh\libssh2_channel_send_eof`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1712)
- [`net\ssh\libssh2_channel_signal_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1753)
- [`net\ssh\libssh2_channel_wait_eof`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1779)
- [`net\ssh\libssh2_channel_window_read_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1791)
- [`net\ssh\libssh2_channel_window_write_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1805)
- [`net\ssh\libssh2_channel_write_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1818)
- [`net\ssh\libssh2_channel_x11_req_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1833)
- [`net\ssh\libssh2_poll_channel_read`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2111)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `sftp` | channel is the remote-process channel; sftp is the subsystem whose channel get_channel returns. |
| `exitsignal`, `exitsignal_len`, `errmsg`, `errmsg_len`, `langtag`, `langtag_len` | Outputs receive the exit signal, error description, and language with separate byte lengths. |
| `width`, `height`, `width_px`, `height_px` | Request_pty_size changes terminal dimensions: columns/rows and optional pixel dimensions. |

- [`net\ssh\libssh2_channel_get_exit_signal`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1530)
- [`net\ssh\libssh2_channel_get_exit_status`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1548)
- [`net\ssh\libssh2_channel_request_pty_size_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1696)
- [`net\ssh\libssh2_sftp_get_channel`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2653)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `blocking` | Channel and blocking-mode flag; the mode is associated with the session containing the channel. |
| `varname`, `varname_len`, `value`, `value_len` | Remote-process environment variable name and value, each with its byte length. |

- [`net\ssh\libssh2_channel_set_blocking`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1724)
- [`net\ssh\libssh2_channel_setenv_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1737)

<a id="purpose-files"></a>
## File transfer

SFTP and SCP provide file transfers with their own handles and transfer state.

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `sftp`, `handle` | SCP session, SFTP subsystem, or open file/directory handle selects the operation object. |
| `path`, `path_len`, `filename`, `filename_len`, `source_filename`, `srouce_filename_len`, `dest_filename`, `dest_filename_len` | Paths select a file, directory, or rename source/destination; paired lengths are bytes. srouce_filename_len retains the native API spelling. |
| `flags`, `mode`, `open_type`, `size`, `mtime`, `atime` | flags selects open/rename behavior, mode permissions, and open_type file versus directory. SCP takes byte size and modification/access times in Unix seconds. |
| `sb`, `attrs`, `setstat`, `stat_type`, `st` | SCP recv fills sb. Stat/fstat reads or writes attrs according to stat_type/setstat; open_ex_r and readdir return attrs. Statvfs writes filesystem information to st. |
| `buffer`, `buffer_maxlen`, `count`, `longentry`, `longentry_maxlen`, `offset` | Read/readdir fills buffer with buffer_maxlen capacity; write reads count bytes. Readdir can return a long listing entry in longentry. Seek sets absolute byte offset offset. |
| `target`, `target_len`, `link_type` | link_type selects link creation, reading, or path resolution; target is an input path when creating or an output buffer of target_len capacity when reading. |

- [`net\ssh\libssh2_scp_recv`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2210)
- [`net\ssh\libssh2_scp_recv2`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2224)
- [`net\ssh\libssh2_scp_send64`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2238)
- [`net\ssh\libssh2_scp_send_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2255)
- [`net\ssh\libssh2_session_block_directions`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2309)
- [`net\ssh\libssh2_sftp_fstat_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2614)
- [`net\ssh\libssh2_sftp_fstatvfs`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2628)
- [`net\ssh\libssh2_sftp_fsync`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2641)
- [`net\ssh\libssh2_sftp_last_error`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2677)
- [`net\ssh\libssh2_sftp_mkdir_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2689)
- [`net\ssh\libssh2_sftp_open_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2704)
- [`net\ssh\libssh2_sftp_open_ex_r`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2721)
- [`net\ssh\libssh2_sftp_posix_rename_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2739)
- [`net\ssh\libssh2_sftp_read`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2755)
- [`net\ssh\libssh2_sftp_readdir_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2769)
- [`net\ssh\libssh2_sftp_rename_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2786)
- [`net\ssh\libssh2_sftp_rmdir_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2803)
- [`net\ssh\libssh2_sftp_seek`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2817)
- [`net\ssh\libssh2_sftp_seek64`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2830)
- [`net\ssh\libssh2_sftp_stat_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2855)
- [`net\ssh\libssh2_sftp_statvfs`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2871)
- [`net\ssh\libssh2_sftp_symlink_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2886)
- [`net\ssh\libssh2_sftp_tell`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2903)
- [`net\ssh\libssh2_sftp_tell64`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2915)
- [`net\ssh\libssh2_sftp_unlink_ex`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2927)
- [`net\ssh\libssh2_sftp_write`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2941)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`handle` is the file/directory to close; `sftp` is the file-transfer subsystem to shut down.

- [`net\ssh\libssh2_sftp_close_handle`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2602)
- [`net\ssh\libssh2_sftp_shutdown`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2843)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`session` is the established SSH session in which the SFTP subsystem is created.

- [`net\ssh\libssh2_sftp_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2665)

<a id="purpose-resources"></a>
## Configuration, resources and diagnostics

Settings determine operating mode; error codes and text describe session-operation outcomes.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `banner`, `flags`, `req_version_num` | session selects the session; banner supplies its greeting. flags controls global initialization; req_version_num is the minimum version requested from version. |
| `src`, `src_len`, `dest`, `dest_len`, `ptr` | Base64_decode reads src_len bytes and returns allocated bytes through dest and their length through dest_len. Libssh2_free releases ptr for the corresponding session. |
| `fds`, `nfds`, `timeout` | Poll checks nfds descriptors in fds; timeout limits waiting in milliseconds. |
| `data`, `data_len`, `sig`, `sig_len`, `abstract` | Security-key signing reads data_len bytes from data, uses abstract state, and returns the signature and length through sig/sig_len. |
| `bitmask`, `context`, `callback` | bitmask selects trace categories; callback receives messages and user context. |

- [`net\ssh\libssh2_banner_set`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1381)
- [`net\ssh\libssh2_base64_decode`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1394)
- [`net\ssh\libssh2_crypto_engine`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1849)
- [`net\ssh\libssh2_exit`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1234)
- [`net\ssh\libssh2_free`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1860)
- [`net\ssh\libssh2_init`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L1239)
- [`net\ssh\libssh2_poll`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2097)
- [`net\ssh\libssh2_sign_sk`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2955)
- [`net\ssh\libssh2_trace`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2972)
- [`net\ssh\libssh2_trace_sethandler`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L2985)
- [`net\ssh\libssh2_version`](../../docs/core_catalog/bindings/systems_libssh2.lm3#L3165)

[All operator groups](../operators.en.md)
