# SSH connections

SSH connections — the libssh2 library.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `net\ssh`.

Establish an SSH session, verify the remote peer’s key and authenticate the user. Then open command or data channels; SFTP provides a separate file-operation interface over the session.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| libssh2 | [Help](../../docs/core_catalog/bindings/systems_libssh2.help.lmx) | [Adapters](../../docs/core_catalog/bindings/net.lm2#L35373) | SSH2 connections, remote commands and SCP/SFTP file transfer. |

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

- [`net\ssh\keepalive_config`](../../docs/core_catalog/bindings/net.lm2#L38426)
- [`net\ssh\session_banner_set`](../../docs/core_catalog/bindings/net.lm2#L38454)
- [`net\ssh\session_callback_set`](../../docs/core_catalog/bindings/net.lm2#L38456)
- [`net\ssh\session_callback_set2`](../../docs/core_catalog/bindings/net.lm2#L38457)
- [`net\ssh\session_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L38471)
- [`net\ssh\session_set_last_error`](../../docs/core_catalog/bindings/net.lm2#L38472)
- [`net\ssh\session_set_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L38473)
- [`net\ssh\session_set_timeout`](../../docs/core_catalog/bindings/net.lm2#L38474)

### Operations on working state

The following methods operate on the selected family’s state and data.

| Arguments | Purpose and use |
| --- | --- |
| `session`, `sock`, `flag`, `value` | session is the SSH session; handshake/startup uses the already connected socket sock. flag/value selects and sets a session property. |
| `reason`, `description`, `lang`, `seconds_to_next` | Disconnect sends the reason code, description, and message language. Keepalive_send returns seconds until the next check through seconds_to_next. |
| `errmsg`, `errmsg_len`, `want_buf` | Last_error returns text and its byte length; want_buf requests an allocated copy instead of the internal pointer. Release the copy with libssh2_free. |
| `method_type`, `prefs`, `algs` | method_type selects an algorithm category. prefs supplies preferences, methods returns the negotiated algorithm, and supported_algs returns available names through algs. |

- [`net\ssh\keepalive_send`](../../docs/core_catalog/bindings/net.lm2#L38427)
- [`net\ssh\session_abstract`](../../docs/core_catalog/bindings/net.lm2#L38452)
- [`net\ssh\session_disconnect_ex`](../../docs/core_catalog/bindings/net.lm2#L38458)
- [`net\ssh\session_flag`](../../docs/core_catalog/bindings/net.lm2#L38459)
- [`net\ssh\session_handshake`](../../docs/core_catalog/bindings/net.lm2#L38464)
- [`net\ssh\session_last_errno`](../../docs/core_catalog/bindings/net.lm2#L38467)
- [`net\ssh\session_last_error`](../../docs/core_catalog/bindings/net.lm2#L38468)
- [`net\ssh\session_method_pref`](../../docs/core_catalog/bindings/net.lm2#L38469)
- [`net\ssh\session_methods`](../../docs/core_catalog/bindings/net.lm2#L38470)
- [`net\ssh\session_startup`](../../docs/core_catalog/bindings/net.lm2#L38475)
- [`net\ssh\session_supported_algs`](../../docs/core_catalog/bindings/net.lm2#L38476)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

`session` is an existing session; the query returns its banner, blocking mode, or timeout. Get_timeout returns milliseconds; get_read_timeout returns seconds.

- [`net\ssh\session_banner_get`](../../docs/core_catalog/bindings/net.lm2#L38453)
- [`net\ssh\session_get_blocking`](../../docs/core_catalog/bindings/net.lm2#L38461)
- [`net\ssh\session_get_read_timeout`](../../docs/core_catalog/bindings/net.lm2#L38462)
- [`net\ssh\session_get_timeout`](../../docs/core_catalog/bindings/net.lm2#L38463)

<a id="example-capi_a6a231b558cfc21e"></a>
#### Example: `net\ssh\session_get_blocking`

Set a fresh session to nonblocking mode and read back the mode flag.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: net\ssh\libssh2\prepared\session_get_blocking(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_session` | A valid newly allocated LIBSSH2_SESSION after libssh2_session_set_blocking(session,0). |

Conditions of this example:

- Initialize the library and allocate the session successfully. No socket, handshake or remote host is needed for this accessor.
- The fixture owns the session and frees it through libssh2_session_free before ending the library lifecycle.

The example check expects: `0`.

[LMX example](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L47) · [LMX test](../../docs/core_catalog/bindings/systems_libssh2.help.lmx#L63)


### Completion and release

Completion operations close an exchange or release resources owned by an object.

`session` is the SSH session to free; a successful return ends its lifetime.

- [`net\ssh\session_free`](../../docs/core_catalog/bindings/net.lm2#L38460)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

| Arguments | Purpose and use |
| --- | --- |
| `my_alloc`, `my_free`, `my_realloc` | Optional allocation, release, and resizing functions for the new session; NULL selects the default function. |
| `abstract` | User pointer associated with the session and supplied to its callbacks. |

- [`net\ssh\session_init_ex`](../../docs/core_catalog/bindings/net.lm2#L38466)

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

- [`net\ssh\agent_connect`](../../docs/core_catalog/bindings/net.lm2#L38378)
- [`net\ssh\agent_disconnect`](../../docs/core_catalog/bindings/net.lm2#L38379)
- [`net\ssh\agent_list_identities`](../../docs/core_catalog/bindings/net.lm2#L38384)
- [`net\ssh\agent_sign`](../../docs/core_catalog/bindings/net.lm2#L38386)
- [`net\ssh\agent_userauth`](../../docs/core_catalog/bindings/net.lm2#L38387)
- [`net\ssh\channel_request_auth_agent`](../../docs/core_catalog/bindings/net.lm2#L38408)
- [`net\ssh\hostkey_hash`](../../docs/core_catalog/bindings/net.lm2#L38424)
- [`net\ssh\knownhost_add`](../../docs/core_catalog/bindings/net.lm2#L38428)
- [`net\ssh\knownhost_addc`](../../docs/core_catalog/bindings/net.lm2#L38429)
- [`net\ssh\knownhost_check`](../../docs/core_catalog/bindings/net.lm2#L38430)
- [`net\ssh\knownhost_checkp`](../../docs/core_catalog/bindings/net.lm2#L38431)
- [`net\ssh\knownhost_del`](../../docs/core_catalog/bindings/net.lm2#L38432)
- [`net\ssh\knownhost_readfile`](../../docs/core_catalog/bindings/net.lm2#L38436)
- [`net\ssh\knownhost_readline`](../../docs/core_catalog/bindings/net.lm2#L38437)
- [`net\ssh\knownhost_writefile`](../../docs/core_catalog/bindings/net.lm2#L38438)
- [`net\ssh\knownhost_writeline`](../../docs/core_catalog/bindings/net.lm2#L38439)
- [`net\ssh\publickey_add_ex`](../../docs/core_catalog/bindings/net.lm2#L38442)
- [`net\ssh\publickey_list_fetch`](../../docs/core_catalog/bindings/net.lm2#L38444)
- [`net\ssh\publickey_remove_ex`](../../docs/core_catalog/bindings/net.lm2#L38446)
- [`net\ssh\session_hostkey`](../../docs/core_catalog/bindings/net.lm2#L38465)
- [`net\ssh\userauth_authenticated`](../../docs/core_catalog/bindings/net.lm2#L38505)
- [`net\ssh\userauth_banner`](../../docs/core_catalog/bindings/net.lm2#L38506)
- [`net\ssh\userauth_hostbased_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L38507)
- [`net\ssh\userauth_keyboard_interactive_ex`](../../docs/core_catalog/bindings/net.lm2#L38508)
- [`net\ssh\userauth_list`](../../docs/core_catalog/bindings/net.lm2#L38509)
- [`net\ssh\userauth_password_ex`](../../docs/core_catalog/bindings/net.lm2#L38510)
- [`net\ssh\userauth_publickey`](../../docs/core_catalog/bindings/net.lm2#L38511)
- [`net\ssh\userauth_publickey_fromfile_ex`](../../docs/core_catalog/bindings/net.lm2#L38512)
- [`net\ssh\userauth_publickey_frommemory`](../../docs/core_catalog/bindings/net.lm2#L38513)
- [`net\ssh\userauth_publickey_sk`](../../docs/core_catalog/bindings/net.lm2#L38514)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

| Arguments | Purpose and use |
| --- | --- |
| `agent`, `hosts` | Agent object or known-host collection released by the corresponding free function. |
| `pkey`, `pkey_list` | List_free releases pkey_list obtained from subsystem pkey; shutdown closes the subsystem itself. |

- [`net\ssh\agent_free`](../../docs/core_catalog/bindings/net.lm2#L38380)
- [`net\ssh\knownhost_free`](../../docs/core_catalog/bindings/net.lm2#L38433)
- [`net\ssh\publickey_list_free`](../../docs/core_catalog/bindings/net.lm2#L38445)
- [`net\ssh\publickey_shutdown`](../../docs/core_catalog/bindings/net.lm2#L38447)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `agent`, `hosts` | Agent object or known-host collection to enumerate; get_identity_path returns the agent socket path. |
| `prev`, `store` | prev is the previous record, or NULL to start enumeration; store receives the next record. |

- [`net\ssh\agent_get_identity`](../../docs/core_catalog/bindings/net.lm2#L38381)
- [`net\ssh\agent_get_identity_path`](../../docs/core_catalog/bindings/net.lm2#L38382)
- [`net\ssh\knownhost_get`](../../docs/core_catalog/bindings/net.lm2#L38434)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`session` is the session associated with the new agent, known-host collection, or public-key subsystem.

- [`net\ssh\agent_init`](../../docs/core_catalog/bindings/net.lm2#L38383)
- [`net\ssh\knownhost_init`](../../docs/core_catalog/bindings/net.lm2#L38435)
- [`net\ssh\publickey_init`](../../docs/core_catalog/bindings/net.lm2#L38443)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

`agent` is the agent object; `path` supplies its socket path for the subsequent connection.

- [`net\ssh\agent_set_identity_path`](../../docs/core_catalog/bindings/net.lm2#L38385)

<a id="purpose-channels"></a>
## Channels and commands

A channel retains an individual exchange inside an SSH session, including commands, shells and forwarding.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`channel` is the channel: close starts closing it, wait_closed waits for completion, and free releases the channel object.

- [`net\ssh\channel_close`](../../docs/core_catalog/bindings/net.lm2#L38390)
- [`net\ssh\channel_free`](../../docs/core_catalog/bindings/net.lm2#L38398)
- [`net\ssh\channel_wait_closed`](../../docs/core_catalog/bindings/net.lm2#L38415)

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

- [`net\ssh\channel_direct_streamlocal_ex`](../../docs/core_catalog/bindings/net.lm2#L38391)
- [`net\ssh\channel_direct_tcpip_ex`](../../docs/core_catalog/bindings/net.lm2#L38392)
- [`net\ssh\channel_eof`](../../docs/core_catalog/bindings/net.lm2#L38393)
- [`net\ssh\channel_flush_ex`](../../docs/core_catalog/bindings/net.lm2#L38394)
- [`net\ssh\channel_forward_accept`](../../docs/core_catalog/bindings/net.lm2#L38395)
- [`net\ssh\channel_forward_cancel`](../../docs/core_catalog/bindings/net.lm2#L38396)
- [`net\ssh\channel_forward_listen_ex`](../../docs/core_catalog/bindings/net.lm2#L38397)
- [`net\ssh\channel_handle_extended_data`](../../docs/core_catalog/bindings/net.lm2#L38401)
- [`net\ssh\channel_handle_extended_data2`](../../docs/core_catalog/bindings/net.lm2#L38402)
- [`net\ssh\channel_open_ex`](../../docs/core_catalog/bindings/net.lm2#L38403)
- [`net\ssh\channel_process_startup`](../../docs/core_catalog/bindings/net.lm2#L38404)
- [`net\ssh\channel_read_ex`](../../docs/core_catalog/bindings/net.lm2#L38405)
- [`net\ssh\channel_receive_window_adjust`](../../docs/core_catalog/bindings/net.lm2#L38406)
- [`net\ssh\channel_receive_window_adjust2`](../../docs/core_catalog/bindings/net.lm2#L38407)
- [`net\ssh\channel_request_pty_ex`](../../docs/core_catalog/bindings/net.lm2#L38409)
- [`net\ssh\channel_send_eof`](../../docs/core_catalog/bindings/net.lm2#L38411)
- [`net\ssh\channel_signal_ex`](../../docs/core_catalog/bindings/net.lm2#L38414)
- [`net\ssh\channel_wait_eof`](../../docs/core_catalog/bindings/net.lm2#L38416)
- [`net\ssh\channel_window_read_ex`](../../docs/core_catalog/bindings/net.lm2#L38417)
- [`net\ssh\channel_window_write_ex`](../../docs/core_catalog/bindings/net.lm2#L38418)
- [`net\ssh\channel_write_ex`](../../docs/core_catalog/bindings/net.lm2#L38419)
- [`net\ssh\channel_x11_req_ex`](../../docs/core_catalog/bindings/net.lm2#L38420)
- [`net\ssh\poll_channel_read`](../../docs/core_catalog/bindings/net.lm2#L38441)

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `sftp` | channel is the remote-process channel; sftp is the subsystem whose channel get_channel returns. |
| `exitsignal`, `exitsignal_len`, `errmsg`, `errmsg_len`, `langtag`, `langtag_len` | Outputs receive the exit signal, error description, and language with separate byte lengths. |
| `width`, `height`, `width_px`, `height_px` | Request_pty_size changes terminal dimensions: columns/rows and optional pixel dimensions. |

- [`net\ssh\channel_get_exit_signal`](../../docs/core_catalog/bindings/net.lm2#L38399)
- [`net\ssh\channel_get_exit_status`](../../docs/core_catalog/bindings/net.lm2#L38400)
- [`net\ssh\channel_request_pty_size_ex`](../../docs/core_catalog/bindings/net.lm2#L38410)
- [`net\ssh\sftp_get_channel`](../../docs/core_catalog/bindings/net.lm2#L38481)

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

| Arguments | Purpose and use |
| --- | --- |
| `channel`, `blocking` | Channel and blocking-mode flag; the mode is associated with the session containing the channel. |
| `varname`, `varname_len`, `value`, `value_len` | Remote-process environment variable name and value, each with its byte length. |

- [`net\ssh\channel_set_blocking`](../../docs/core_catalog/bindings/net.lm2#L38412)
- [`net\ssh\channel_setenv_ex`](../../docs/core_catalog/bindings/net.lm2#L38413)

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

- [`net\ssh\scp_recv`](../../docs/core_catalog/bindings/net.lm2#L38448)
- [`net\ssh\scp_recv2`](../../docs/core_catalog/bindings/net.lm2#L38449)
- [`net\ssh\scp_send64`](../../docs/core_catalog/bindings/net.lm2#L38450)
- [`net\ssh\scp_send_ex`](../../docs/core_catalog/bindings/net.lm2#L38451)
- [`net\ssh\session_block_directions`](../../docs/core_catalog/bindings/net.lm2#L38455)
- [`net\ssh\sftp_fstat_ex`](../../docs/core_catalog/bindings/net.lm2#L38478)
- [`net\ssh\sftp_fstatvfs`](../../docs/core_catalog/bindings/net.lm2#L38479)
- [`net\ssh\sftp_fsync`](../../docs/core_catalog/bindings/net.lm2#L38480)
- [`net\ssh\sftp_last_error`](../../docs/core_catalog/bindings/net.lm2#L38483)
- [`net\ssh\sftp_mkdir_ex`](../../docs/core_catalog/bindings/net.lm2#L38484)
- [`net\ssh\sftp_open_ex`](../../docs/core_catalog/bindings/net.lm2#L38485)
- [`net\ssh\sftp_open_ex_r`](../../docs/core_catalog/bindings/net.lm2#L38486)
- [`net\ssh\sftp_posix_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L38487)
- [`net\ssh\sftp_read`](../../docs/core_catalog/bindings/net.lm2#L38488)
- [`net\ssh\sftp_readdir_ex`](../../docs/core_catalog/bindings/net.lm2#L38489)
- [`net\ssh\sftp_rename_ex`](../../docs/core_catalog/bindings/net.lm2#L38490)
- [`net\ssh\sftp_rmdir_ex`](../../docs/core_catalog/bindings/net.lm2#L38491)
- [`net\ssh\sftp_seek`](../../docs/core_catalog/bindings/net.lm2#L38492)
- [`net\ssh\sftp_seek64`](../../docs/core_catalog/bindings/net.lm2#L38493)
- [`net\ssh\sftp_stat_ex`](../../docs/core_catalog/bindings/net.lm2#L38495)
- [`net\ssh\sftp_statvfs`](../../docs/core_catalog/bindings/net.lm2#L38496)
- [`net\ssh\sftp_symlink_ex`](../../docs/core_catalog/bindings/net.lm2#L38497)
- [`net\ssh\sftp_tell`](../../docs/core_catalog/bindings/net.lm2#L38498)
- [`net\ssh\sftp_tell64`](../../docs/core_catalog/bindings/net.lm2#L38499)
- [`net\ssh\sftp_unlink_ex`](../../docs/core_catalog/bindings/net.lm2#L38500)
- [`net\ssh\sftp_write`](../../docs/core_catalog/bindings/net.lm2#L38501)

### Completion and release

Completion operations close an exchange or release resources owned by an object.

`handle` is the file/directory to close; `sftp` is the file-transfer subsystem to shut down.

- [`net\ssh\sftp_close_handle`](../../docs/core_catalog/bindings/net.lm2#L38477)
- [`net\ssh\sftp_shutdown`](../../docs/core_catalog/bindings/net.lm2#L38494)

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

`session` is the established SSH session in which the SFTP subsystem is created.

- [`net\ssh\sftp_init`](../../docs/core_catalog/bindings/net.lm2#L38482)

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

- [`net\ssh\banner_set`](../../docs/core_catalog/bindings/net.lm2#L38388)
- [`net\ssh\base64_decode`](../../docs/core_catalog/bindings/net.lm2#L38389)
- [`net\ssh\crypto_engine`](../../docs/core_catalog/bindings/net.lm2#L38421)
- [`net\ssh\exit`](../../docs/core_catalog/bindings/net.lm2#L38422)
- [`net\ssh\free`](../../docs/core_catalog/bindings/net.lm2#L38423)
- [`net\ssh\init`](../../docs/core_catalog/bindings/net.lm2#L38425)
- [`net\ssh\poll`](../../docs/core_catalog/bindings/net.lm2#L38440)
- [`net\ssh\sign_sk`](../../docs/core_catalog/bindings/net.lm2#L38502)
- [`net\ssh\trace`](../../docs/core_catalog/bindings/net.lm2#L38503)
- [`net\ssh\trace_sethandler`](../../docs/core_catalog/bindings/net.lm2#L38504)
- [`net\ssh\version`](../../docs/core_catalog/bindings/net.lm2#L38515)

[All operator groups](../operators.en.md)
