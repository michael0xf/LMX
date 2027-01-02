# Building LMX packages

[Русский](README.md)

## Releasing a kernel change

Every edition ships the complete tracked `src/` tree, including tests and recipes. The kernel comes from `src/kernel/`. Check `core/src/` on Linux, macOS and Windows x64 or `assets/core/src/` in APKs. NT x86 and FreeDOS preserve original names in `SOURCE.ZIP`. Their `REBUILD` uses the same files in `SRC/kernel/` with a target recipe. Packaging checks the paths and bytes against `src/`. [lmx-sources.py](lmx-sources.py) selects the loader and application modules.

From the checkout root on Linux with GCC, use the next release number in place of `233-r35`. Add new files in `src/` to Git first.

```sh
bash tools/platforms/refresh-seed.sh --write
python3 -B tools/platforms/prepare-release.py --write 233-r35
python3 -B tools/platforms/prepare-release.py --check
```

The first command rebuilds from the working `src/` tree and checks two independent replays before installing the three seed files. Use `--check` for a read-only comparison. The second command updates build versions and pinned hashes. Review and push the source, seed and build settings in one commit with `[build-desktop] [rv64-sdk]` in its message. BASE below denotes its full SHA.

For each row run `python3 -B tools/platforms/release-inputs.py NAME SHA... --write` with GitHub CLI in a full clone. Run IDs also work. Omit `--write` to print JSON. The script downloads artifacts into memory and checks their origin, producer jobs, kernel revision and digests. Review and push each resulting `.github/NAME.json` separately. Wait for the relevant jobs before each dependent step.

| Name | Input commits | Resulting commit |
| --- | --- | --- |
| `android-publication` | BASE | APK, with `[android-sdk] [android-smoke]` |
| `compact-inputs` | BASE | CLIENTS |
| `terminal-inputs` | CLIENTS | TERMINAL |
| `kit-inputs` | BASE APK CLIENTS TERMINAL | KITS |
| `platform-publication` | KITS | NT x86 and FreeDOS publication |
| `kit-publication` | KITS | Other ZIPs, with `[open-kits]` |

Once published, update `.github/site-release.json` and wait for download verification. To generate the changes locally in a clean checkout run `python3 -B tools/platforms/update-downloads.py`. This verifies the public files and stages the registry, sizes, checksums and pages. Push the changes together and wait for Pages, catalogue signing and automatic retirement of superseded packages.

For kernel and Tool changes alone, keep the verified C library builds pinned in `.github/library-inputs.json`. If the libraries change or their artifacts expire, run [Full library inventory](../../.github/workflows/full-inventory.yml) from `main`. Check for a `code-<platform>` artifact for each affected platform and update `run` and the full `commit` SHA in the corresponding `sources` group before `kit-inputs`.

## FreeDOS-only release

Use `[dos-libs] [build-freedos]` for library and application changes. Pin the successful `code-freedos-x86` run in `.github/library-inputs.json`. Run `release-inputs.py kit-inputs --freedos VERSION BASE --write`. Once both Full kits pass the [FAT16 checks](../full/dos/README.md) and Compact runs successfully, use `release-inputs.py platform-publication --freedos VERSION KITS --write`. Each command updates the four FreeDOS ZIPs. After publication, set `freedos` in `.github/site-release.json` and retain the other platform versions.

## Testing WASM with Node.js 24

[Commander WASI](../../.github/workflows/commander-wasi.yml) builds and tests the translator with a small panel program. The [Full build](../../dev/k3-work/astra-web/wasm/commander/README.md) uses Zig 0.17.1. The `wasm-wasi-node` job in [release-kits](../../.github/workflows/release-kits.yml) builds both shared Commander programs, compares their graphs with Linux and runs them from the extracted kit. It checks the terminal, X11, Tk, clipboard transfers, a Tool rebuild and all 198 libraries.

For a WASI-only release, update `previewVersion` and select only `wasm-wasi-node` in the `build` list in `.github/kit-inputs.json`. Keep the verified `previewInput` version. After the build passes, replace the WASI entry in `.github/kit-publication.json` and verify the published ZIP. Set `wasm` in `.github/site-release.json` to the WASI release and keep the current `version` and `sdk`. Omit `wasm` for the next common release.

## Package contents

LMX is a persistent language. The kernel builds a minimal graph. The graphs of the installed modules and applications, including their inline `test` declarations, extend it at runtime. The interpreter and SLJIT can operate on user changes. Preserve saved graphs across restarts and upgrades. Signatures and archive checksums identify the original delivery.

Compact starts with a small set of modules. Full is Compact with every module installed. Commander is the shell. Both editions use the same loader. Deliver each module’s graph together with its native code for the target. Include modules even when the shell has no direct calls to them. Port reports document build failures independently of package selection.

