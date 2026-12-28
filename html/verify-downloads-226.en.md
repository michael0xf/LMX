# Verify LMX 226 downloads

Archived embedded libraries and module loaders. [Download LMX Commander](verify-downloads.en.md#commander).

Mikhail Kravchenko · [mtkravchenko@gmail.com](mailto:mtkravchenko@gmail.com) · [LMX website](https://michael0xf.github.io/LMX/)

Each ZIP has a separate Ed25519 signature. Save the ZIP, its signature and the [public key](downloads/226/LMX-Ed25519.pem) in one folder. Run the command there with the name of your archive. This example uses OpenSSL 3 and LMX-Embedded for Linux x86-64.

```sh
openssl pkeyutl -verify -pubin -inkey LMX-Ed25519.pem -rawin -in LMX-Embedded-226-linux-x86_64.zip -sigfile LMX-Embedded-226-linux-x86_64.zip.sig
```

Look for `Signature Verified Successfully`. If verification fails, do not run the program. Sizes refer to the ZIP files, using 1 MB = 1,000,000 bytes.

[SHA-256 checksums](downloads/226/SHA256SUMS) · [Checksum file signature](downloads/226/SHA256SUMS.sig)

| Program | ZIP archive | Unpacked | Signature |
|---|---|---|---|
| Embedded kernel with the module loader API | [Windows x64 · 2.54 MB](downloads/226/LMX-Embedded-226-windows-x64.zip) | 11.39 MB | [.sig](downloads/226/LMX-Embedded-226-windows-x64.zip.sig) |
| Embedded kernel with the module loader API | [Linux x86-64 · 2.39 MB](downloads/226/LMX-Embedded-226-linux-x86_64.zip) | 8.93 MB | [.sig](downloads/226/LMX-Embedded-226-linux-x86_64.zip.sig) |
| Module loader | [Windows x64 · 1.40 MB](downloads/226/LMX-Loader-226-windows-x64.zip) | 5.30 MB | [.sig](downloads/226/LMX-Loader-226-windows-x64.zip.sig) |
| Module loader | [Linux x86-64 · 1.50 MB](downloads/226/LMX-Loader-226-linux-x86_64.zip) | 5.43 MB | [.sig](downloads/226/LMX-Loader-226-linux-x86_64.zip.sig) |
