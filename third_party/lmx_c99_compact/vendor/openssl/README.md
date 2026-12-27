# OpenSSL 3.5.10 for LMX

[Upstream tag](https://github.com/openssl/openssl/tree/openssl-3.5.10) · [License](LICENSE.txt)

This source kit builds static libssl and libcrypto, including the default provider.
Use CMake 3.26 or newer, a C99 compiler and the platform headers and thread API.
The prepared configurations cover little-endian Linux x86-64, AArch64 and RV64,
macOS on Intel and Apple Silicon, and MinGW-w64 x86-64. The database clients
in Commander currently use the native Linux and macOS builds.

```sh
cmake -S . -B out -DCMAKE_BUILD_TYPE=Release
cmake --build out --parallel 4
ctest --test-dir out --output-on-failure
cmake --install out --prefix "$PWD/stage"
```

The example verifies a TLS handshake and rejects a mismatched host name with
a temporary certificate in memory. Real servers need trust anchors. Supply a
CA file or directory to the client or use the platform's /etc/ssl defaults
where applicable. The kit ships no certificates, private keys or openssl.cnf.
It does not auto-load configuration, third-party engines or external providers.
This profile excludes legacy algorithms from the legacy provider and QUIC.

## Refreshing the pinned files

Only the maintainer generating a new snapshot needs upstream Perl and Make.
Review upstream fixes and update the registry, the version and the Trilogy dependency together.
The pinned commit is 938b2b47eb2a7c2d12fd0f23aa14b560249883ca.
Use a clean build directory per target next to the upstream checkout named lib.
Targets are linux-x86_64, linux-aarch64, linux64-riscv64, darwin64-x86_64-cc,
darwin64-arm64-cc and mingw64.

```sh
export SOURCE_DATE_EPOCH=1767225600
perl ../lib/Configure "$target" no-shared no-asm no-apps no-tests no-docs \
    no-module no-engine no-legacy no-zlib no-zstd no-brotli no-dso \
    no-autoload-config no-quic --openssldir=/etc/ssl -std=c99 -fPIC
make build_generated
make build_libs
```

Match sources.cmake to the object lists of the two static archives, including
provider objects. Use compiler dependency files for the internal headers,
included C files and tables. Keep public headers, generated DER sources,
params_idx.c and platform-specific inputs. Compare generated headers per ABI
before sharing any. The three varying headers are configuration.h, bn_conf.h
and dso_conf.h. CMake writes its own build information in the output tree.
Keep original source notices. CMake integration, the build information template
and the example are LMX additions. Never distribute intermediate binaries.
