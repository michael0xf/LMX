# Database navigator

A customer ordered two books. How many did the warehouse ship? Open the MySQL orders table on the left and the MongoDB collection of shipments on the right. Copy the order number from the left panel into a filter on the right. Now you can compare the two records side by side.

[Connections](#connections) · [Orders and shipments](#order) · [Tables and documents](#records) · [Filters](#filter) · [Agent](#agent)

<a id="connections"></a>
## Connections

Press **Alt+Y** in the [LMX Commander](commander.en.md#tools) panel where you want the database to appear. Choose **Applications → Databases**. Give the new connection a name and choose a [driver](operators/db-client.en.md), the software the navigator uses to communicate with the database. Commander includes the drivers.

| Database | What to select |
| --- | --- |
| SQLite | An existing file, then a table or view |
| [PostgreSQL](operators/db-postgresql.en.md) | A database, a schema and a table or view |
| [MySQL](operators/db-mysql.en.md) | A database and a table or view |
| [MongoDB](operators/db-mongodb.en.md) | A database, a collection and a document |

For a server connection, enter the address, port, username and connection security settings. If you cannot list the databases, enter the database name directly in the profile. In MongoDB the database that holds the user account may differ from the one you want to browse.

To inspect the [sample order service](microservice.en.md#restart), open `orders.sqlite` in SQLite. If you mistype the path, the navigator reports the missing file and leaves the directory unchanged.

<a id="order"></a>
## Orders and shipments

Suppose order A17 occupies one row in MySQL, and each shipment has its own document in a MongoDB collection.

1. Move the cursor to the cell containing A17 and choose **Copy value**. This copies the complete number even if the column is too narrow to display it.
2. Press **Tab** and open the shipments collection. Choose **Filter**, select the field `order.number`, choose equality and paste the number.
3. Press **Enter** on a document. Open the `items` array and its first element. The field `items[0].quantity` gives the quantity on the first line. If the order went out in several shipments, inspect the other documents bearing the same order number.

Press **F3** to give a long delivery note the entire window. Press **F3** again. Order A17 is still open in the opposite panel. **Ctrl+U** exchanges the two sides.

<a id="records"></a>
## Tables and documents

Use the arrow keys to move between cells. **Enter** shows the value together with the field name, type and length. The navigator distinguishes zero, an empty string and a missing SQL value (`NULL`).

Documents in a MongoDB collection can have different fields. If only the second document has a `discount` field, the field appears when you open that document. A field with the value `null` is present in the document.

**Backspace** returns to the previous level. **Ctrl+R** reads the data again with the current filter.

<a id="filter"></a>
## Two views of one database

Open the same connection twice. Select March orders on the left and April orders on the right. Sort both lists by customer. Choose the same column again to reverse the order. The filter and sort apply to the entire result even though the navigator reads the rows in batches.

You can cancel a slow operation in one panel and keep working in the other. The navigator opens databases for reading. Removing a connection from the list deletes only its settings.

<a id="agent"></a>
## Comparing two fields

Select the quantity of books in the order and choose **Compare**. Switch panels and mark the quantity in the shipment the same way. Press **Alt+A**. The [chat](chat.en.md) identifies both sources. You can compare field types without sending their contents. To compare the numbers themselves, allow both values to accompany your question.

If you prefer to match the documents by order number, ask the agent to prepare a filter on `order.number`. Check the field, type and number before applying the filter. Press **Esc** in chat to see the orders table again.
