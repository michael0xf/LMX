# LMX database clients

[Data stores](db.en.md) · [Commander navigator](../db-navigator.en.md) · [All operator groups](../operators.en.md) · [Package source](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L224)

**One loop reads MySQL and PostgreSQL rows and MongoDB documents.** The client for each database opens the connection and determines what makes up a row. In SQL a row holds a set of columns. In MongoDB it holds an entire document, including nested fields and arrays.

| Database | Client and library | Input | Example |
| --- | --- | --- | --- |
| MySQL | [`db.mysql` and Trilogy](db-mysql.en.md) | Host, port, database, user, password and certificate file | [Read the number of books](db-mysql.en.md#example) |
| PostgreSQL | [`db.postgresql` and libpq](db-postgresql.en.md) | A libpq connection string | [Distinguish NULL from an empty string](db-postgresql.en.md#example) |
| MongoDB | [`db.mongodb`, libmongoc and libbson](db-mongodb.en.md) | Connection URI, then database, collection, filter and limit | [Find a book record](db-mongodb.en.md#example) |

For a database in a single file, use the separate [`db.sqlite` package](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L9). SQLite statements and connections have their own methods. Passing either object to `db.client` is invalid.

On Linux and macOS, `lmx_commander --db-clients` prints the versions of all three built-in clients and checks them without contacting a server.

<a id="methods"></a>
## db.client methods

Use `import: @db.client` alongside the chosen database package. The `handle` argument has type `@`. It is an opaque pointer returned by `server\open` and belongs to the thread that opened the client. The `column` argument has type `int`. Column numbering starts at zero.

| Call | Result | Purpose |
| --- | --- | --- |
| [`db.client\state\ready(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L230) | `int` | 1 for a ready client, 0 otherwise. MongoDB connects to the server on demand. |
| [`db.client\sql\query(handle sql)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L240) | `int` | Execute a complete SQL command in MySQL or PostgreSQL. Pass its text as `const: sql :@char`. Returns 0 on success and −1 on error. For MongoDB use [`find`](db-mongodb.en.md#find). |
| [`db.client\state\next(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L232) | `int` | 1 for a new row, 0 at the end of the result, −1 on a read error. |
| [`db.client\state\columns(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L234) | `int` | The number of result columns, 0 for a command with no result set or −1 if the client is not ready. A MongoDB document occupies one column. |
| [`db.client\value\name(handle column)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L260) | `@char` | Column name or 0 on error. SQL accepts a name specified with `AS`. In MongoDB the only column is called `document`. |
| [`db.client\column\isNull(handle column)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L246) | `int` | For the current row, returns 1 for SQL NULL, 0 for a value and −1 on error. |
| [`db.client\value\text(handle column)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L262) | `@char` | The current row's value as text, or 0 for SQL NULL or an error. Extended JSON preserves the BSON types of a MongoDB document. |
| [`db.client\message\error(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L267) | `@char` | Description of the last error. Get it before the next operation on the client. |
| [`db.client\release\close(handle)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L271) | — | Release the result and close the client. The handle is now invalid. |

<a id="lifetime"></a>
## From open to close

If `open` returns 0, check the arguments and available memory. For any other return value, check `ready`. Even when the server refuses a connection, the client may hold an explanation. Close the client on this path too.

A connection holds one active result. A second request returns −1 while that result is active. After `query` or `find` succeeds, call `next` until it returns zero. Each 1 makes a row available for reading. A return value of −1 reports an error even if some rows have already arrived. If you stop early, close the client. Open two clients to read two results independently.

`name`, `text` and `error` copy strings into the current thread's arena, the region of memory LMX uses for that thread's data. A copy survives moving to another row and closing the client for as long as the arena lives. Check the pointer before reading the string. Use `isNull` to tell an empty string from SQL NULL. Arbitrary binary data needs an interface that also supplies a length.

<a id="example"></a>
## How many rows did the query return?

The method accepts a client after a successful `query` or `find`. An empty result gives 0. A read error gives −1. The caller closes the client.

```lm2
Rows:
    import: @layout
    import: @db.client
    input:
        handle :@
        return: int
        count:
            total :int 0
            status :int db.client\state\next(handle)
            while: status = 1
                total += 1
                status := db.client\state\next(handle)
            if: status != 0
                return: -1
            return: total
```

The method counts returned rows. For example, `SELECT COUNT(*) FROM orders` returns a single row containing the order count. To get the count itself, read that row's first column with `text(handle 0)`.

## Values in a query

`query` takes a single nonempty SQL command. Pass form fields and HTTP input separately as parameters to a prepared statement. See [PostgreSQL `PQexecParams`](../../docs/core_catalog/bindings/help/postgresql_postgresql_libpq.md#method-capi_7cca44c86807a073), [Trilogy prepared statements](db-mysql.en.md#trilogy) and [SQLite parameters](../reading/sql.en.md#reading-example-sql-prepare). In MongoDB, build a filter document with fields of the required types.

[Check all three clients without a server](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/clients/check.lm2) · [C implementation](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/clients/clients.c)
