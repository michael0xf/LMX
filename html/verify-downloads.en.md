# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](index.html?lang=en)

<a id="commander"></a>
## Verify an LMX archive

Download the checksums for your build. All lists have the same filename, `SHA256SUMS`. Keep each list in a separate folder alongside the files it covers.

- Windows NT x86 and FreeDOS, Full and Compact graphical and terminal ZIPs — [233-r24 checksums](downloads/233-r24/SHA256SUMS).
- [Full builds](index.html?lang=en#downloads) 233-r17, including standalone Terminal ZIPs, the Android APK and the `LMX-Preview` archives for RISC-V, MIR and WASM — [233-r17 checksums](downloads/233-r17/SHA256SUMS).
- [Compact for embedding in LMX Embedded archives](read.html?doc=language&lang=en#compact) — [233-abi1-r5 checksums](downloads/233-abi1-r5/SHA256SUMS). Verify the entire ZIP before extracting it, including on Android.

The ZIPs have no detached signatures. The full APK and the Compact APK inside Embedded use the same signing key. The certificate’s SHA-256 fingerprint is `963330939bd2082576d91b7a7c4023b73e94adcd4e9b1e717d2f65ac218ed57b`. A matching checksum verifies download integrity. It cannot authenticate the publisher.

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

Verify a FreeDOS archive before copying it to a DOS disk, where the filename may be shortened. Extract each ZIP in full into a separate directory. Once you have verified the full Android APK 233-r17, transfer it to the device and install it.

[Start the full build](commander-download.en.md) · [Choose a compact build](read.html?doc=language&lang=en#compact)

<a id="abi1"></a>
## Compact for embedding

On **Windows NT x86**, load `lmx.dll` from Compact into a 32-bit program. See `lmx.h`, `example.c`, `example.py`, `bindings/`, `pascal/` and `fortran/`. Run `check.exe` to test the library. Use `lmx.exe` for modules.

[LMX Embedded](read.html?doc=language&lang=en#embedded) 233-abi1-r5 includes the ABI 1 library and a loader in `compact/`. Check the ZIP against the [Embedded checksum list](downloads/233-abi1-r5/SHA256SUMS) using the [instructions above](#commander). Open the `LMX-Embedded` folder.

- **Linux x86-64 and macOS arm64 or Intel.** On Linux, the library requires glibc. Compact also runs without it. Run `./check` to test the library, then `./compact/lmx check` for Compact 233-r5.
- **Windows x64.** In PowerShell, run `.\check.exe`, then `.\compact\lmx.exe check` for Compact 233-r5.
- **Linux RISC-V 64 with musl.** Run `./check` and `./compact/lmx check`. The library requires musl on the host. The Compact 233-r5 loader is statically linked.
- **Android.** To install Compact, transfer the signed `compact/LMX-Compact-233-r17-android.apk` to the device. To [test the library with adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md), use `tests/arm64-v8a/check` or `tests/x86_64/check` and the corresponding library from `jniLibs/`.

[Using the library](c-api.en.md#availability) · [Examples by language](read.html?doc=language&lang=en#adapters)

<a id="commander-modules"></a>
## Choosing graphics or terminal in Compact

On Linux x86-64, Windows x64 and macOS, open `LMX-Embedded/compact` and refresh the signed list with `./lmx install list --online --yes`. On Windows use `.\lmx.exe` in place of `./lmx`. The loader lists modules for your system. On desktop systems `lmx` opens a Commander window and `lmx-terminal` runs without a graphical environment. Both can be installed together.

Preview the installation with `./lmx install add lmx-terminal 233-r17 --online`. Add `--yes` to install. Start it with `./lmx install run lmx-terminal 233-r17`. For graphics, replace `lmx-terminal` with `lmx`.

On Android, the `install list` button in the Compact APK only displays available modules. Install the Full APK for graphics or download the [separate ZIP](commander-download.en.md) for Terminal.

Catalogue v2 requires a loader from Embedded 233-abi1-r5 or Full 233-r17. Earlier loaders continue to receive list 16.

<a id="installer"></a>
## How LMX installs compilers and Python for you

The [compact LMX build](read.html?doc=language&lang=en#compact) is the **automatic installer**. The same installer also runs in the full build. It shows the download source, size and destination. Once you confirm, LMX downloads and verifies the archive, extracts it into `data/modules` beside the program and prints the path to the program. Your system `PATH` stays unchanged. Earlier builds, including 233-r2 for macOS, store modules in `~/.lmx-modules`. [Move existing data](commander-download.en.md#data).

Windows x64 and macOS arm64 or Intel offer Python, TinyCC and Clang. Windows x64 also offers GCC. For Compact, open a terminal in `LMX-Embedded/compact`. For a full desktop build, use the directory containing the main `lmx` or `lmx.exe` launcher. To see the list for your system, run `.\lmx.exe install list` in Windows PowerShell or `./lmx install list` on macOS.

For example, if Python version `3.14.11+20261215` appears in the list, preview the installation plan in PowerShell.

```powershell
.\lmx.exe install add python 3.14.11+20261215 --online
```

To install Python, repeat the command with `--yes` at the end. On macOS, replace `.\lmx.exe` with `./lmx`. To install a compiler, use its name and version from the list instead.

**Linux x86-64.** Run `./lmx install list` in `LMX` for the full build or `LMX-Embedded/compact` for Compact. If the system has the x86-64 GNU dynamic loader, the full and compact builds offer Python, GCC, Clang and TinyCC. LMX itself runs without glibc. You can also install packages for glibc through [LMX Embedded](c-api.en.md#lmx_loader_apply).

For example, `lmx_loader_apply("add", "python", "3.14.11+20261215", NULL, 1, 0)` previews the Python installation without downloading the archive. After the user confirms, change the last argument to `1`.

**FreeDOS x86.** Run `LMX check` in the Compact loader to verify the signature of the built-in catalog. The catalog does not yet offer C compilers or Python for FreeDOS. To run Commander, choose the [full build](index.html?lang=en#downloads).

To compile the kernel in the guest, [prepare the compiler in WSL](https://github.com/michael0xf/LMX/blob/main/dev/k3-work/astra-web/x86/native-tools.sh). The `nt` profile uses MinGW GCC 4.7.2 and `dos` uses DJGPP GCC 9.3.0. The script verifies vendor archive SHA-256 hashes. Keep the resulting files in a private VM.

Every Windows NT x86 and FreeDOS ZIP includes two readable kernel trees. The working kernel is in `SRC/kernel/`. The verified bootstrap sources, recipe and Tool program are in `SRC/verified/`. See `SRC/FILES.TSV` for original paths and SHA-256. Compact includes the language adapters alongside the library.

Full also contains Commander, a native Tool in `TOOL/`, modules in `MODULES/` and the original sources and build scripts in `SOURCE.ZIP`. NT Full puts the loader and SDK in `abi/`. FreeDOS Full uses `COMPACT/` and `ABI/`. Run `REBUILD` from `LMX` with a separately installed GCC to rebuild the working kernel. Use MinGW GCC 4.7.2 on NT 4.0 and DJGPP GCC 9.3 on FreeDOS. These ZIPs do not bundle a C compiler or Python. The signed loader list does not yet offer them for either target.

In NT 4.0 Compact use `python24/` with CPython 2.4.4 x86. For FreeDOS use `ABI/MPY/` with MicroPython 1.24.1. Both adapters read and update integer fields in LMX documents. Supply the runtimes separately.

<a id="compiler"></a>
## Installing GCC on Linux x86-64

LMX runs without a compiler. If your system has the glibc dynamic loader, you can install GCC 15.2.0-1 in your LMX directory. The archive is 172.16 MB and the license is GPL-3.0-or-later.

In `LMX` or `LMX-Embedded/compact`, refresh the list and review the installation plan.

```sh
./lmx install list --online --yes
./lmx install add gcc 15.2.0-1 --online
```

To download and install GCC, run the second command again with `--yes`.
