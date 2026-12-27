# MongoDB · db.mongodb

[Database clients](db-client.en.md) · [Document databases](db-document.en.md) · [Package source](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L203)

A book may have one author or a list of authors. A multi-volume work may even have a table of contents for each volume. How do you read a record like this in one row? The `db.mongodb` client returns the entire document in a column called `document`. Nested fields and arrays stay in place.

**libmongoc** communicates with MongoDB. **libbson** handles BSON, the binary representation MongoDB uses for documents. LMX receives the document as canonical **Extended JSON**. This format preserves distinctions between types that share the same representation in ordinary JSON.

<a id="open"></a>
## Open a client

**[`db.mongodb\server\open(uri)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L213) → `@`** takes a nonempty string `const: uri :@char` with the address and [connection options](db-document--connection.en.md). A local server might have the address `mongodb://localhost:27017/`. The `authSource` option specifies the authentication database. Select the database containing the collection when you run the search.

To connect over TLS, add `tls=true` to the URI. The `tlsCAFile` option specifies a file of trusted certificates. One example is `mongodb://db.example.org:27017/?tls=true&tlsCAFile=/etc/shop/ca.pem`.

Check that `open` returned a nonzero pointer. A successful `db.client\state\ready(handle)` means the client was created. The driver connects on demand. An unreachable server may cause an error on the first read.

**[`db.mongodb\info\version()`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L208) → `@char`** returns the version of libmongoc without contacting a server.

<a id="find"></a>
## Find documents in a collection

**[`db.mongodb\documents\find(handle database collection filter limit)`](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/db/db.lm2#L222) → `int`**

| Argument | Declaration | Purpose |
| --- | --- | --- |
| `handle` | `handle :@` | The client returned by `db.mongodb\server\open`. |
| `database` | `const: database :@char` | Nonempty database name, such as `shop`. |
| `collection` | `const: collection :@char` | Nonempty collection name, such as `books`. |
| `filter` | `const: filter :@char` | A search condition expressed as an Extended JSON document. Use `{"sku":"B42"}` to look up a book by code or `{}` to match every document. |
| `limit` | `limit :int` | Maximum number of documents, from 1 through 10,000. |

A return value of 0 means a cursor was created to read documents in sequence. On failure `find` returns −1. Iterating through the result counts the returned documents, up to `limit`. This method does not specify a sort order.

<a id="example"></a>
## A book record

This method looks up one record with the code `B42`. Inside the LMX string, `\"` represents a quotation mark in the filter.

```lm2
Books:
    import: @layout
    import: @db.mongodb
    import: @db.client
    server:
        const: uri :@char
        return: @char
        first:
            handle :@ db.mongodb\server\open(uri)
            if: handle = 0
                return: 0
            item :@char 0
            if: db.client\state\ready(handle) = 1
                filter :@char "{\"sku\":\"B42\"}"
                if: db.mongodb\documents\find(handle "shop" "books" filter 1) = 0
                    if: db.client\state\next(handle) = 1
                        item := db.client\value\text(handle 0)
            db.client\release\close(handle)
            return: item
```

On success the method returns a copy of the document. For example, a BSON Int32 field named `pages` with the value 320 appears as `"pages":{"$numberInt":"320"}`. A field can have a `null` value within the document. For the document itself `db.client\column\isNull(handle 0)` returns 0.

The example returns a null pointer both for a missing book and for an error. To distinguish the two cases, keep the return code from `db.client\state\next(handle)`. A 0 means there are no more documents. On −1 read `db.client\message\error(handle)` before closing the client. On 1 you can read the document and [continue iterating](db-client.en.md#example).

<a id="native"></a>
## BSON and cursor operations

| Task | libmongoc and libbson functions |
| --- | --- |
| Set up a client | [`mongoc_uri_new_with_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_e33c45ffe6c1d02d) parses the address. [`mongoc_client_new_from_uri_with_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_81855399b14df7b7) creates a client from the parsed URI. |
| Select a collection | [`mongoc_client_get_collection`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_b475af40113d07e6) takes database and collection names. [`bson_new_from_json`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_c49ec1d0553b01ab) converts the filter into a `bson_t` document. |
| Run a search | [`mongoc_collection_find_with_opts`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_bdd1c714b8d57024) takes a filter and a separate options document, including the maximum number of documents. |
| Read the result | [`mongoc_cursor_next`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_a57a185d111ebbbc) reads the next document. [`mongoc_cursor_error`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_509a5949dbd3451c) distinguishes failure from the end of the result. [`bson_as_canonical_extended_json`](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md#method-capi_25d289b90608df01) preserves the field types when writing JSON. |

Closing the LMX client releases the cursor and its data. For writes, sorting, indexes and access to individual fields, see [collection methods](db-document--collections.en.md), [BSON operations](document-bson.en.md) and the [full MongoDB C Driver reference](../../docs/core_catalog/bindings/help/databases_mongo_c_driver.md).
