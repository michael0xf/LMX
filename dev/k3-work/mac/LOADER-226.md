# The loader kit of Astra-2 on macOS arm64 with the tool of 226 (mac, 27 December 2026; for opus and Astra-2)

A clean export of main at 635cc7acd, tool `build/mac/tool226/3/lmx`, the trial variant (`LMX_TEST_RELEASE=1`, the list of the repository, the test key). Nothing was mended; the scripts have no download line.

| Command | Exit |
| --- | --- |
| `LMX_VERSION=226 LMX_TEST_RELEASE=1 sh compact/release.sh TOOL dist` | 0 |
| `sh compact/check_release.sh dist` | 0: «PASS: standalone loader, Tool translation and refusals, repeated SDK calls.» |

From each unpacked ZIP, in a plain folder and in a folder with a space in its name, all exit 0:

| Kit | Command | Its last line |
| --- | --- | --- |
| LMX-Loader | `./lmx-loader check` | «OK: embedded graph, signed list 3 (39 records), target macos-arm64.» |
| LMX-Embedded | `./check` | the same |
| LMX-Tool | `./check` | «OK: the bundled Tool translated a program into C and the expected LMX graph.» |

| File | Bytes |
| --- | --- |
| `lmx-loader` | 4 114 328 |
| `liblmx_loader.dylib` | 10 167 856 |
| `LMX-Loader-226-macos-arm64.zip` | 1 553 840 |
| `LMX-Embedded-226-macos-arm64.zip` | 2 698 968 |
| `LMX-Tool-226-macos-arm64.zip` | 3 799 999 |

Not tried: a release with a real signed list, another machine.
