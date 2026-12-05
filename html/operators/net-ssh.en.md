# SSH connections

SSH connections — the libssh2 library.

[All operator groups](../operators.en.md)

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

- `net\ssh\libssh2_keepalive_config`
- `net\ssh\libssh2_session_banner_set`
- `net\ssh\libssh2_session_callback_set`
- `net\ssh\libssh2_session_callback_set2`
- `net\ssh\libssh2_session_set_blocking`
- `net\ssh\libssh2_session_set_last_error`
- `net\ssh\libssh2_session_set_read_timeout`
- `net\ssh\libssh2_session_set_timeout`

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\ssh\libssh2_keepalive_send`
- `net\ssh\libssh2_session_abstract`
- `net\ssh\libssh2_session_disconnect_ex`
- `net\ssh\libssh2_session_flag`
- `net\ssh\libssh2_session_handshake`
- `net\ssh\libssh2_session_last_errno`
- `net\ssh\libssh2_session_last_error`
- `net\ssh\libssh2_session_method_pref`
- `net\ssh\libssh2_session_methods`
- `net\ssh\libssh2_session_startup`
- `net\ssh\libssh2_session_supported_algs`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\ssh\libssh2_session_banner_get`
- `net\ssh\libssh2_session_get_blocking`
- `net\ssh\libssh2_session_get_read_timeout`
- `net\ssh\libssh2_session_get_timeout`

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

- `net\ssh\libssh2_session_free`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\ssh\libssh2_session_init_ex`

<a id="purpose-authentication"></a>
## Authentication and keys

The selected authentication method associates a user with a password, key or responses to server challenges.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\ssh\libssh2_agent_connect`
- `net\ssh\libssh2_agent_disconnect`
- `net\ssh\libssh2_agent_list_identities`
- `net\ssh\libssh2_agent_sign`
- `net\ssh\libssh2_agent_userauth`
- `net\ssh\libssh2_channel_request_auth_agent`
- `net\ssh\libssh2_hostkey_hash`
- `net\ssh\libssh2_knownhost_add`
- `net\ssh\libssh2_knownhost_addc`
- `net\ssh\libssh2_knownhost_check`
- `net\ssh\libssh2_knownhost_checkp`
- `net\ssh\libssh2_knownhost_del`
- `net\ssh\libssh2_knownhost_readfile`
- `net\ssh\libssh2_knownhost_readline`
- `net\ssh\libssh2_knownhost_writefile`
- `net\ssh\libssh2_knownhost_writeline`
- `net\ssh\libssh2_publickey_add_ex`
- `net\ssh\libssh2_publickey_list_fetch`
- `net\ssh\libssh2_publickey_remove_ex`
- `net\ssh\libssh2_session_hostkey`
- `net\ssh\libssh2_userauth_authenticated`
- `net\ssh\libssh2_userauth_banner`
- `net\ssh\libssh2_userauth_hostbased_fromfile_ex`
- `net\ssh\libssh2_userauth_keyboard_interactive_ex`
- `net\ssh\libssh2_userauth_list`
- `net\ssh\libssh2_userauth_password_ex`
- `net\ssh\libssh2_userauth_publickey`
- `net\ssh\libssh2_userauth_publickey_fromfile_ex`
- `net\ssh\libssh2_userauth_publickey_frommemory`
- `net\ssh\libssh2_userauth_publickey_sk`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\ssh\libssh2_agent_free`
- `net\ssh\libssh2_knownhost_free`
- `net\ssh\libssh2_publickey_list_free`
- `net\ssh\libssh2_publickey_shutdown`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\ssh\libssh2_agent_get_identity`
- `net\ssh\libssh2_agent_get_identity_path`
- `net\ssh\libssh2_knownhost_get`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\ssh\libssh2_agent_init`
- `net\ssh\libssh2_knownhost_init`
- `net\ssh\libssh2_publickey_init`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\ssh\libssh2_agent_set_identity_path`

<a id="purpose-channels"></a>
## Channels and commands

