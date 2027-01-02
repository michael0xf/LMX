# Commander networking on WASI

The two Commander programs use the same actor-aware Dyad as the native application.
`build.sh` applies the HTTP application's pinned patch and produces `network/dyad.o`
and `network/transfer.o`. Link these before the Full archives. The second object
provides the socket operations used by libcurl and kurl. This lets Commander own
several connections over the lifetime of one WASM instance. The standalone
embedding API keeps its single connection supplied by the caller.

Include `network/redirect.h` after `posix/port.h` when compiling Commander.
The local API and debugger use the POSIX descriptor table for Unix sockets.
SSH borrows a curl connection for libssh2 through its send and receive callbacks.

Ship `network.mjs` and `tcp.mjs` together. The launcher calls
`createNetwork(() => instance.exports.memory, {unix: host.unix, allowRemote: true})`,
supplies its `lmx_net` and `lmx_transfer` imports, then awaits `close()` on exit.
Only the trusted Commander launcher needs remote TCP access. The default restricts
TCP to loopback. One Node worker handles readiness for up to 256 TCP descriptors.
HTTP processing and TLS verification run inside the guest.

## Tests

Run from this directory with `ZIG` set to Zig and `ABI_FULL` pointing to the
unpacked WASI `abi/full` directory.

```sh
sh check.sh
LMX_WASI_TEST_TLS=1 sh check-transfer.sh "$ABI_FULL"
sh check.sh "$WASI_STAGE"
```

The first test exchanges a binary HTTP response between two actor loops.
The second exercises HTTP and HTTPS, certificate and response errors, and
the SSH identification exchange using a local TCP listener. The SSH check
ends before authentication. The last command also tests the local API with
the POSIX objects from `$WASI_STAGE/posix`. Exit code 77 means the host denied
creation of the Unix socket or listener, so this check could not run.
