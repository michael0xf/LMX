# Building a microservice

An order service accepts orders from a shop and lets a warehouse look them up by number. The shop needs an address to send orders to. The warehouse needs a link to each order. Both applications use the same [HTTP interface](reading/http.en.md#reading-content). The order service stores the data.

The [order description](../docs/com.mtk.map/http/orders/service.lmx) specifies the fields, validation rules, HTTP routes and storage settings. The [service package](#service) turns this description into an [LMX application](../docs/com.mtk.map/http/orders/orders.lm2) with an embedded HTTP server and a SQLite database.

<a id="run"></a>
## The first order

On Linux, [build the LMX tool from the seed](../docs/com.mtk.map/validation/native/README.md#получение-tool-из-seed). Run these commands in the same shell from the repository root. The variable `D` holds the path to the working directory you created when building the tool.

```sh
A=docs/com.mtk.map/http/orders
S=lmx-dev/libraries/service
CC=gcc BUILD_CATALOGUE=1 sh "$S/build.sh" "$D/tool/lmx" "$A/service.lmx" "$D/orders"
sh "$A/check.sh" "$D/orders"
cd "$D/orders"
./product/lmx
```

The [test](../docs/com.mtk.map/http/orders/check.sh) creates orders in a temporary database and reads them back after a restart. When launched manually, the program opens `orders.sqlite` in its working directory and prints the port number it obtained. Open another terminal and replace `PORT` with that number.

```sh
base=http://127.0.0.1:PORT
curl -i "$base/health"
curl -i -d 'id=A17&sku=BOOK&qty=2' "$base/orders"
curl -i "$base/orders/A17"
```

The service checks that it can read the table, then replies `200 OK` to the first request. In the second request the shop orders two books. The `201 Created` response includes a `Location` header with the path `/orders/A17`. The warehouse uses that path to retrieve the same order with status `200 OK`.

```json
{"id":"A17","sku":"BOOK","qty":2}
```

Suppose the shop times out while waiting for a reply and submits the order again. It already knows the order number because it supplied it. A second submission with that number returns `409 Conflict`. The shop can retrieve the order and compare it with the original request. If the product or quantity differs, someone needs to investigate how two orders received the same number.

| Request | Reasons for rejection |
|---|---|
| `POST /orders` | `415` for an unsupported media type, `400` for invalid fields, `409` for a duplicate number |
| `GET /orders/{id}` | `400` for an invalid number, `404` for an unknown order |
| `GET /health` | `503` if the service cannot read the orders table |

Run `curl -i -X POST "$base/finish"` to stop the local example. Start `./product/lmx` again and substitute the new port. The order is still available at the same path.

<a id="request"></a>
## Handling a request

The [entry point](../docs/com.mtk.map/http/orders/program.lm2) consists of one call to `OrderApp.start\run()`. The method opens the database, creates the table on first use and passes a handler and the connection to the [server](../docs/com.mtk.map/http/app/README.md).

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

The file `build.sqlite` describes the program. The file `orders.sqlite` holds the orders. You can regenerate the first file from the source code. Preserve the second when you upgrade the application.

<a id="service"></a>
## Building from service.lmx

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

Use the same command to build a [warehouse service](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/service/tests/stock.lmx). Return to the repository root, keeping `D` and `S` from the first build.

```sh
CC=gcc sh "$S/build.sh" "$D/tool/lmx" "$S/tests/stock.lmx" "$D/stock"
sh "$S/tests/stock.sh" "$D/stock"
```

The key is now the batch number `lot`, the second field after `units`. For batch `B7`, a `POST /stock/add` request returns the path `/depot/lookup/B7`. A batch can have zero units and the aisle number must be between 2 and 9. The [test](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/service/tests/stock.sh) creates a batch and reads it back at that address.

The `local` profile listens on `127.0.0.1` and uses the [SQLite driver](operators/db-sql--connection.en.md). A description defines a single table with 1 to 16 fields and one string key. The service creates a missing table. If you change the structure of an existing table, migrate the data before starting the new version.

<a id="shared"></a>
## A shared dispatch note

The order service and the warehouse can maintain a dispatch note in a [Mix document](operators/basic.en.md#wwm-api). The service adds a line with the order number. The warehouse records how many books it shipped. In the [collaborative editing example](../docs/com.mtk.map/http/shared/README.md) each participant has a cursor. Once the document is open, an edit needs only the cursor, base revision and change. A participant can request the current full address for navigation.

What if the network goes down while the shop is placing an order? Store the order and an instruction to add a line to the dispatch note in one [transaction](operators/db-sql--transactions.en.md). After commit, a separate worker sends the edit to the document owner over `/wwm`. If the reply is lost, the worker reads the current revision and looks for a line with the same order number. A revision conflict triggers another read. The warehouse and shop can thus maintain their own databases and edit a single shared document.

To inspect dependencies between handlers, use the [API for agents](agents.en.md). It has its own endpoint, `/mcp`, and its own permissions. An agent can, for example, read method signatures without gaining access to customer orders.

[The LMX language](language.en.md) · [Commander keyboard reference](commander-service.en.md) · [All project documents](index.en.md#project-documents)
