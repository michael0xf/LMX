# Building a microservice

**The LMX microservice builder** turns a single `service.lmx` file into the source code for a service, including database queries and HTTP handlers.

You order two books. The shop never confirms the purchase. Should you try again and risk getting four?

The shop gives the order a number of its own, say `A17`. It can send the request again under that number. The order service keeps just one record, and the shop can pass a link to the warehouse.

The [order description](../docs/com.mtk.map/http/orders/service.lmx) specifies the fields, validation rules, [HTTP](reading/http.en.md#reading-content) routes and storage settings. The [service package](#service) turns this description into an [LMX application](../docs/com.mtk.map/http/orders/orders.lm2) with an embedded HTTP server and a SQLite database. There is no separate database server to install.

<a id="run"></a>
## The first order

On Linux, [build the LMX tool from the seed](../docs/com.mtk.map/validation/native/README.md#получение-tool-из-seed). Run these commands in the same shell from the repository root. The variable `D` holds the path to your working directory. The build script needs a fresh directory and creates `$D/orders` itself.

```sh
A=docs/com.mtk.map/http/orders
S=lmx-dev/libraries/service
CC=gcc BUILD_CATALOGUE=1 sh "$A/build.sh" "$D/tool/lmx" "$D/orders"
(cd "$D/orders" && ./product/lmx)
```

The first line gives the port number. Open a second terminal and substitute that number for `PORT`. The address `127.0.0.1` refers to this computer.

```sh
base=http://127.0.0.1:PORT
curl -i "$base/health"
curl -i -d 'id=A17&sku=BOOK&qty=2' "$base/orders"
curl -i "$base/orders/A17"
```

The service checks that it can read the table, then replies with status `200` to the first request. The second request orders two books. The reply carries status `201` and a line that reads `Location: /orders/A17`. The third command looks up the order at that address.

```json
{"id":"A17","sku":"BOOK","qty":2}
```

In the command with `-d`, change `qty=2` to `qty=7` and keep the same order number. The service replies with status `409` and the message `duplicate order`. Look up `A17` again. The quantity is still two.

[![Creating order A17, submitting the same number with another quantity and reading the original order.](figures/orders/orders-created.png)](figures/orders/orders-created.png)

If a reply goes missing, start with the last command. If you get `200`, compare the product and quantity. If you get `404`, resubmit the order under the same number. Even if the original request arrives in the meantime, there will be only one record.

| Request | Reasons for rejection |
|---|---|
| `POST /orders` | `415` for an unsupported media type, `400` for invalid fields, `409` for a duplicate number |
| `GET /orders/{id}` | `400` for an invalid number, `404` for an unknown order |
| `GET /health` | `503` if the service cannot read the orders table |

<a id="restart"></a>
## Where did the orders go?

Stop the service from the second terminal with `curl -i -X POST "$base/finish"`. In the first terminal, repeat just the command that started it.

```sh
(cd "$D/orders" && ./product/lmx)
```

Update the port number in `base` and look up `A17` again. The port may have changed. The order is still there. With the `sqlite3` utility you can also read it straight from the table. The command below runs in the directory containing `orders.sqlite`.

[![After a restart on a different port, the HTTP response and the SQLite query both show two books on order A17.](figures/orders/orders-reopened.png)](figures/orders/orders-reopened.png)

If all the orders seem to have disappeared, check **which directory you started the service from**. The [description](../docs/com.mtk.map/http/orders/service.lmx) gives a file name without a directory.

```lmx
    storage:
        driver: "sqlite"
        path: "orders.sqlite"
```

SQLite opens `orders.sqlite` in the **current directory**. If the file is missing, SQLite creates one. You can run the same executable in a different directory to try out a new sales procedure on a separate set of orders.

On each start the service runs [a statement](../docs/com.mtk.map/http/orders/orders.lm2#L16) beginning with `CREATE TABLE IF NOT EXISTS orders`. It leaves an existing table and its rows intact and [checks](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/service/service.lm2#L75-L94) that SQLite can prepare the insert and lookup statements. If the old table lacks the `qty` column, for example, the service stops before opening a port. A schema change requires a separate migration.

The other database in the build directory, `build.sqlite`, is a [catalogue of the program](#mapping). You can regenerate it from source. Preserve `orders.sqlite` when upgrading the service.

<a id="agent-orders"></a>
## Looking up an order with an agent

A customer writes, “I clicked twice. How many books will you send me?” An agent can answer by looking up the order. It needs only read access.

The [build script](../docs/com.mtk.map/http/orders/build.sh) adds [two actions](../docs/com.mtk.map/http/orders/service_actions.lm2) for an [agent](agents.en.md#mcp). At `/mcp` on the same port a reader sees `find`. A writer also sees `insert`. Both actions use the same `OrderStore` methods as the shop's order form.

Before starting the service, set `LMX_MCP_TOKEN` for reading and a separate `LMX_MCP_WRITE_TOKEN` for writing. Choose a different random string of 48 hexadecimal digits for each key.

Configure the client with the address `http://127.0.0.1:PORT/mcp` and the header `Authorization: Bearer <key>`. With neither key set, `POST /mcp` returns `403`. These keys apply only to `/mcp`. The regular order and shutdown routes remain available on this computer without a key.

> Use find to look up order A17. Give me the product code and quantity. If there is no such order, say so.

You can check that the shop and the agent see the same order without connecting a model. Stop the local service with `curl -i -X POST "$base/finish"`. In the first terminal run these two [tests](../docs/com.mtk.map/http/orders/README.md) from the repository root.

```sh
sh "$A/check.sh" "$D/orders"
sh "$A/check_actions.sh" "$D/orders"
```

The [first](../docs/com.mtk.map/http/orders/check.sh) checks duplicate orders and reads the records after a restart. The [second](../docs/com.mtk.map/http/orders/check_actions.sh) accepts `A17` from the shop and reads it through MCP. Order `B-2` travels in the opposite direction. Each test uses its own temporary database.

<a id="request"></a>
## Handling a request

The [entry point](../docs/com.mtk.map/http/orders/program.lm2) consists of one call to `OrderApp.start\run()`. The method opens the database, checks the table and passes a handler and the connection to the [server](../docs/com.mtk.map/http/app/README.md).

```lm2
port :int http.application\listen(0 @(OrderSite\handle) database)
```

Zero lets the operating system choose a port. When a request arrives, the server calls `OrderSite\handle`. The handler receives the connection in `req\userData`. A test can provide a different database and use the same handler.

The shop submits an `application/x-www-form-urlencoded` form. The order number and product code each contain 1 to 32 ASCII letters, digits, hyphens or underscores. The quantity uses up to four decimal digits and must be between 1 and 9999. The validated fields form one record.

```lm2
Order:
    id :@char 0
    sku :@char 0
    qty :int 0
```

The method `OrderStore\row\insert` receives the connection and the address of the record. It executes a single parameterized statement. The database enforces uniqueness as it inserts the row. Checking for an unused number first would leave time for another request to claim it.

```sql
INSERT INTO orders(id,sku,qty) VALUES(?1,?2,?3) ON CONFLICT(id) DO NOTHING
```

The `db.sqlite` package binds values by position. If the database inserts a row, the handler returns the order. If the statement succeeds but inserts no rows, the handler reports a duplicate. A database error yields `503`.

The handler uses the request strings until it sends the response. When reading an order, it copies the product code before releasing the SQL result. This example processes one request at a time. Each concurrent worker would need its own record and connection.

<a id="mapping"></a>
## Mapping fields to columns

**Object-relational mapping** (ORM) connects a record in the program to a row in a table. In this example, the arguments of `OrderStore\fields\bind` determine the order of the columns. The statement handle `stmt` is followed by `id`, `sku` and `qty`. The SQL parameters must follow the same order.

In the build catalogue used by the [agent tools](agents.en.md#mcp), the `method` table holds method paths. The `signature` table holds parameter positions, names and types. Position 0 describes the result. In this signature the prepared statement occupies position 1, so the first field is at position 2.

A [catalogue query](../docs/com.mtk.map/http/orders/mapping.sql) checks the field list and constructs the insert statement shown above. To print it, run the SQLite client from the repository root after building with `BUILD_CATALOGUE=1`.

```sh
sqlite3 -readonly "$D/orders/build.sqlite" < docs/com.mtk.map/http/orders/mapping.sql
```

<a id="service"></a>
## Building from service.lmx

The [full LMX Commander package](index.html?lang=en#downloads) includes the microservice builder. Save the [order description](../docs/com.mtk.map/http/orders/service.lmx) as `service.lmx` in a new directory. From that directory run the builder using the path to your copy of Commander.

```sh
../LMX-Commander/mix service > generated.lm2
```

The builder writes the record definition, database queries and HTTP handlers to `generated.lm2` and the entry point to `program.lm2`. Generating source files requires no compiler. To [build the executable](#run), install the LMX toolchain and a C compiler.

Open the [service description](../docs/com.mtk.map/http/orders/service.lmx). The `model` section declares `id` as the key of an `Order`. Two routes connect the record to requests from the shop and warehouse.

```lmx
    route:
        method: "POST"
        path: "/orders"
        form: "Order"
        action: "insert"
    route:
        method: "GET"
        path: "/orders/{id}"
        action: "find"
```

The `insert` action reads a form and inserts a row. The `find` action looks up a record by key. The second route also determines the response to the first request. Substituting `A17` for `{id}` gives the handler the value of the `Location` header.

The [generator](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/service) reads the document with the LMX parser. It checks names, types, ranges and the key in the lookup route. If you change `{id}` to `{sku}` in the path but leave the key unchanged, the build stops before writing any source.

Open `src/modules/generated.lm2` in the build directory. The `Order` record, the insert statement, the `bind` arguments and the JSON fields all follow the order specified in `model`. The entry point is in `src/program.lm2`. The executable runs independently of the description and generator.

### A second service

Use the same command to build a [warehouse service](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/service/tests/stock.lmx). Run these commands from the repository root, keeping `D` and `S` from the first build.

```sh
CC=gcc sh "$S/build.sh" "$D/tool/lmx" "$S/tests/stock.lmx" "$D/stock"
sh "$S/tests/stock.sh" "$D/stock"
```

The key is now the batch number `lot`, the second field after `units`. For batch `B7`, a `POST /stock/add` request returns the path `/depot/lookup/B7`. A batch can have zero units and the aisle number must be between 2 and 9. The [test](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/service/tests/stock.sh) creates a batch and reads it back at that address.

A description defines a single table with 1 to 16 fields and one string key. The warehouse keeps its records in `stock.db`. The shop keeps its orders in `orders.sqlite`.

<a id="drivers"></a>
## Choosing a database

Already keeping orders in PostgreSQL? Leave them there. Customers and the warehouse can keep using the same addresses, `/orders` and `/orders/A17`.

The full LMX kernel includes [database drivers and storage libraries](operators/db.en.md). A single application can use several at once. A bookshop might look up a book in MongoDB, check stock in Redis and record the order in PostgreSQL.

| Task | Included in the full LMX kernel |
|---|---|
| Keep all orders in a single file without a database server | [SQLite](operators/db-sql.en.md) and the [`db.sqlite` package](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2) |
| Check the number of books in a MySQL order | [`db.mysql` and Trilogy](operators/db-mysql.en.md#example) |
| Keep orders in a shared PostgreSQL database | [`db.postgresql` and libpq](operators/db-postgresql.en.md) |
| Store product records with different sets of fields in MongoDB | [`db.mongodb`, libmongoc and libbson](operators/db-mongodb.en.md) |
| Cache stock levels by product code | [hiredis](operators/db-redis.en.md), a Redis client |
| Find similar products by comparing feature vectors | [sqlite-vec](operators/db-sql-vector.en.md), a SQLite extension |
| Record warehouse sensor readings in flash memory | [FlashDB](operators/db-flash.en.md) |
| Look up keys in a DBM file or a Memcached cache | [APR-util](operators/db.en.md#purpose-read) |

The [service generator](#service) in this example accepts only `driver: "sqlite"` in its `local` profile. To use PostgreSQL, change the methods that open the database, store an order and read it back. The HTTP handlers can stay as they are.

<a id="shared"></a>
## A shared dispatch note

To extend the example, give the order service and the warehouse a shared dispatch note in a [Mix document](operators/basic.en.md#wwm-api). The service adds a line with the order number. The warehouse records how many books it shipped. In the [collaborative editing example](../docs/com.mtk.map/http/shared/README.md) each participant has a cursor. Once the document is open, an edit needs only the cursor, base revision and change. A participant can request the current full address for navigation.

What if the network goes down while the shop is placing an order? Store the order and an instruction to add a line to the dispatch note in one [transaction](operators/db-sql--transactions.en.md). After commit, a separate worker sends the edit to the document owner over `/wwm`. If the reply is lost, the worker reads the current revision and looks for a line with the same order number. A revision conflict triggers another read. The warehouse and shop can thus maintain their own databases and edit a single shared document.

[The LMX language](language.en.md) · [Commander keyboard reference](commander-service.en.md) · [All project documents](index.en.md#project-documents)
