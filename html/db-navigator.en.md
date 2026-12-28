# Database navigator

**The LMX two-pane database navigator** moves selected cells or entire rows from one database to another with a single press of **F6**. Open SQLite, MySQL, PostgreSQL or MongoDB in either pane. Commander matches columns by name.

A customer ordered two books. How many did the warehouse ship? Open the MySQL orders table on the left and the MongoDB collection of shipments on the right. Copy the order number from the left panel into a filter on the right. Now you can compare the two records side by side.

[Connections](#connections) · [Run a query](#query) · [Rows and cells](#records) · [Orders and shipments](#order) · [Filters](#filter) · [Agent](#agent)

[Download LMX Commander with the database navigator](verify-downloads.en.md#commander) · Linux x86-64 · Windows x64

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

Open orders on the left and stock on the right. There is one cursor. **Tab** switches panels and restores your last position. Only your explicit marks remain visible on the other panel. Its saved position has no effect on the write.

**F5** copies and **F6** moves. Both keys work on entire rows in the grid unless you mark individual source cells. To transfer just a value, use the arrow keys to reach its cell, press **Enter**, then **F5** or **F6**. Press **Esc** to return to the grid.

### Where the value goes

Prepare the destination panel first. Suppose the order stores the number of books in a column named `qty`.

| Your selection at the destination | What happens when you copy a `qty` cell |
| --- | --- |
| Open a cell with **Enter**, then press **Insert** | The value goes into that exact cell. You can mark several cells in any columns, such as `received` and `available` |
| Press **Insert** on rows in the grid | Only `qty` changes in each marked row. Names must match exactly, including case. A column named `Qty` does not qualify |
| Leave the destination unmarked | Commander tries to insert a new row supplying only `qty`. The database must supply the key and remaining fields. A missing required value or an existing key stops the insert |

**Enter** followed by **Insert** returns to the grid and places a star beside the value. Repeat the sequence to unmark that cell. To unmark a row, press **Insert** again in the grid. If you mark both rows and individual cells at the destination, Commander asks you to keep just one kind of mark.

Press **Tab** to return to orders. Open a cell with **Enter** and press **F5** or **F6** to send its value to all marked locations. To send several values from one column, mark the source rows with **Insert** first. The number of marked destinations must then match the number of values. The order is top to bottom and left to right within each row.

### Picking several fields from an order

Suppose you need the title and quantity of the first book and just the title of the second. On the orders panel, press **Enter**, then **Insert** on `item` and `qty` in the first row and on `item` in the second. Press **F5** directly in the grid. You can move the cursor after placing the last mark without changing the selection.

With no destination marks, Commander inserts two rows. The first supplies `item` and `qty`, the second only `item`. The database supplies omitted values. If you mark two existing destination rows, Commander matches the selected fields by exact name and pairs the rows from top to bottom. The second row keeps its previous quantity. You can also send fields from a single source row to several marked rows.

**Mark individual cells on only one side.** If both panels have individual cell marks, Commander stops before writing, even if the counts match. Unmark the cells on one side. To choose existing destination rows, press **Insert** directly in the grid. A panel cannot supply both row and cell marks in the same transfer.

**F6** moves the selected fields. It sets only those source cells to `NULL` and keeps the rows and their other values. The move is refused if a source column cannot accept `NULL`.

### Working with rows

In the grid, **Insert** marks rows on the current page. With no source marks, the row under the cursor is used. If you mark individual source cells, only those cells are transferred. Marks on the other panel do not change what **F5** and **F6** do in the grid. Columns match by name and may appear in a different order. If the entire primary key matches, Commander asks before overwriting the record. Additional fields at the destination keep their values. A row move with **F6** removes the source records after the destination write succeeds.

**F4** opens the cell editor. **Ctrl+U** clears the text, **Ctrl+N** toggles `NULL` and **Enter** previews the change.

If individual cells are marked on the active panel, **F8** or **Delete** asks to set them to `NULL`. The rows and all other fields stay intact. If any selected field cannot be cleared, the entire group stays unchanged.

With only rows marked, **F8** and **Delete** ask to remove those rows. With no marks in the grid, they act on the row under the cursor. If both rows and cells are marked on the active panel, Commander asks you to keep one kind of mark. Marks on the other panel have no effect on clearing or deletion.

Updates and deletions need an unambiguous record identity. Primary keys are protected from edits. **Y** confirms the operation. **N** or **Esc** cancels it.

### Checks before writing

Either panel can use SQLite, PostgreSQL, MySQL or MongoDB. When copying whole records, the confirmation shows any unambiguous mapping between `id` and `_id`. It also shows when an ObjectId will be sent to SQL as hexadecimal text. Commander rejects ambiguous or lossy writes and changes to records that have been modified since review.

Use ordinary tables on PostgreSQL 12 or later. MySQL requires InnoDB and a visible direct `TRIGGER` grant to verify the absence of triggers. Changing several MongoDB documents in one operation requires a replica set.

SQLite to SQLite moves use one transaction. When a server is involved, the destination and source commit separately. If the destination write succeeds but source cleanup is unconfirmed, check both sides before retrying, especially after a disconnect.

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
