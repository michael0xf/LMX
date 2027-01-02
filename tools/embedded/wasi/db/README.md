# Локальные операции PostgreSQL и MongoDB в WebAssembly

В распакованном ZIP запустите `node abi/full/db/check.mjs` с Node.js 24.
Модуль использует WASI Preview 1. Linux, нативные драйверы и серверы СУБД
для этих операций не нужны.

```js
import {postgresOptions, mongoDatabase, findCommand, insertCommand}
  from './abi/full/db/index.mjs';

console.log(postgresOptions('postgresql://db:5432/sample%20db'));
console.log(mongoDatabase('mongodb://localhost/photos?appName=LMX'));
const query = findCommand('items', {n: {$gte: 3}}, 'majority');
const insert = insertCommand('items', {n: 5}, {w: 1, journal: true});
console.log(query.command, insert.bytes);
```

* `postgresOptions` разбирает строку подключения libpq в формате URI или
  `ключ=значение`. Возвращает только заданные параметры, включая пароль,
  если он есть. `postgresDatabase` возвращает только имя базы или `null`.
* `escapeBytea` кодирует байты по правилам автономной `PQescapeBytea`.
  `unescapeBytea` читает текстовое представление bytea из результата
  PostgreSQL, в том числе в шестнадцатеричной записи. У этих функций разные
  уровни экранирования.
* `mongoDatabase` извлекает имя базы из пути MongoDB URI. Проверяет схему
  и декодированный путь. Не проверяет адреса узлов и параметры клиента.
* `findCommand` и `insertCommand` собирают BSON с помощью libbson и функций
  mongoc для readConcern и writeConcern. Поле `bytes` содержит BSON,
  поле `command` содержит объект в формате Relaxed Extended JSON.
  Сетевое подключение и отправка команд в этот модуль не входят.

# Offline PostgreSQL and MongoDB operations in WebAssembly

Run `node abi/full/db/check.mjs` from the extracted ZIP using Node.js 24.
This WASI Preview 1 module runs without Linux, native drivers or a DB server.

* `postgresOptions` uses libpq to parse URI or key/value connection strings.
  It returns explicit options, including a password if supplied. Use
  `postgresDatabase` to return just the database name or `null`.
* `escapeBytea` implements the standalone libpq bytea encoder.
  `unescapeBytea` accepts PostgreSQL result text in hex or escape format.
  The input and output formats use different escaping levels.
* `mongoDatabase` extracts a database name from the MongoDB URI path,
  checking its scheme and decoded path. It does not validate hosts or options.
* `findCommand` and `insertCommand` construct BSON using libbson and the
  mongoc read and write concern APIs. The returned object contains BSON
  `bytes` and a Relaxed Extended JSON object named `command`.

The offline API exposes C functions via `openDB().exports` with instance-local
memory. The module does not connect to servers or execute queries.