Ship prebuilt C libraries. Their sources remain in Git. Install a C compiler and Python separately. Use `LMX-Tool/rebuild` to rebuild the translator with the C compiler. On NT x86 and FreeDOS use `GET GCC`, `GET PYTHON` and `REBUILD`.

## GitHub Actions

In the Actions tab of your fork, enable workflows and select
[LMX platform preparation and test packages](../../.github/workflows/platforms.yml).
Choose Run workflow or use `gh workflow run platforms.yml --ref main -f target=prepare`
in a clone of a repository where you can run Actions.

The default `prepare` checks GCC, musl and MinGW, boots FreeDOS, executes
a DJGPP probe and builds Watt-32. It does not build LMX. Use `all` to
request all nine build jobs, including three macOS jobs, or select one target.

| Target | Output |
| --- | --- |
| linux | x86-64 Full and Terminal |
| windows | x64 Full with both interfaces |
| mac | Apple Silicon Full |
| linux-sdk, windows-sdk, mac-sdk, mac-intel | Compact ABI 1 library, bindings and loader for Linux x86-64, Windows x64, macOS arm64 or macOS x86-64, respectively |
| android | Universal unsigned Full and Compact APKs plus Compact Terminal ZIPs for arm64 and x86-64 |
| freedos | Full and Compact for x86, each in VGA/VESA and 80×25 editions with LIBLMX.A and DJGPP C and C++ adapters |

Download artifacts from the run within three days. The workflow uses read-only
repository permissions and no signing credentials. It never publishes packages.
Use the commit SHA in the artifact name and the included SHA256SUMS to identify
a test build. A release filename alone does not guarantee identical bytes.

## Additional targets and publishing

- [macOS](../../.github/workflows/embedded-desktop.yml) with `architecture=both` builds Full and Embedded on Intel and Apple silicon runners.
- [Windows and Mac Terminal](../../.github/workflows/terminal-desktop.yml) uses a verified Full ZIP. Set `build` in [terminal-inputs.json](../../.github/terminal-inputs.json) and specify the source ZIP name, run ID and SHA-256. For an existing site release the job checks the published SHA256SUMS instead. Each native test runs without SDL or the window files.
- [Android and RV64 Terminal](../../.github/workflows/terminal-cross.yml) and [Android and RV64 Embedded](../../.github/workflows/embedded-cross.yml) run separately. Full provides Commander. Android Compact ships the same `liblmx.so` in its APK and [terminal client](../embedded/android/COMPACT.md). The Android SDK also includes the signed Compact APK.
- [Release kits](../../.github/workflows/release-kits.yml) verifies the pinned inputs from [kit-inputs.json](../../.github/kit-inputs.json). It packages the kernel graphs, loader and Tool in both editions and tests a clean rebuild with a separately installed compiler on desktop systems. Full adds the other module graphs, applications and target libraries.
- Publish the NT x86 and FreeDOS ZIPs through [platform-publication.json](../../.github/platform-publication.json) and the other ZIPs through [kit-publication.json](../../.github/kit-publication.json). Commit each file separately. Use [android-publication.json](../../.github/android-publication.json) for the two signed APKs. The [publisher](../../.github/workflows/publish-platforms.yml) checks the specific job on main, the checksum and archive contents. Windows and Mac Terminal require both a successful build and a successful native test.
- When all packages are published, update the registry, pages and SHA256SUMS in one commit. Pages invokes catalogue signing and checks the signed list against the release before retiring old downloads. The bundled list predates the package itself. Refresh it with `./lmx-cli install list --online --yes` in desktop Compact or `./lmx install: list online yes` in Full. [Installer tests](../../.github/workflows/test-installed-tools.yml) check the downloaded list and embed CPython from separate packages.

## Local checkout

Run from the root of a full checkout. Choose a new output directory outside Git.
On Ubuntu 24.04 x86-64, install dependencies for all targets or replace
`all` with the individual Linux, Windows or FreeDOS target. Run only the commands you need.

```sh
sudo bash tools/platforms/dependencies.sh all
bash tools/platforms/packages.sh linux ../out-linux
bash tools/platforms/packages.sh linux-sdk ../out-linux-sdk
bash tools/platforms/packages.sh windows ../out-windows
bash tools/platforms/packages.sh windows-sdk ../out-windows-sdk
bash tools/platforms/packages.sh freedos ../out-freedos
sudo bash tools/platforms/dependencies.sh nt4
bash tools/platforms/packages.sh nt4 ../out-nt4
```

