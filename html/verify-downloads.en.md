# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](https://michael0xf.github.io/LMX/)

[Commander 233-r1 with Klava](read.html?doc=keyboard&lang=en) has [SHA-256 checksums](downloads/233-r1/SHA256SUMS). Both archives are unsigned. Matching checksums verify download integrity but do not authenticate the publisher.

Each 229-r3 ZIP has a separate Ed25519 signature. Save the ZIP, its signature and the [public key](downloads/229-r3/LMX-Ed25519.pem) in one folder. Run the command there with the name of your archive. This example uses OpenSSL 3 and Commander for Linux x86-64.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Commander-Window-229-r3-linux-x86_64.zip -sigfile LMX-Commander-Window-229-r3-linux-x86_64.zip.sig
```

Look for `Signature Verified Successfully`. If verification fails, do not run the program. Sizes refer to the ZIP files, using 1 MB = 1,000,000 bytes.

<a id="commander"></a>
## LMX Commander

- [Linux x86-64 · 229-r3 · ZIP 18.15 MB](downloads/229-r3/LMX-Commander-Window-229-r3-linux-x86_64.zip) · 55.78 MB unpacked · [.sig](downloads/229-r3/LMX-Commander-Window-229-r3-linux-x86_64.zip.sig) · [SHA-256](downloads/229-r3/SHA256SUMS) · [Checksum file signature](downloads/229-r3/SHA256SUMS.sig)
- [Windows x64 · 229-r3 · ZIP 16.53 MB](downloads/229-r3/LMX-Commander-Window-229-r3-windows-x64.zip) · 50.10 MB unpacked · [.sig](downloads/229-r3/LMX-Commander-Window-229-r3-windows-x64.zip.sig) · [SHA-256](downloads/229-r3/SHA256SUMS) · [Checksum file signature](downloads/229-r3/SHA256SUMS.sig)

Extract the ZIP and open the `LMX-Commander` directory.

| System | Check the installation | Open a window | Start in the terminal |
| --- | --- | --- | --- |
| Linux | `./mix check` | `./mix` | `./mix terminal` |
| Windows (PowerShell) | `.\mix.exe check` | `.\mix.exe` | `.\mix.exe terminal` |

[Getting started](commander-download.en.md).

[Applications in the full edition](read.html?doc=tools&lang=en#applications)

<a id="abi1"></a>
## Embedded library 229-abi1-preview1

- [Linux x86-64 · ZIP 3.01 MB](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-linux-x86_64.zip) · 10.47 MB unpacked · [.sig](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-linux-x86_64.zip.sig)
- [Windows x64 · ZIP 3.05 MB](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-windows-x64.zip) · 10.44 MB unpacked · [.sig](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-windows-x64.zip.sig)
- [macOS · Intel · ZIP 3.24 MB](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-macos-x86_64.zip) · 11.40 MB unpacked · [.sig](downloads/229-abi1-preview1/LMX-Embedded-229-abi1-preview1-macos-x86_64.zip.sig)

[Public key](downloads/229-abi1-preview1/LMX-Ed25519.pem) · [SHA-256](downloads/229-abi1-preview1/SHA256SUMS) · [Checksum file signature](downloads/229-abi1-preview1/SHA256SUMS.sig)

## Module loader from release 226-r2

[SHA-256 checksums](downloads/226-r2/SHA256SUMS) · [Checksum file signature](downloads/226-r2/SHA256SUMS.sig)

| Program | ZIP archive | Unpacked | Signature |
|---|---|---|---|
| Embeddable kernel | [Linux x86-64 · 2.39 MB](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip) | 8.93 MB | [.sig](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip.sig) |

Use `mix about` in Commander or `lmx about` in the translator for the full MIT license and author contact details.

<a id="compiler"></a>
## Translator and GCC

On Linux x86-64 you can install the translator with GCC from Commander. The first command fetches the signed catalogue. The second previews the installation plan. The third confirms the download. The installer reuses a matching version of GCC installed through this manager.

GCC 15.2.0-1 is distributed separately under GPL-3.0-or-later. The GCC download for Linux x86-64 is 172.16 MB. Commander and the embeddable library run without it.

```sh
./mix install list --online --yes
./mix install add lmx-tool 226-r2 --online
./mix install add lmx-tool 226-r2 --online --yes
```

[Release 226 archive for Windows x64 and Linux](verify-downloads-226.en.md)
