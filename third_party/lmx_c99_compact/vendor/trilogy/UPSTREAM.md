# Trilogy

- [Upstream source](https://github.com/trilogy-libraries/trilogy/tree/1d57606eb0fd1d2404a68775d63e06d6b88b5933) at commit `1d57606eb0fd1d2404a68775d63e06d6b88b5933`.
- [MIT license](LICENSE). The distribution contains ten C sources, `inc/trilogy.h` and eleven headers in `inc/trilogy/`. The headers and eight C sources are unchanged.
- The [LMX build](../../extensions/mysql/CMakeLists.txt) uses OpenSSL 3. The upstream fallback in `src/vendor` and `inc/trilogy/vendor` is only used with OpenSSL older than 1.0.2 and is omitted.

## Local changes

- [blocking.c](src/blocking.c) honours the socket TLS mode in the blocking handshake. It sends and flushes Trilogy's SSL request and completes `trilogy_sock_upgrade_ssl` before authentication. A required mode rejects a server without TLS support. A failed upgrade ends the handshake.
- [client.c](src/client.c) releases the internally allocated socket on DNS or connection failure before ownership passes to the connection. The caller retains ownership on failure when supplying its own socket.