A channel retains an individual exchange inside an SSH session, including commands, shells and forwarding.

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\ssh\libssh2_channel_close`
- `net\ssh\libssh2_channel_free`
- `net\ssh\libssh2_channel_wait_closed`

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\ssh\libssh2_channel_direct_streamlocal_ex`
- `net\ssh\libssh2_channel_direct_tcpip_ex`
- `net\ssh\libssh2_channel_eof`
- `net\ssh\libssh2_channel_flush_ex`
- `net\ssh\libssh2_channel_forward_accept`
- `net\ssh\libssh2_channel_forward_cancel`
- `net\ssh\libssh2_channel_forward_listen_ex`
- `net\ssh\libssh2_channel_handle_extended_data`
- `net\ssh\libssh2_channel_handle_extended_data2`
- `net\ssh\libssh2_channel_open_ex`
- `net\ssh\libssh2_channel_process_startup`
- `net\ssh\libssh2_channel_read_ex`
- `net\ssh\libssh2_channel_receive_window_adjust`
- `net\ssh\libssh2_channel_receive_window_adjust2`
- `net\ssh\libssh2_channel_request_pty_ex`
- `net\ssh\libssh2_channel_send_eof`
- `net\ssh\libssh2_channel_signal_ex`
- `net\ssh\libssh2_channel_wait_eof`
- `net\ssh\libssh2_channel_window_read_ex`
- `net\ssh\libssh2_channel_window_write_ex`
- `net\ssh\libssh2_channel_write_ex`
- `net\ssh\libssh2_channel_x11_req_ex`
- `net\ssh\libssh2_poll_channel_read`

### State and parameter queries

Queries return properties of an existing object, sizes and results of earlier work.

- `net\ssh\libssh2_channel_get_exit_signal`
- `net\ssh\libssh2_channel_get_exit_status`
- `net\ssh\libssh2_channel_request_pty_size_ex`
- `net\ssh\libssh2_sftp_get_channel`

### Settings and callbacks

Settings control subsequent work; a callback connects an event to an application handler.

- `net\ssh\libssh2_channel_set_blocking`
- `net\ssh\libssh2_channel_setenv_ex`

<a id="purpose-files"></a>
## File transfer

SFTP and SCP provide file transfers with their own handles and transfer state.

### Operations on working state

The following methods operate on the selected family’s state and data.

- `net\ssh\libssh2_scp_recv`
- `net\ssh\libssh2_scp_recv2`
- `net\ssh\libssh2_scp_send64`
- `net\ssh\libssh2_scp_send_ex`
- `net\ssh\libssh2_session_block_directions`
- `net\ssh\libssh2_sftp_fstat_ex`
- `net\ssh\libssh2_sftp_fstatvfs`
- `net\ssh\libssh2_sftp_fsync`
- `net\ssh\libssh2_sftp_last_error`
- `net\ssh\libssh2_sftp_mkdir_ex`
- `net\ssh\libssh2_sftp_open_ex`
- `net\ssh\libssh2_sftp_open_ex_r`
- `net\ssh\libssh2_sftp_posix_rename_ex`
- `net\ssh\libssh2_sftp_read`
- `net\ssh\libssh2_sftp_readdir_ex`
- `net\ssh\libssh2_sftp_rename_ex`
- `net\ssh\libssh2_sftp_rmdir_ex`
- `net\ssh\libssh2_sftp_seek`
- `net\ssh\libssh2_sftp_seek64`
- `net\ssh\libssh2_sftp_stat_ex`
- `net\ssh\libssh2_sftp_statvfs`
- `net\ssh\libssh2_sftp_symlink_ex`
- `net\ssh\libssh2_sftp_tell`
- `net\ssh\libssh2_sftp_tell64`
- `net\ssh\libssh2_sftp_unlink_ex`
- `net\ssh\libssh2_sftp_write`

### Completion and release

Completion operations close an exchange or release resources owned by an object.

- `net\ssh\libssh2_sftp_close_handle`
- `net\ssh\libssh2_sftp_shutdown`

### State preparation and reset

Creation and initialization prepare working state; reset returns it to the starting point of the selected protocol.

- `net\ssh\libssh2_sftp_init`

<a id="purpose-resources"></a>
## Configuration, resources and diagnostics

Settings determine operating mode; error codes and text describe session-operation outcomes.

- `net\ssh\libssh2_banner_set`
- `net\ssh\libssh2_base64_decode`
- `net\ssh\libssh2_crypto_engine`
- `net\ssh\libssh2_exit`
- `net\ssh\libssh2_free`
- `net\ssh\libssh2_init`
- `net\ssh\libssh2_poll`
- `net\ssh\libssh2_sign_sk`
- `net\ssh\libssh2_trace`
- `net\ssh\libssh2_trace_sethandler`
- `net\ssh\libssh2_version`

[All operator groups](../operators.en.md)
