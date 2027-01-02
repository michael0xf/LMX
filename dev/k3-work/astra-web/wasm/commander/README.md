# Full Commander for WASI

Build on Linux from a native Tool and the unpacked WASI Full kit for the
same source revision. The kit provides the WASI Tool, the 198-library SDK,
the X11 client, licenses and the source tree. Use GCC, Node.js 24, Python 3,
Zig 0.17.1 and DejaVu Sans Mono. The output directory must be new.

```sh
p=dev/k3-work/astra-web/wasm
export ZIG=zig
sh "$p/build.sh" --full "$HOST_TOOL" "$BASE_KIT" "$NEW_OUTPUT"
node --no-addons "$NEW_OUTPUT/commander.mjs" --terminal
node --no-addons "$NEW_OUTPUT/commander.mjs" --gui
```

Both Tools translate the shared `NcDbCommand.app\run()` entry point for
terminal and window. The build compares their graphs, inputs, embedded
documents, commands and shortcuts. The Linux Tool emits the C dispatch
table needed by interpreted programs and the rows used for each local
database catalogue. Zig cross-compiles that C for wasm32-wasi. The compact
WASI translator alone would leave the dispatch table empty.

The debugger runs in its own process. The build adapter in
`posix/debugger.py` polls its control mailbox at interpreter safe points
and uses the direct call in NcActivity for synchronous tasks. It checks
the generated method signatures and stops on an unrecognised shape.
These changes are local to Commander. Programs that call `sys.thread`
still require a runtime with thread support.

The two variants share the Node host in `commander/`. The application has
the same filesystem, process and network access as its user. The host
interfaces are for trusted Commander code only. See [runtime requirements](kit.md).

For an incremental build, keep the comparison directory and recompile
the ports affected by a change. Build and test profiles need separate
directories. Set `NC_SDL_CHECK=1` for both objects.sh and gui/build.sh when
running the [shared scenarios](parity/README.md).

```sh
sh "$p/build.sh" --full-objects "$HOST_TOOL" "$BASE_KIT/LMX-Tool" "$BUILD"
for port in posix network db gui; do
    sh "$p/commander/$port/build.sh" "$BUILD/wasi"
done
for view in terminal window; do
    sh "$p/commander/link.sh" "$BUILD/wasi" "$BASE_KIT/abi/full" "$view"
done
sh "$p/commander/assemble.sh" "$HOST_TOOL" "$BASE_KIT" "$BUILD" "$NEW_OUTPUT"
```

Run `python3 -B tools/platforms/release-kits.py wasm-wasi-node --full-commander`
in the packaging job. Set `LMX_CHECK_COMMANDER=1` for the host and guest
integration checks. The release build excludes test-only SDL hooks.
After extracting the ZIP outside the checkout, run the terminal and window
checks with Xvfb, xauth, xdotool and Python 3 with Tk installed.

```sh
python3 -B "$p/commander/parity/test_runtime.py" --kit "$NEW_OUTPUT" "$ZIP"
python3 -B "$p/commander/parity/live.py" "$NEW_OUTPUT"
```
