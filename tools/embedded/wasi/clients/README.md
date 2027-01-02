# Клиенты СУБД / Database clients

Node.js 24. В распакованном комплекте зависимости уже установлены. Пример из корня ZIP.
Dependencies are bundled. From the extracted ZIP root, use the asynchronous API.

```js
import {database, redis} from './abi/full/clients/index.mjs';
const result = await database('postgresql', {uri:process.env.PGURI}, 'SELECT 6*7 AS answer');
const pong = await redis(['PING'], '127.0.0.1', 6379);
```

Запросы выполняет доверенный код Node.js. Не передавайте гостевой программе пароли,
произвольные запросы или адреса серверов. Подключение Redis использует TCP без TLS.
В PostgreSQL поддерживается один адрес. Для MySQL вне локального интерфейса требуется файл CA.

Call these functions from trusted Node code. The caller controls the server, credentials,
query and any CA files. Do not forward untrusted guest input. Each call opens and closes its
own connection. SQL queries return `{columns, rows}`, preserving text and null values.
Row limit defaults to 100, up to 10000 rows and 1 MiB of result text.

- `database('postgresql', {uri}, sql, limit)` accepts PostgreSQL URLs or libpq keywords,
  parsed by the included WASM module. One host. TLS verifies the CA and hostname.
  Default connections outside loopback use TLS. Prefer, require and verify modes all
  require verified TLS. Use sslmode=disable only on trusted networks.
- `database('mysql', {host, port, user, password, database, ca}, sql, limit)` connects
  to MySQL or MariaDB. A CA file is required outside loopback.
- `database('mongodb', {uri, database, collection}, filter, limit)` accepts an Extended
  JSON filter string. One canonical Extended JSON document per row.
- `redis(args, host, port)` sends a single text command via plain TCP on a trusted
  network. The WASM hiredis implementation formats and reads RESP2.

Run `node abi/full/clients/check.mjs` for local checks. For live integration tests
run `node abi/full/host/db-check.mjs` with PostgreSQL and Redis server tools.
For MariaDB and MongoDB the repository CI runs `node tools/embedded/wasi/check-servers.mjs ABI_DIR`
with Docker. The optional `--both` flag also tests a separately built native provider.
