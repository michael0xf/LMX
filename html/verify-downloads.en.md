# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](index.html?lang=en)

<a id="commander"></a>
## Verify an LMX archive

The [full LMX build](index.html?lang=en#downloads) opens LMX Commander. The [compact LMX build](read.html?doc=language&lang=en#compact) includes only the module loader and libcurl.

The full build is 233-r16 on Linux (graphical and terminal), Windows, macOS and Android. The compact build is 233-r4 on Linux, Windows and macOS and 233-r16 on Android. Both FreeDOS x86 builds are 233-r16, each with a graphical and a terminal edition. The shared checksum file covers all 14 downloads.

Save the ZIP or APK and the shared [SHA-256 checksum file](downloads/233-r16/SHA256SUMS) in the same folder. The ZIP archives are unsigned. Both Android APKs are signed with the same certificate as the previous release. Its SHA-256 fingerprint is `963330939bd2082576d91b7a7c4023b73e94adcd4e9b1e717d2f65ac218ed57b`. A matching checksum verifies download integrity. It cannot authenticate the publisher.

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

After checking an APK, transfer it to the Android device. Verify a FreeDOS archive before copying it to a DOS disk, where the filename may be shortened. Extract each ZIP in full into a separate directory.

[Start the full build](commander-download.en.md) · [Start the compact build](read.html?doc=language&lang=en#compact)

<a id="abi1"></a>
## Embeddable library

On [The LMX language](read.html?doc=language&lang=en#embedded), download the LMX Embedded archive for your system and the [Embedded checksums](downloads/233-abi1-r4/SHA256SUMS). This list covers the three library archives. All three archives are unsigned.

On Linux, run `sha256sum --check --ignore-missing SHA256SUMS`. On macOS, run `shasum -a 256 --ignore-missing -c SHA256SUMS`. In Windows PowerShell, run `Get-FileHash .\LMX-Embedded-233-abi1-r4-windows-x64.zip -Algorithm SHA256` and compare the result with the matching entry in `SHA256SUMS`.

Extract the archive. In `LMX-Embedded`, run `./check` on Linux or macOS, or `.\check.exe` on Windows. To check the loader, run `./compact/lmx check` on Linux or macOS, or `.\compact\lmx.exe check` on Windows.

[Using the library](c-api.en.md#availability) · [Examples by language](read.html?doc=language&lang=en#adapters)

<a id="installer"></a>
## How LMX installs compilers and Python for you

The [compact LMX build](read.html?doc=language&lang=en#compact) is the **automatic installer**. The same installer also runs in the full build. It shows the download source, size and destination. Once you confirm, LMX downloads and verifies the archive, extracts it into `data/modules` beside the program and prints the path to the program. Your system `PATH` stays unchanged. Earlier builds, including 233-r2 for macOS, store modules in `~/.lmx-modules`. [Move existing data](commander-download.en.md#data).

On Windows x64 and macOS arm64 you can choose Python, TinyCC or Clang. Windows x64 also offers GCC. To see the list for your system, open a terminal in the `LMX` folder and run `.\lmx.exe install list` in Windows PowerShell or `./lmx install list` on macOS.

For example, if Python version `3.14.11+20261215` appears in the list, preview the installation plan in PowerShell.

```powershell
.\lmx.exe install add python 3.14.11+20261215 --online
```

To install Python, repeat the command with `--yes` at the end. On macOS, replace `.\lmx.exe` with `./lmx`. To install a compiler, use its name and version from the list instead.

**Linux x86-64.** Run `./lmx install list`. If the system has the x86-64 GNU dynamic loader, the full and compact builds offer Python, GCC, Clang and TinyCC. LMX itself runs without glibc. You can also install packages for glibc through [LMX Embedded](c-api.en.md#lmx_loader_apply).

For example, `lmx_loader_apply("add", "python", "3.14.11+20261215", NULL, 1, 0)` previews the Python installation without downloading the archive. After the user confirms, change the last argument to `1`.

**FreeDOS x86.** Run `LMX check` in the compact build to verify the signature of the built-in catalog. The catalog does not yet offer C compilers or Python for FreeDOS. To run Commander, choose the [full build](index.html?lang=en#downloads).

<a id="compiler"></a>
## Translator and GCC

GCC 15.2.0-1 is distributed separately under GPL-3.0-or-later. The GCC download for Linux x86-64 is 172.16 MB. LMX runs without it.

When you choose the `lmx-tool` translator, the installer automatically adds a compatible version of GCC to the plan. If LMX has already installed that version, it reuses it.

In a Commander build for Linux x86-64 linked against glibc, open a terminal in the `LMX` folder and fetch the signed module list.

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
