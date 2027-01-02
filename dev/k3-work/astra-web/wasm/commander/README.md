# Full Commander for WASI

Run on Linux with the native Tool, the matching `LMX-Tool` directory from the
WASI build, Node.js 24 and Zig 0.17.1. The output directory must be new.

```sh
p=dev/k3-work/astra-web/wasm
export ZIG=zig
sh "$p/build.sh" --full-objects "$HOST_TOOL" "$WASI_TOOL_DIR" "$OUT"
python3 -B "$p/commander/parity/test_check.py"
python3 -B "$p/commander/tty/check.py"
sh "$p/commander/fs/check.sh"
```

Both Tools translate the native Full recipe with `NcDbCommand.app\run()`.
The build compares the terminal and window graphs separately. It writes
`graphs.json`, both `wasi/{terminal,window}/product/commander.o` files,
the shared database and spreadsheet objects under `wasi/services/`, and
the media objects under each variant's `media/`. To recompile after changing a
host header, run `sh "$p/commander/objects.sh" "$OUT/wasi"`.

The terminal test drives the shared console port through a real pseudo-terminal.
The filesystem tests use WASI preopens. Exclusive moves currently require a
regular file and control of the source directory during the move.

The objects still need platform services and the library link. Release requires
the [shared application tests](parity/README.md) and both launch modes from
the downloaded ZIP. Keep this output separate from the panel distribution.
