# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](index.html?lang=en)

<a id="commander"></a>
## Verify an LMX archive

Download the checksums for your build. All lists have the same filename, `SHA256SUMS`. Keep each list in a separate folder alongside the files it covers.

- [Full, Compact and Preview](index.html?lang=en#downloads) for all platforms — [233-r33 checksums](downloads/233-r33/SHA256SUMS).
- [LMX Embedded SDK](read.html?doc=language&lang=en#compact-sdk) — [233-abi1-r33 checksums](downloads/233-abi1-r33/SHA256SUMS).

All packages belong to release **233-r33**. In SDK filenames, `abi1` identifies the binary interface version.

Verify the entire ZIP or APK before extraction or installation.

ZIP files have no detached signatures. The loader checks the size and SHA-256 digest of each package against the signed catalogue. The Full and Compact APKs use the same signing key. The certificate’s SHA-256 fingerprint is `963330939bd2082576d91b7a7c4023b73e94adcd4e9b1e717d2f65ac218ed57b`. A matching checksum verifies download integrity. It cannot authenticate the publisher.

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

Verify a FreeDOS archive before copying it to a DOS disk, where the filename may be shortened. Extract each ZIP in full into a separate directory. Once you have verified the full Android APK 233-r33, transfer it to the device and install it.

[Start the full build](commander-download.en.md) · [Choose a compact build](read.html?doc=language&lang=en#compact)

<a id="abi1"></a>
## Compact for embedding

On **Windows NT x86**, load `lmx.dll` from Compact into a 32-bit program. See the [repository](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api) for headers and examples. Run `check.exe` to test the library. Use `lmx.exe` for modules.

Compact provides the LMX language library with the kernel, module loader, libcurl and their dependencies, along with headers, adapters and library clients. Open `LMX` in a standalone Compact archive or `LMX-Embedded` in the [LMX Embedded SDK](read.html?doc=language&lang=en#compact-sdk). The graphics archive and SDK include the windowed client.

- **Linux x86-64 and macOS arm64 or Intel.** Run `./check`, then `./lmx-cli check`. Use `./lmx-gui` for a graphical report. On Linux, the library needs glibc and the report window uses Zenity or xmessage. On macOS you can also open `LMX-Compact.command`.
- **Windows x64.** In PowerShell, run `.\check.exe`, then `.\lmx-cli.exe check`. To see the result in a window, launch `.\lmx-gui.exe`.
- **Linux RISC-V 64 with musl.** Run `./check` and `./compact/lmx check`. Both clients use the same `liblmx.so` for RV64GC with the LP64D ABI. Run `./lmx-gui` with Zenity or xmessage installed to open the window. Before installing online, run `./compact/lmx install list --online --yes`.
- **Android.** Use the standalone Compact APK or the signed `compact/LMX-Compact-233-r33-android.apk` from the SDK. To [test the library with adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md), use `tests/arm64-v8a/check` or `tests/x86_64/check` and the corresponding library from `jniLibs/`.
- **Android Compact Terminal.** Choose the arm64 or x86-64 ZIP. [Set the directory and library path](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md), then run `./lmx check`. Before installing online, refresh the catalogue with `./lmx install list --online --yes`.

[Using the library](c-api.en.md#availability) · [Examples by language](read.html?doc=language&lang=en#adapters)

<a id="commander-modules"></a>
## Installing Commander from Compact

On Linux x86-64, Windows x64 and macOS, open `LMX` in Compact or `LMX-Embedded` in the SDK and refresh the local copy of the signed catalogue with `./lmx-cli install list --online --yes`. In PowerShell use `.\lmx-cli.exe` in place of `./lmx-cli`. Choose `lmx` for a window or `lmx-terminal` for the terminal. You can install both.

Replace `VERSION` in `./lmx-cli install add lmx-terminal VERSION --online` with the version shown in the refreshed list. Review the plan, then repeat the command with `--yes` at the end to install. The client prints the installed program’s path. Start it separately.

On Android, open Compact, tap **Update** and select a row. Tap **Plan** to review the download, then **Install** and confirm. To save a copy of an APK, tap **Save** and choose a destination. **Remove** deletes the selected installation. To run Commander, install the Full APK or download the [Full Terminal ZIP](commander-download.en.md). For loader commands in a terminal, choose [Compact Terminal](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md).

The signed v2 catalogue lists packages for all platforms. Copy the name and version from the first two fields of a row. A plain name selects a package for your system or a universal package. Use `name@platform` to download a build for another system. The loader keeps those builds separate. Running a binary requires a compatible processor and operating system.

After refreshing the catalogue, preview the Windows x64 Compact ZIP download. Append `--yes` to download the file.

```sh
./lmx-cli install add lmx-compact@windows-x86_64 233-r33 --online
```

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

Every Windows NT x86 and FreeDOS ZIP includes two readable kernel trees. The working kernel is in `SRC/kernel/`. The verified bootstrap sources, recipe and Tool program are in `SRC/verified/`. See `SRC/FILES.TSV` for original paths and SHA-256. Both editions include the translator and its graph under `TOOL/`.

Full for Windows NT x86 and FreeDOS includes the LMX files with their original names in `SOURCE.ZIP`. Extract this archive on a volume that supports long filenames. The target libraries are in `ABI/FULL/`. On FreeDOS, `ABI/FULL/FILES.TXT` maps the short names to the original filenames. The loader is in `abi/` on Windows NT x86 and `COMPACT/` on FreeDOS.

**On-demand installation in Full and Compact 233-r33.** On FreeDOS extract the ZIP at the drive root, for example in `C:\LMX`. Run `GET GCC` or `GET PYTHON` from the `LMX` directory. The loader checks the [signed catalogue](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/modules.v2.lmx) and the SHA-256 digest of each separate download. NT 4.0 uses MinGW GCC 4.7.2 and CPython 2.4.4. FreeDOS uses DJGPP GCC 9.3.0 and MicroPython 1.24.1. Run `PYTEST` to check the adapter on an LMX document. In an isolated VM use a [local package folder](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/TOOLS.md). The [sources and licences](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-x86-tool-sources-r1.zip) are available separately.

To rebuild in either edition, install GCC and run `REBUILD` in `LMX`. On Windows NT this takes one run. On FreeDOS, reboot, return to `LMX` and run `REBUILD` again. After the second reboot, return to `LMX` and run `GCCENV` before starting `OUT\LMX`. The rebuilt kernel and graph are in `OUT/`.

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