The local `nt4` target builds four ZIPs for NT 4.0 SP6a (i686). Full and Compact
reuse the same archive, HTTPS and signature libraries with GDI and Win32 Console
front ends. Set `NT4_DLLS` to a local directory of system DLLs from the VM for
an additional import check. Keep DLLs and VM images outside Git. Both NT Compact ZIPs include
the same ABI 1 lmx.dll with headers, adapters and examples. NT defaults to 233-r21.
FreeDOS includes CWSDPMI and offers separate module loaders.

The desktop, NT and FreeDOS builds embed [Mozilla roots](https://curl.se/docs/caextract.html)
under MPL 2.0. The [script](../../lmx-dev/libraries/install/https/release-ca.sh)
checks the pinned digest and prepares attribution. For an offline build set
`LMX_CA_ARCHIVE` to a local copy of the same PEM file. Recheck packaged imports
with `python3 -B tools/platforms/check-desktop.py ../out-nt4/*.zip`. This covers
declared PE, ELF and Mach-O imports. Test late-loaded plugins on the target OS.

Windows cross-compilation uses MinGW and two verified DLLs from the pinned
GitHub Releases fixture. The separate Windows workflow runs native checks.
Set LMX_VERSION, COMPACT_VERSION or EMBEDDED_VERSION to override the Full
(including all DOS packages), desktop Compact or ABI 1 package version.

To prepare FreeDOS only, run `bash tools/platforms/freedos.sh "$HOME/lmx-dos-sdk"`
after installing dependencies. It verifies SHA-256 on five downloads, prepares
DJGPP 12.2, CWSDPMI, FreeDOS 1.4 and Watt-32 sources, then runs READY.EXE in QEMU.
DOSBox generates tables for Watt-32 during the build. Set FREEDOS_SDK to this
absolute directory when invoking packages.sh to reuse the SDK. Downloads are
cached in LMX_DOWNLOADS or the user's cache under lmx/freedos.

On macOS install Xcode Command Line Tools, GNU GCC 15, CMake and Python 3.11+
(`brew install gcc@15 cmake python`). Run natively. No Apple membership is
needed. These test builds have no Developer ID signature or notarization.

```sh
bash tools/platforms/packages.sh mac ../out-mac
bash tools/platforms/packages.sh mac-sdk ../out-mac-sdk
```

For Android on Linux x86-64 install GCC, CMake, Ninja, JDK 17 and Android
SDK command-line tools in cmdline-tools/latest. Set JAVA_HOME and ANDROID_HOME
and accept SDK licenses. Run `bash tools/platforms/android.sh ../out-android`.
It builds from Git HEAD, installs NDK 28.2.13676358, SDK 34 and Build Tools
34.0.0, and produces unsigned APKs. Sign before installation. Official
Android signing stays in the separate protected android-release environment.

## Release inventory

The [registry](catalog.json) separates display modes from the loader target.
Publish ZIPs and APKs to GitHub Releases before updating the site. Keep
binaries out of Git and retire superseded files once the site and
signed catalogue both point to the replacements.

LMX is persistent. The kernel builds the initial graph and the modules
and applications extend it. Inline `test` declarations are part of the
graph. Users can edit it, run code through the interpreter or SLJIT,
and save it to disk. Verify the archive at installation and preserve
the working graph across restarts and upgrades.

Compact and Full use the same installer. Compact starts with a smaller
set of modules. Full is Compact with all modules installed. Commander
is the shell. Pair each module's LMX graph with its target binary.
Include every library in Full regardless of driver counts or references
from the shell. Porting reports describe gaps without selecting modules.

C libraries ship precompiled. Their sources remain in Git. Use the LMX
program `LMX-Tool/rebuild` to rebuild the kernel. Install C and Python
separately. NT and FreeDOS use `GET GCC`, `GET PYTHON` and `REBUILD`.

Update the filenames in the registry and the SHA256SUMS files. Measure
the final packages with [measure.py](measure.py). Merge the JSON objects
from the `MEASURED` lines into one object keyed by filename. Use integer
byte counts for `size` (download) and `unpacked` (sum of file sizes after
one extraction, leaving nested archives intact).

Run `python3 -B tools/platforms/catalog.py --write --sizes /path/to/sizes.json`
to record the measurements in the registry and refresh the links and
library API example. Omit `--sizes` to regenerate from the registry.
Stage the new SHA256SUMS files and run `python3 -B tools/platforms/catalog.py --check`.

- [Signing setup](SIGN.md) · [Android](../embedded/android/README.md) · [Android Terminal](../embedded/android/TERMINAL.md) · [RISC-V](../embedded/rv64/README.md) · [Experimental ports](../../dev/k3-work/astra-web/port-checks/README.md).
- To build Windows and Mac terminals on Linux with Zig 0.15.2, run `python3 tools/platforms/terminal-desktop.py FULL.zip OUT`. Use the original release filename and keep SHA256SUMS next to it.
