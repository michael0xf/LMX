# Verify LMX downloads

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](https://michael0xf.github.io/LMX/)

Each ZIP has a separate Ed25519 signature. Save the ZIP, its signature and the [public key](downloads/226-r2/LMX-Ed25519.pem) in one folder. Run the command there with the name of your archive. This example uses OpenSSL 3 and Commander for Linux x86-64.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Commander-226-r2-linux-x86_64.zip -sigfile LMX-Commander-226-r2-linux-x86_64.zip.sig
```

Look for `Signature Verified Successfully`. If verification fails, do not run the program. Sizes refer to the ZIP files, using 1 MB = 1,000,000 bytes.

<a id="abi1"></a>
## Embedded library 226-abi1-preview1

[LMX-Embedded with ABI 1 · Linux x86-64 · 2.43 MB](downloads/226-abi1-preview1/LMX-Embedded-226-abi1-preview1-linux-x86_64.zip) · [.sig](downloads/226-abi1-preview1/LMX-Embedded-226-abi1-preview1-linux-x86_64.zip.sig) · [Public key](downloads/226-abi1-preview1/LMX-Ed25519.pem)

[SHA-256](downloads/226-abi1-preview1/SHA256SUMS) · [Checksum file signature](downloads/226-abi1-preview1/SHA256SUMS.sig)

## LMX 226-r2

[SHA-256 checksums](downloads/226-r2/SHA256SUMS) · [Checksum file signature](downloads/226-r2/SHA256SUMS.sig)

| Program | ZIP | Signature |
|---|---|---|
| Commander, window and terminal | [Linux x86-64 · 17.10 MB](downloads/226-r2/LMX-Commander-Window-226-r2-linux-x86_64.zip) | [.sig](downloads/226-r2/LMX-Commander-Window-226-r2-linux-x86_64.zip.sig) |
| Commander, terminal | [Linux x86-64 · 10.30 MB](downloads/226-r2/LMX-Commander-226-r2-linux-x86_64.zip) | [.sig](downloads/226-r2/LMX-Commander-226-r2-linux-x86_64.zip.sig) |
| Commander, terminal | [Linux ARM64 · 10.48 MB](downloads/226-r2/LMX-Commander-226-r2-linux-arm64-gnu.zip) | [.sig](downloads/226-r2/LMX-Commander-226-r2-linux-arm64-gnu.zip.sig) |
| Terminal MP3 player | [Linux x86-64 · 0.84 MB](downloads/226-r2/LMX-Player-226-r2-linux-x86_64.zip) | [.sig](downloads/226-r2/LMX-Player-226-r2-linux-x86_64.zip.sig) |
| Embeddable kernel | [Linux x86-64 · 2.39 MB](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip) | [.sig](downloads/226-r2/LMX-Embedded-226-r2-linux-x86_64.zip.sig) |

Both Commander editions were built with GCC. They include SQLite and clients for MySQL, PostgreSQL and MongoDB. Configure your own server and account details.

The player works on its own in a terminal. To install it for terminal Commander, run `./mix install list --online --yes` and then `./mix install add player 226-r2 --online --yes`. The window edition plays MP3 files directly.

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
