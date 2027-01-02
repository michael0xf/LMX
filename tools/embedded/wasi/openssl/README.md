# OpenSSL 3.5.10 для WASI

Из каталога `abi/full` соберите и выполните пример с Zig 0.17.1 и Node.js 24.

```sh
zig cc -target wasm32-wasi -Oz -fno-lto -Iopenssl/include openssl/example.c libssl.a libcrypto.a -lwasi-emulated-signal -lwasi-emulated-getpid -o client.wasm
node openssl/static.mjs client.wasm
node openssl/check.mjs
```

Пример создаёт временный сертификат и соединяет два экземпляра TLS в памяти.
Проверяются соединение с ожидаемым именем сервера и отказ при несовпадении.
Модуль `openssl.wasm` предоставляет те же функции C через экспорты WebAssembly.

## OpenSSL for WASI

Build the static example above from `abi/full`. For dynamic loading use
`import {openOpenSSL,sha256} from './openssl/index.mjs'` in an ES module.
Each call to `openOpenSSL()` returns an independent WebAssembly.Instance.
Use its exports and memory together. The API uses wasm32 offsets.
The separate `sha256(bytes, instance)` helper accepts a Uint8Array up to 16 MiB.

This single-thread profile uses WASI random_get through wasi-libc getentropy.
Provide bytes through memory BIOs and configure certificate trust in the client.
There are no host sockets, dynamic providers, locked memory, terminal UI,
preopened directories or native dependencies. The example checks TLS and
hostname verification using a temporary certificate in memory.
