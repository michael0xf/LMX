# MySQL · db.mysql

[Database clients](db-client.en.md) · [SQL databases](db-sql.en.md) · [Package source](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L174)

A bookshop keeps orders in MySQL and a publisher keeps them in PostgreSQL. The same method can read orders from both. The `db.mysql` client uses [Trilogy](#trilogy) to connect over the MySQL protocol. For the SQL command and its result, use the same [db.client methods](db-client.en.md#methods) as for [PostgreSQL](db-postgresql.en.md).

<a id="open"></a>
## Connect to a server

**[`db.mysql\server\open(host port database user password ca)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L189) → `@`**

| Argument | Declaration | Purpose |
| --- | --- | --- |
| `host` | `const: host :@char` | Nonempty MySQL server name. For a verified connection, use a name listed in the server certificate. |
| `port` | `port :int` | TCP port number from 1 to 65,535, usually 3306. |
| `database` | `const: database :@char` | Default database for unqualified table names. An empty string leaves the choice of database to the program. |
| `user` | `const: user :@char` | MySQL account name. |
| `password` | `const: password :@char` | Password for the account. The example takes it as an argument. |
| `ca` | `const: ca :@char` | Path to a file of trusted certificates. TLS verifies the certificate and the server name. An empty string explicitly selects a connection without TLS. |

The client uses the `utf8mb4` character set. The connection timeout is 10 seconds. Read and write timeouts are 30 seconds each.

A return value of 0 means the client could not be created. For any other value call `db.client\state\ready(handle)`. If the connection failed, read `db.client\message\error(handle)` and close the client.

**[`db.mysql\info\version()`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L179) → `@char`** returns the client library version. This call does not require a server connection.

<a id="example"></a>
## How many books are in the order?

The `orders` table in the `shop` database has a unique order number `id` and a quantity `qty`. The method reads the number of books in order `A17`. The `query` call sends the command, `next` reads a row and `text` copies the first column into LMX memory.

```lm2
BookOrder:
    import: @layout
    import: @db.mysql
    import: @db.client
    server:
        const: host :@char
        const: user :@char
        const: password :@char
        const: ca :@char
        return: @char
        quantity:
            handle :@ db.mysql\server\open(host 3306 "shop" user password ca)
            if: handle = 0
                return: 0
            qty :@char 0
            if: db.client\state\ready(handle) = 1
                sql :@char "SELECT qty FROM orders WHERE id = 'A17'"
                if: db.client\sql\query(handle sql) = 0
                    if: db.client\state\next(handle) = 1
                        if: db.client\column\isNull(handle 0) = 0
                            qty := db.client\value\text(handle 0)
            db.client\release\close(handle)
            return: qty
```

If the customer ordered two books, the method returns the string `"2"`. The connection is already closed by then. This example returns 0 for a missing order, SQL NULL or an error. To distinguish those cases, inspect [each return code](db-client.en.md#methods) before closing the client.

If a value contains a zero byte, `text` returns 0 and the client reports an error. For a binary field you can select `HEX(data)` instead. After a protocol error check `ready` and close the client if it is no longer ready.

<a id="trilogy"></a>
## From a SQL command to Trilogy rows

Trilogy is a MySQL client library distributed under the [MIT license](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/LICENSE). Its [C interface](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy.h) offers both stepwise communication and blocking calls. Each layer uses its own pointers. Pass `handle` only to the LMX client methods.

| Operation | Trilogy functions | Data involved |
| --- | --- | --- |
| Connect | [`trilogy_init`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/client.h#L107), [`trilogy_connect`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L33) | A `trilogy_conn_t` holds connection state. A `trilogy_sockopt_t` specifies the address, credentials and TLS options. |
| Execute SQL | [`trilogy_query`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L104) | The command and its byte length. The library reports the number of columns in a result set. |
| Read the result | [`trilogy_read_full_column`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L126), [`trilogy_read_full_row`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L150) | Column descriptions of type `trilogy_column_t` come first. Each row then fills an array of `trilogy_value_t`. |
| Finish | [`trilogy_close`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L178), [`trilogy_free`](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/client.h#L599) | End the exchange and release connection resources. |

The example uses a fixed order number. When a customer supplies the number, bind it separately. The [Trilogy prepared statement API](https://github.com/michael0xf/LMX/blob/main/third_party/lmx_c99_compact/vendor/trilogy/inc/trilogy/blocking.h#L196) provides `trilogy_stmt_prepare`, `trilogy_stmt_execute` and `trilogy_stmt_close`. The `db.client\sql\query` method takes complete SQL text and does not bind values to `?` placeholders.
