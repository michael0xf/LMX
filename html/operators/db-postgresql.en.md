# PostgreSQL · db.postgresql

[Database clients](db-client.en.md) · [SQL databases](db-sql.en.md) · [Package source](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L191)

How do you distinguish a missing book price from an empty note? In a SQL result the price carries a NULL flag, while the note holds a string of length zero. The `db.postgresql` client uses libpq. [`db.client`](db-client.en.md#methods) lets you check that flag before reading a value as text.

<a id="open"></a>
## Connect to a server

**[`db.postgresql\server\open(conninfo)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L201) → `@`**

The single argument `const: conninfo :@char` is a nonempty string containing [libpq connection options](db-sql--connection.en.md). One example is `host=db.example.org port=5432 dbname=shop user=reader connect_timeout=5`. You can also supply a URI such as `postgresql://reader@db.example.org:5432/shop`.

| Option | Meaning |
| --- | --- |
| `host`, `port` | PostgreSQL server name and port. |
| `dbname`, `user` | Database and role used to run commands. |
| `connect_timeout` | Connection timeout in seconds. |
| `sslmode`, `sslrootcert` | To connect over TLS and verify the server certificate and host name, use `sslmode=verify-full`. The `sslrootcert` option points to a file of trusted root certificates. |

Check that `open` returned a nonzero pointer, then check `db.client\state\ready(handle)`. If the connection failed, read `db.client\message\error(handle)` before closing the client.

**[`db.postgresql\info\version()`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L196) → `@char`** returns the libpq version. Reading the client library version requires no connection.

<a id="example"></a>
## NULL and an empty string

Any accessible PostgreSQL database will do. The query itself produces a row with two columns.

```lm2
MissingValue:
    import: @layout
    import: @db.postgresql
    import: @db.client
    server:
        const: conninfo :@char
        return: int
        check:
            handle :@ db.postgresql\server\open(conninfo)
            if: handle = 0
                return: -1
            result :int -1
            if: db.client\state\ready(handle) = 1
                sql :@char "SELECT NULL AS missing, '' AS empty_text"
                if: db.client\sql\query(handle sql) = 0
                    if: db.client\state\next(handle) = 1
                        left :int db.client\column\isNull(handle 0)
                        right :int db.client\column\isNull(handle 1)
                        if: left = 1 && right = 0
                            result := 1
            db.client\release\close(handle)
            return: result
```

The method returns 1 when both flags have the expected values and −1 otherwise. You can also read the column names and values while positioned on this row.

| Call on the current row | Result |
| --- | --- |
| `db.client\state\columns(handle)` | 2 |
| `db.client\value\name(handle 0)` | `"missing"` |
| `db.client\column\isNull(handle 0)` | 1 |
| `db.client\value\name(handle 1)` | `"empty_text"` |
| `db.client\column\isNull(handle 1)` | 0 |
| `db.client\value\text(handle 1)` | `""` |

The `query` method passes one statement without parameters to libpq. The client holds the whole result in memory, and `next` selects each row in turn. Limit large results in SQL. Streaming `COPY` requires a separate libpq interface.

<a id="libpq"></a>
## libpq methods

Use the [common interface](db-client.en.md#lifetime) to iterate through MySQL and PostgreSQL rows in the same way. For SQL parameters, binary values or access by row number, libpq offers a dedicated [set of methods](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md). These expect a `PGconn` pointer. A `db.client` handle cannot be used in its place.

| Task | libpq functions and objects |
| --- | --- |
| Check the connection | [`PQconnectdb`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_2ddfc3605fd1818d) creates a `PGconn` connection from an options string. [`PQstatus`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_9b2050117e282cc1) reports its state and [`PQerrorMessage`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_54127c46fd5b2190) explains a failure. |
| Pass values separately | [`PQexecParams`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7cca44c86807a073) accepts a command with `$1`, `$2` placeholders and arrays of values, types, lengths and formats. [`PQexec`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_d8646e2ff435cf8c) accepts complete SQL text. |
| Read the result | [`PQresultStatus`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7caee68362a66b3e) checks the status of a `PGresult`. [`PQgetisnull`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_90da7a1ea658bc17), [`PQgetlength`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7901027b43865f89) and [`PQgetvalue`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_71f5881f91148b30) take zero-based row and column numbers. |
| Release resources | [`PQclear`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_90fbffab2fd99ea4) releases the result and [`PQfinish`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_135fd64ce24116bc) closes the connection. |

[Parse options without connecting to a server](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#scenario-more_data_libpq_conninfo) · [Rows and columns](db-sql--results.en.md) · [Transactions](db-sql--transactions.en.md)
