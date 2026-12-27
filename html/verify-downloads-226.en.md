# Verify LMX 226 downloads

Release 226 archive. These Commander builds include SQLite only.

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](https://michael0xf.github.io/LMX/)

Each ZIP has a separate Ed25519 signature. Save the ZIP, its signature and the [public key](downloads/226/LMX-Ed25519.pem) in one folder. Run the command there with the name of your archive. This example uses OpenSSL 3 and Commander for Linux x86-64.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Commander-226-linux-x86_64.zip -sigfile LMX-Commander-226-linux-x86_64.zip.sig
```

Look for `Signature Verified Successfully`. If verification fails, do not run the program. Sizes refer to the ZIP files, using 1 MB = 1,000,000 bytes.

[SHA-256 checksums](downloads/226/SHA256SUMS) · [Checksum file signature](downloads/226/SHA256SUMS.sig)

| Program | ZIP archive | Unpacked | Signature |
|---|---|---|---|
| Commander, window and terminal | [Linux x86-64 · 12.86 MB](downloads/226/LMX-Commander-Window-226-linux-x86_64.zip) | 52.02 MB | [.sig](downloads/226/LMX-Commander-Window-226-linux-x86_64.zip.sig) |
| Commander, terminal | [Windows x64 · 7.89 MB](downloads/226/LMX-Commander-226-windows-x64.zip) | 33.79 MB | [.sig](downloads/226/LMX-Commander-226-windows-x64.zip.sig) |
| Commander, terminal | [Linux x86-64 · 8.29 MB](downloads/226/LMX-Commander-226-linux-x86_64.zip) | 34.32 MB | [.sig](downloads/226/LMX-Commander-226-linux-x86_64.zip.sig) |
| Commander, terminal | [Linux ARM64 · 10.18 MB](downloads/226/LMX-Commander-226-linux-arm64.zip) | 29.84 MB | [.sig](downloads/226/LMX-Commander-226-linux-arm64.zip.sig) |
| MP3 player | [Windows x64 · 0.85 MB](downloads/226/LMX-Player-226-windows-x64.zip) | 3.39 MB | [.sig](downloads/226/LMX-Player-226-windows-x64.zip.sig) |
| MP3 player | [Linux x86-64 · 0.91 MB](downloads/226/LMX-Player-226-linux-x86_64.zip) | 3.46 MB | [.sig](downloads/226/LMX-Player-226-linux-x86_64.zip.sig) |
| Embedded kernel with the module loader API | [Windows x64 · 2.54 MB](downloads/226/LMX-Embedded-226-windows-x64.zip) | 11.39 MB | [.sig](downloads/226/LMX-Embedded-226-windows-x64.zip.sig) |
| Embedded kernel with the module loader API | [Linux x86-64 · 2.39 MB](downloads/226/LMX-Embedded-226-linux-x86_64.zip) | 8.93 MB | [.sig](downloads/226/LMX-Embedded-226-linux-x86_64.zip.sig) |
| Module loader | [Windows x64 · 1.40 MB](downloads/226/LMX-Loader-226-windows-x64.zip) | 5.30 MB | [.sig](downloads/226/LMX-Loader-226-windows-x64.zip.sig) |
| Module loader | [Linux x86-64 · 1.50 MB](downloads/226/LMX-Loader-226-linux-x86_64.zip) | 5.43 MB | [.sig](downloads/226/LMX-Loader-226-linux-x86_64.zip.sig) |

Use `mix about` in Commander or `lmx about` in the translator for the full MIT license and author contact details.
