# HTTP и HTTPS для WASI

Модуль WebAssembly выполняет код libcurl, kurl и OpenSSL. Доверенное приложение
Node.js выбирает адрес, устанавливает одно TCP-соединение и передаёт байты.
Проверка сертификата и имени сервера выполняется библиотекой OpenSSL в WASM.
Запросы не регистрируются автоматически в интерфейсе для программ LMX.

Из каталога `abi/full` запустите `node transfer/check.mjs`. Проверка работает
на локальном интерфейсе. Для тестирования HTTPS с временным сертификатом
установите утилиту openssl и задайте `LMX_WASI_TEST_TLS=1`. Для обычных запросов
к HTTPS достаточно Node.js 24.

```js
import {get} from './transfer/index.mjs';
const data = await get(url, {maxBytes: 100000});
const viaKlib = await get(url, {klib: true, ca: trustedCABundle});
```

## Calling the transfer libraries

Provide a trusted HTTP(S) URL. The optional `ca` argument holds a PEM trust
bundle as a Buffer or string. The default uses Node's bundled root certificates.
Use `klib: true` to read via kurl and libcurl's multi interface. kurl expects
a nonempty file. The default uses curl_easy_perform. Each call returns a
Buffer and limits the response body to `maxBytes` (1 to 1,048,576 bytes).
Each isolated instance handles a single connected stream. There is no proxy,
automatic redirection, cookie jar or persistent connection between calls.
Restrict URLs in the host before granting a service to the guest.

The prebuilt `transfer.wasm` reactor exposes the C entry points of both
archives. Its memory holds all guest pointers. The transport requires WASI
Preview 1 and the synchronous `lmx_transfer.io` import in `worker.mjs`.
The trusted parent supplies a TCP stream through a bounded shared buffer.

To compile the example in `abi/full` with static libraries and test it:

```sh
zig cc -target wasm32-wasi -Oz -fno-lto -mexception-handling -mexec-model=reactor -Itransfer/include -DCURL_STATICLIB transfer/client.c -Wl,--export=wt_read,--export=malloc liblmx_klib.a libcurl.a libz.a libssl.a libcrypto.a -lwasi-emulated-getpid -lwasi-emulated-signal -o client.wasm
node transfer/check.mjs client.wasm
```
