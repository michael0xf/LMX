# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](index.html?lang=en)

<a id="commander"></a>
## Verify an LMX archive

Download the checksums for your build. Both lists have the same filename, `SHA256SUMS`. Keep each list in a separate folder alongside the files it covers.

- [Full builds](index.html?lang=en#downloads) 233-r16, including standalone Terminal ZIPs and the Android APK, plus Compact for FreeDOS 233-r16 — [233-r16 checksums](downloads/233-r16/SHA256SUMS).
- [Compact builds bundled with LMX Embedded](index.html?lang=en#compact) — [233-abi1-r4 checksums](downloads/233-abi1-r4/SHA256SUMS). Verify the entire ZIP before extracting it, including on Android.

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

Verify a FreeDOS archive before copying it to a DOS disk, where the filename may be shortened. Extract each ZIP in full into a separate directory. Once you have verified the full Android APK 233-r16, transfer it to the device and install it.

[Start the full build](commander-download.en.md) · [Choose a compact build](index.html?lang=en#compact)

<a id="abi1"></a>
## Embeddable library and Compact

[LMX Embedded](read.html?doc=language&lang=en#embedded) 233-abi1-r4 includes the ABI 1 library and a loader in `compact/`. Check the ZIP against the [Embedded checksum list](downloads/233-abi1-r4/SHA256SUMS) using the [instructions above](#commander). Open the `LMX-Embedded` folder.

- **Linux x86-64 and macOS arm64 or Intel.** On Linux, the library requires glibc. Compact also runs without it. Run `./check` to test the library, then `./compact/lmx check` for Compact 233-r4.
- **Windows x64.** In PowerShell, run `.\check.exe`, then `.\compact\lmx.exe check` for Compact 233-r4.
- **Linux RISC-V 64 with musl, experimental.** Run `./check` and `./compact/lmx check`. The library requires musl on the host. The Compact 233-r4 loader is statically linked.
- **Android.** To install Compact, transfer the signed `compact/LMX-Compact-233-r16-android.apk` to the device. To [test the library with adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/README.md), use `tests/arm64-v8a/check` or `tests/x86_64/check` and the corresponding library from `jniLibs/`.

[Using the library](c-api.en.md#availability) · [Examples by language](read.html?doc=language&lang=en#adapters)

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

**FreeDOS x86.** Run `LMX check` in the compact build to verify the signature of the built-in catalog. The catalog does not yet offer C compilers or Python for FreeDOS. To run Commander, choose the [full build](index.html?lang=en#downloads).

<a id="compiler"></a>
## Translator and GCC

GCC 15.2.0-1 is distributed separately under GPL-3.0-or-later. The GCC download for Linux x86-64 is 172.16 MB. LMX runs without it.

When you choose the `lmx-tool` translator, the installer automatically adds a compatible version of GCC to the plan. If LMX has already installed that version, it reuses it.

On Linux x86-64 with the glibc dynamic loader installed, open a terminal in the `LMX` folder and fetch the signed module list.

```sh
./lmx install: list online yes
```

Replace `VERSION` with the version of `lmx-tool` from the list and review the installation plan.

```sh
./lmx install: add "lmx-tool" "VERSION" online
```

To confirm the installation, repeat the command with the same version number and add `yes`.

```sh
./lmx install: add "lmx-tool" "VERSION" online yes
```
