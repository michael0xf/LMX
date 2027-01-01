# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](index.html?lang=en)

<a id="commander"></a>
## Verify an LMX archive

Download the checksums for your build. All lists have the same filename, `SHA256SUMS`. Keep each list in a separate folder alongside the files it covers.

- Windows NT x86 and FreeDOS, Full and Compact graphical and terminal ZIPs — [233-r25 checksums](downloads/233-r25/SHA256SUMS).
- [Full and Compact](index.html?lang=en#downloads) for Apple silicon Macs (arm64) and Android, including both APKs and all four Android terminal ZIPs — [233-r28 checksums](downloads/233-r28/SHA256SUMS).
- [Full and Compact](index.html?lang=en#downloads) for Linux x86-64, Windows x64, Intel Macs and Linux RISC-V 64, excluding previews — [233-r18 checksums](downloads/233-r18/SHA256SUMS).
- RISC-V, MIR and WASI previews — [233-r19 checksums](downloads/233-r19/SHA256SUMS).
- [LMX Embedded SDK](read.html?doc=language&lang=en#compact-sdk) for macOS arm64 and Android — [233-abi1-r7 checksums](downloads/233-abi1-r7/SHA256SUMS).
- SDKs for Linux x86-64, Linux RISC-V 64, Windows x64 and Intel Macs — [233-abi1-r6 checksums](downloads/233-abi1-r6/SHA256SUMS).

Verify the entire ZIP before extracting it, including on Android.

The ZIPs have no detached signatures. The Full and Compact APKs use the same signing key. The certificate’s SHA-256 fingerprint is `963330939bd2082576d91b7a7c4023b73e94adcd4e9b1e717d2f65ac218ed57b`. A matching checksum verifies download integrity. It cannot authenticate the publisher.

**Linux** · In the download folder, run this command and look for `OK` next to your filename.

```sh
sha256sum --check --ignore-missing SHA256SUMS
```

**macOS** · In the download folder, run this command and look for `OK` next to your filename.

```sh
shasum -a 256 --ignore-missing -c SHA256SUMS
```

**Windows PowerShell** · Run this command in the download folder. Compare the `Hash` value with the entry for the same filename in `SHA256SUMS`. Uppercase and lowercase letters are equivalent.

```powershell
$archives = (Get-Content .\SHA256SUMS) -replace '^\S+\s+', ''
Get-ChildItem -File | Where-Object { $_.Name -in $archives } |
    Get-FileHash -Algorithm SHA256 | Format-List Path, Hash
```

Verify a FreeDOS archive before copying it to a DOS disk, where the filename may be shortened. Extract each ZIP in full into a separate directory. Once you have verified the full Android APK 233-r28, transfer it to the device and install it.

[Start the full build](commander-download.en.md) · [Choose a compact build](read.html?doc=language&lang=en#compact)

<a id="abi1"></a>
## Compact for embedding

On **Windows NT x86**, load `lmx.dll` from Compact into a 32-bit program. See `lmx.h`, `example.c`, `example.py`, `bindings/`, `pascal/` and `fortran/`. Run `check.exe` to test the library. Use `lmx.exe` for modules.

Compact provides the LMX language library with the kernel, module loader, libcurl and their dependencies, along with headers, adapters and library clients. Open `LMX` in a standalone Compact archive or `LMX-Embedded` in the [LMX Embedded SDK](read.html?doc=language&lang=en#compact-sdk). The graphics archive and SDK include the windowed client.

- **Linux x86-64 and macOS arm64 or Intel.** Run `./check`, then `./lmx-cli check`. Use `./lmx-gui` for a graphical report. On Linux, the library needs glibc and the report window uses Zenity or xmessage. On macOS you can also open `LMX-Compact.command`.
- **Windows x64.** In PowerShell, run `.\check.exe`, then `.\lmx-cli.exe check`. To see the result in a window, launch `.\lmx-gui.exe`.
- **Linux RISC-V 64 with musl.** Run `./check` and `./compact/lmx check`. Both clients use the same `liblmx.so` for RV64GC with the LP64D ABI. Run `./lmx-gui` with Zenity or xmessage installed to open the window. Before installing online, run `./compact/lmx install list --online --yes`.
- **Android.** Use the standalone Compact APK or the signed `compact/LMX-Compact-233-r28-android.apk` from the SDK. To [test the library with adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md), use `tests/arm64-v8a/check` or `tests/x86_64/check` and the corresponding library from `jniLibs/`.
- **Android Compact Terminal.** Choose the arm64 or x86-64 ZIP. [Set the directory and library path](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md), then run `./lmx check`. Before installing online, refresh the catalogue with `./lmx install list --online --yes`.

[Using the library](c-api.en.md#availability) · [Examples by language](read.html?doc=language&lang=en#adapters)

<a id="commander-modules"></a>
## Installing Commander from Compact

On Linux x86-64, Windows x64 and macOS, open `LMX` in Compact or `LMX-Embedded` in the SDK and refresh the local copy of the signed catalogue with `./lmx-cli install list --online --yes`. In PowerShell use `.\lmx-cli.exe` in place of `./lmx-cli`. Choose `lmx` for a window or `lmx-terminal` for the terminal. You can install both.

Replace `VERSION` in `./lmx-cli install add lmx-terminal VERSION --online` with the version shown in the refreshed list. Review the plan, then repeat the command with `--yes` at the end to install. The client prints the installed program’s path. Start it separately.

On Android, the Compact APK’s `install list` button displays the modules. To run Commander, install the Full APK or download the [Full Terminal ZIP](commander-download.en.md). For loader commands in a terminal, choose [Compact Terminal](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md).

Current releases support the signed v2 catalogue.

<a id="installer"></a>
## How LMX installs compilers and Python for you

The [compact LMX build](read.html?doc=language&lang=en#compact) includes the **automatic installer**. The same installer also runs in the full build. It shows the download source, size and destination. Once you confirm, LMX downloads and verifies the archive, extracts it into `data/modules` beside the program and prints the path to the program. Your system `PATH` stays unchanged. Earlier builds, including 233-r2 for macOS, store modules in `~/.lmx-modules`. [Move existing data](commander-download.en.md#data).

Windows x64 and macOS offer Python, TinyCC and Clang. Windows x64 also offers GCC. Open `LMX` in Compact or `LMX-Embedded` in the SDK. On macOS replace `.\lmx-cli.exe` with `./lmx-cli` in both commands. In Full use `.\lmx.exe` or `./lmx` in the launch directory.

First refresh the local copy of the signed catalogue. If Python version `3.14.11+20261215` appears in the list, use the second command to preview the installation plan.

```powershell
.\lmx-cli.exe install list --online --yes
.\lmx-cli.exe install add python 3.14.11+20261215 --online
```

To install Python, repeat the second command with `--yes` at the end. To install a compiler, use its name and version from the list.

**Linux x86-64.** Refresh the catalogue with `./lmx-cli install list --online --yes` in Compact or `./lmx install list --online --yes` in Full. The glibc loader for x86-64 is required for Python, GCC, Clang and TinyCC. In your own program, use the [loader API](c-api.en.md#lmx_loader_apply).

With user consent, call `lmx_loader_apply("list", NULL, NULL, NULL, 1, 1)` to refresh the catalogue. When it succeeds, choose a listed version. For example, `lmx_loader_apply("add", "python", "3.14.11+20261215", NULL, 1, 0)` previews the Python installation without downloading the archive. After the user confirms, change the last argument to `1`.

**FreeDOS x86.** Run `LMX check` in the Compact loader to verify the signature of the built-in catalog. The updated catalogue offers DJGPP GCC 9.3.0 and MicroPython 1.24.1 for FreeDOS. To run Commander, choose the [full build](index.html?lang=en#downloads).

Every Windows NT x86 and FreeDOS ZIP includes two readable kernel trees. The working kernel is in `SRC/kernel/`. The verified bootstrap sources, recipe and Tool program are in `SRC/verified/`. See `SRC/FILES.TSV` for original paths and SHA-256. Compact includes the language adapters alongside the library.

Full also contains Commander, a native Tool in `TOOL/`, modules in `MODULES/` and `SOURCE.ZIP` with original filenames and build scripts. NT Full keeps the loader and SDK under `abi/`. FreeDOS Full uses `COMPACT/` and `ABI/`.

**On-demand installation in Full and Compact 233-r25.** On FreeDOS extract the ZIP at the drive root, for example in `C:\LMX`. Run `GET GCC` or `GET PYTHON` from the `LMX` directory. The loader checks the [signed catalogue](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/modules.v2.lmx) and the SHA-256 digest of each separate download. NT 4.0 uses MinGW GCC 4.7.2 and CPython 2.4.4. FreeDOS uses DJGPP GCC 9.3.0 and MicroPython 1.24.1. Run `PYTEST` to check the adapter on an LMX document. In an isolated VM use a [local package folder](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/TOOLS.md). The [sources and licences](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-x86-tool-sources-r1.zip) are available separately.

To rebuild from Full, install GCC and run `REBUILD` in `LMX`. On FreeDOS return to `LMX` and repeat `REBUILD` after each of two reboots. Before starting the result on FreeDOS, reboot once more and run `GCCENV`. The rebuilt kernel and graph are in `OUT/`.

In NT 4.0 Compact use `python24/` with CPython 2.4.4 x86. For FreeDOS use `ABI/MPY/` with MicroPython 1.24.1. Both adapters read and update integer fields in LMX documents. Supply the runtimes separately.

<a id="compiler"></a>
## Installing GCC on Linux x86-64

LMX runs without a compiler. If your system has the glibc dynamic loader, you can install GCC 15.2.0-1 in your LMX directory. The archive is 172.16 MB and the license is GPL-3.0-or-later.

Open `LMX` in Compact or `LMX-Embedded` in the SDK. For Full, use `./lmx` in place of `./lmx-cli`. Refresh the catalogue and, if the GCC version is listed, review the installation plan.

```sh
./lmx-cli install list --online --yes
./lmx-cli install add gcc 15.2.0-1 --online
```

To download and install GCC, run the second command again with `--yes`.
