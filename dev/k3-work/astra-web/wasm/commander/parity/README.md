# Comparing Commander on Linux and WASI

Run from the checkout root. Each staging directory has `terminal/` and `window/`, each with the inputs `src/`, the embedded documents in `assets.h` and the translated graph `product/lmx.lmx`. Keep separate staging directories for the reference build and the WASI build.

```sh
p=dev/k3-work/astra-web/wasm/commander/parity
python3 -B "$p/test_check.py"
python3 -B "$p/check.py" inventory "$WASI_STAGE" > "$REPORT/inventory.json"
python3 -B "$p/check.py" compare "$NATIVE_STAGE" "$WASI_STAGE" > "$REPORT/graphs.json"
```

`inventory` also accepts two explicit directories, terminal first. It reads the actual built-in menu entries in order, including the Applications menu, their commands and actions, API registrations, and keyboard hints in the layout and graph. Window-only commands must stay in the window build. The legacy `Panels.app\run()` entry fails the check.

`compare` checks both inventories, translated graphs, source files and embedded documents. Keyboard hints identify what the interface offers. Both commands leave execution untested.

## Checking a downloaded ZIP

Extract the ZIP into an empty directory. Use the Linux reference build for the same revision.

```sh
python3 -B "$p/check.py" kit "$NATIVE_STAGE" "$UNPACKED" > "$REPORT/kit.json"
```

`kit` compares the entire source tree for each mode and each `lmx.lmx` graph byte for byte. It also looks for the Linux menu and layout documents in the corresponding `lmx.wasm` and reports each module's SHA-256. Run `test_runtime.py --kit "$UNPACKED" "$ZIP"` and `live.py "$UNPACKED"` separately to check the packaging and launch both modes.

## Running the shared scenarios

Use an executable launcher for each build. The test driver starts each launcher in a private directory with a short PATH. A WASI launcher should use absolute paths to Node.js and the entry point, keep the working directory and forward all arguments. Window test builds must provide the event and capture interface used by [the shared GUI driver](../../../../../../docs/com.mtk.map/lmx_commander/native/gui/check_live.py). Use the same test profile for both platforms.

```sh
CC=gcc python3 -B "$p/check.py" run "$NATIVE_STAGE" "$WASI_STAGE" \
  --tool "$TOOL" --native-terminal "$NATIVE_TTY" --wasm-terminal "$WASI_TTY" \
  --native-window "$NATIVE_GUI" --wasm-window "$WASI_GUI" > "$REPORT/scenarios.json"
```

The [shared terminal suite](../../../../../../docs/com.mtk.map/lmx_commander/native/tests/pty.sh) runs every case registered in `tests/checks.lm2`, including the one-minute roots refresh. Both builds use the same fixtures and `api.jsonl`. It checks file operations, archives, editing, search, navigation, command execution, databases and switching between applications. The driver compares the captured frames, ignoring the modification times of temporary fixture files. The separate simulated audio profile is outside this comparison.

The 19 window scenarios cover menus, applications, history, clipboard operations, the keyboard, the calculator, connections, archives, file layout, input, dialogs, processes, the studio, databases, picture previews, system information, permissions and workspace restoration. They use the same assertions on both platforms. An unsupported event or missing snapshot fails the run. Run the standalone window and terminal checks on the published ZIP separately.

To repeat the restart checks independently, run either command. The terminal check also exercises XDG folders, Ctrl+L, F5 and timestamps on both sides of the end of daylight saving time in Brazil. It works with the release terminal.

```sh
python3 -B "$p/check.py" terminal-state "$NATIVE_STAGE" "$WASI_STAGE" \
  --native-terminal "$NATIVE_TTY" --wasm-terminal "$WASI_TTY"
python3 -B "$p/check.py" state "$NATIVE_STAGE" "$WASI_STAGE" \
  --native-window "$NATIVE_GUI" --wasm-window "$WASI_GUI" > "$REPORT/state.json"
```

The full run and the individual restart checks compare all saved files under `data/` by name and contents. Only the temporary home path in `lastState.lmx` is replaced with `$HOME`. Each built-in application in the corresponding menu must have a corresponding shortcut and import record. The Files and desktop applications entries open directories. The report includes the file and shortcut counts and the length and SHA-256 of the normalized `lastState.lmx`.
