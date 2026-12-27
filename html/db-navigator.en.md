# Database navigator

A customer ordered two books. How many did the warehouse ship? Open the MySQL orders table on the left and the MongoDB collection of shipments on the right. Copy the order number from the left panel into a filter on the right. Now you can compare the two records side by side.

[Connections](#connections) · [Run a query](#query) · [Rows and cells](#records) · [Orders and shipments](#order) · [Filters](#filter) · [Agent](#agent)

<a id="connections"></a>
## Connections

In [LMX Commander](commander.en.md#tools), press **Alt+Y** and choose **Databases**. If the cursor was on a SQLite file, press **Enter** on the SQLite row. For a different file or a server, press **F2** and enter its path or address. The full Commander package includes the [drivers](operators/db-client.en.md).

| Database | What to select |
| --- | --- |
| SQLite | An existing file, then a table or view |
| [PostgreSQL](operators/db-postgresql.en.md) | A database, a schema and a table or view |
| [MySQL](operators/db-mysql.en.md) | A database and a table or view |
| [MongoDB](operators/db-mongodb.en.md) | A database, a collection and a document |

If you are following the [order service example](microservice.en.md#restart), open `orders.sqlite`. If the path is wrong, Commander reports the problem without creating an empty database.

Both panels share one list of connections. **Insert** adds a name and address, **F4** edits them and **F8** removes the entry. The database file stays intact. Commander keeps the list in memory until you quit. It hides the server address as you type.

| Server | Example address |
| --- | --- |
| PostgreSQL | `postgresql://user@db.example/orders?sslrootcert=/path/ca.pem` |
| MySQL | `mysql://user@db.example/orders?ssl-ca=/path/ca.pem` |
| MongoDB | `mongodb://user@db.example/orders?authSource=admin&tls=true` |

You can replace `user` with `user:password`. Percent-encode special characters in the password. For example, write `@` as `%40`. In the last example, the server checks the account in `admin` and opens the collections in `orders`.

<a id="query"></a>
## Run a query

Open a database and press **F9**. The standard text editor opens on the other side. Type a query and press **F9** again. For example, this SQLite query lists the tables in the open file.

```sql
SELECT name FROM sqlite_schema
WHERE type = 'table'
ORDER BY name
```

The result appears in the database panel. The text stays in the editor so you can revise it and run it again. **Tab** switches panels. Press **Backspace** in the result panel to return to the previous table.

You can also start with a file. With the navigator installed, **F9 Run query** is available in the standard editor for any filename. If the opposite panel has no connection, **F9** opens the connection list. Choose a database, press **Tab** to return to the editor, then press **F9** to run the query. In the [IDE](ide.en.md) the same key runs the program.

Commander sends the entire text, including unsaved edits. Run one SQL statement or one MongoDB command in JSON at a time. Simple SQLite `SELECT` and `VALUES` queries run immediately with writes disabled. Other SQLite commands and all server commands require confirmation. Check the database in the opposite panel. Press **Y** to send or **N** or **Esc** to cancel.

The result panel shows the first 64 rows. Refine the query to see other rows. Refreshing the panel never repeats a command. If you stop waiting for a write to complete, check its outcome before trying again.

<a id="records"></a>
## Rows and cells

To copy rows, open a table in each panel. Suppose the table on the left has `id` and `name`, while the one on the right has `name`, `id` and `note`. Column order can differ. When inserting a new row, the database supplies the value for `note`. If the key `id` already exists, Commander asks whether to overwrite the row. If you agree, it updates `name` and keeps the existing `note`.

| Key | Action |
| --- | --- |
| Arrows, Enter | Move to a cell and expand its value. Esc returns to the table |
| Insert | Mark or unmark a row. You can mark several rows on the current page |
| F5 | Copy the marked rows to the opposite table. With no marks, copy the current row |
| F4 | Edit a cell. Ctrl+U clears the input, Ctrl+N toggles NULL and Enter shows the proposed change |
| F8 or Delete | Delete the marked rows or the current row |

The grid supports writes to SQLite tables. Column names must match exactly. An overwrite requires exactly one row with the same complete primary key. Edits and deletions require the original row and key. Key and binary cells are read-only. A type conversion, constraint violation or change to the reviewed data cancels the whole operation. Press **Y** to confirm or **N** or **Esc** to leave the data intact.

<a id="order"></a>
## Orders and shipments

1. Move to order number A17 in the MySQL table. Press **Ctrl+C** to copy the whole value.
2. Press **Tab** and open the MongoDB shipments collection. Move to `order.number`, then press **Ctrl+F**, **Ctrl+V** and **Enter**.
3. Find `items[0].quantity` to see the quantity for the first item. **Enter** expands the cell. **F3** expands the panel to the whole window. Press **F3** again to see both panels.

Documents in a collection can have different fields. The marker `<absent>` means the document has no such field. An empty string, zero and `NULL` each have a distinct display.

<a id="filter"></a>
## Two views of one database

Open the same connection twice. On the left, move to the quantity column, press **Ctrl+F**, enter `>=10` and press **Enter**. The left panel now shows only large orders. On the right you can keep all the orders or apply a different filter. Available comparisons include equality, `>=`, `<=` and a `NULL` check. To find the literal text NULL, enter `=NULL`.

**Ctrl+L** clears the filter. **Ctrl+S** sorts by the current field. Press it again to reverse the order. **Ctrl+R** refreshes the table, **Backspace** goes up one level and **Ctrl+U** swaps the panels. During a slow read, switch to the other panel or press **Esc** to stop waiting.

<a id="agent"></a>
## Comparing two fields

In [chat](chat.en.md), you can ask an agent to suggest a filter for `order.number`. The field name and type are enough. Keep the connection address, password and customer data private.
