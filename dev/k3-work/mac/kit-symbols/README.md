# nm -u of the six programs of the arm64 kit and the check of dependencies, macOS 26.4.1 (arm64), SDK 15.5, 27 December 2026

`nm -u` of each program in its own file (tool 225, the ZIP of release.sh).

`sh docs/com.mtk.map/http/network/kit/portability/check.sh TOOL mac KIT` at 9ba5caec5 runs on the Mac as it stands, exit 0: «PASS C99: 58 object builds, 12 packages without separate C sources.» «PASS mac: imports of all six programs.»
