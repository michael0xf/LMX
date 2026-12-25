<details>
<summary>Related materials (9)</summary>

- [C source: sqlite-vec.c:10149 (sqlite\_vec: sqlite3\_vec\_numpy\_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)
- [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: Database](https://en.wikipedia.org/wiki/Database)
- [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database)
- [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding)
- [Repository: sqlite\_vec](https://github.com/asg017/sqlite-vec)
- [Repository: sqlite\_vec: sqlite3\_vec\_numpy\_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)
- [Repository: static\_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

</details>

<a id="reading-navigation-top"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Machine learning](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-learning) · [How tensors, layers and learning turn examples into neural-network answers](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-connection-embeddings) · [How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-connection-embeddings) · [Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-connection-embeddings) · [How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en#reading-connection-embeddings) · [How spatial grids and trees find nearby objects](../read.html?doc=html/reading/spatial-index.en.md&lang=en#reading-connection-embeddings)

<a id="reading-content"></a>

# How vector representations help find similar words and objects

An embedding represents an object as a vector, an ordered collection of numbers. Words, sentences or images become points in a shared space where a chosen proximity measure helps find related objects. Interpreting the result requires knowing where the coordinates came from and what the distance measures.

## Proximity comes from a chosen task

A feature space is the numerical coordinate space in which representations are compared. A model may learn to bring words with similar contexts, their surrounding text, or objects with shared properties closer together. Language modelling predicts text elements; feature learning learns the representations themselves from data.

Proximity can therefore reflect topic, wording or another training pattern. An individual coordinate usually has no ready-made human label. The two-dimensional drawing illustrates neighbourhoods without capturing every property of the actual space.

<a id="reading-connection-neural-networks"></a>

A [neural network is a computation network with adjustable parameters](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-content) that can learn this mapping. Its data and loss, the error objective, determine what neighbourhoods mean.

<a id="reading-connection-vectors-transforms"></a>

The geometry of [vectors, ordered coordinates](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content), explains an embedding’s length and direction. The subject-specific meaning of distance comes from learning, not the numbers alone.

<a id="reading-figure-1"></a>

![An illustrative similarity space](images/embeddings-1.en.svg)

Point groups illustrate proximity; this is a teaching projection, not measured embeddings from a specific model.

<a id="reading-quote-1"></a>

[When word similarity is measured](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text) by distance between vectors, the closest points represent the words the model considers most alike. The choice of distance measure affects the result.

Suppose three words correspond to points A(1, 1), B(1, 3) and C(4, 1). The [straight-line distances](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content) from A to B and from A to C are 2 and 3 respectively. Of these two candidates, B is closer.


## Turning text into coordinates

A token is a unit of text, such as a word or word piece; a vocabulary assigns it an integer ID. An embedding table stores a vector for each ID. A dense vector explicitly stores every component; its dimension is the component count, shared by all rows of a table.

An encoder is a method for obtaining a representation of a whole object and may combine multiple token vectors. Search queries and documents require compatible encoders. Two independently trained models having equal dimensions does not make their coordinates compatible.

<a id="reading-connection-unicode-text"></a>

An encoder chooses token boundaries, which need not coincide with [Unicode graphemes, visible text units](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-content), or bytes. A token ID is therefore not a character position in a string.

<a id="reading-figure-2"></a>

![From a query to documents](images/embeddings-2.en.svg)

Search results lead back to original documents that can be read and checked.

<a id="reading-quote-3"></a>

[A word’s vocabulary index selects](https://keras.io/api/layers/core_layers/embedding/#embedding-class) a row in a table. If each row holds 64 numbers, looking up five words yields five vectors with 64 components each.


## Averaging while noticing what is lost

Mean pooling averages vectors coordinate by coordinate. For (3, 0) and (0, 3), the mean is (1.5, 1.5). Normalization here changes its length to one while preserving direction, giving (1/√2, 1/√2). A zero vector needs a separate convention for this operation.

Swapping the two tokens leaves their average unchanged. That is a limitation of this encoder. Similarly, nearest-neighbour search finds nearby representations without checking textual truth. Metadata filters select ordinary properties such as dates, as the illustration shows.

<a id="reading-connection-spatial-index"></a>

A [spatial index selects candidates by region](../read.html?doc=html/reading/spatial-index.en.md&lang=en#reading-content) with a similar division of work: fast selection followed by checking. In text retrieval, that checking includes reading the source document.

<a id="reading-figure-3"></a>

![The nearest document can fail a requirement](images/embeddings-3.en.svg)

Illustrative candidate A has a higher similarity score but belongs to 2020 and fails the query requirement. Candidate B passes the 2026 filter, but its original text still needs to be read and checked.

<a id="reading-example-embeddings-lmx-1"></a>

### Average and normalize two tokens

table contains vectors (3, 0) and (0, 3); ids=[0, 1] selects both. Dimension is two, with averaging and normalization enabled.

```lmx
out :[2]float
Standard\assert(ml.embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = StaticEmbeddingsNative.okay())
Standard\assert(math.fabsf(out[0] - 0.7071067811865475) < 1e-6)
Standard\assert(math.fabsf(out[1] - out[0]) < 1e-6)
Standard\assert(math.fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
```

The two coordinates match and are close to 1/√2; the sum of their squares checks unit length.

Full example: [more\_science\_mean\_token\_vector.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=en#line-16).

<a id="reading-figure-4"></a>

![Average and normalize two tokens](images/embeddings-4.en.svg)

The output (1/√2,1/√2) has length one.

## Choosing which proximity to measure

L2 distance is the ordinary geometric length of the difference between vectors. Between (1, 2) and (4, 6), it is √(3²+4²) = 5. Cosine similarity compares directions through the cosine of their angle; cosine distance is commonly one minus that value. Changing a nonzero vector’s length then leaves its direction unchanged.

A vector database stores representations and supports neighbour searches. SQLite with the sqlite-vec extension can calculate a distance within a query. The measure and normalization form part of the search convention rather than replacing the model’s meaning.

<a id="reading-connection-sql"></a>

In [SQL, a language for querying tables](../read.html?doc=html/reading/sql.en.md&lang=en#reading-content), similarity can be combined with ordinary date or language conditions. The retrieved vector stays connected to its source-document record.

<a id="reading-quote-2"></a>

[The cosine distance between two](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b) nonzero vectors is one minus the cosine of the angle between them. Vectors pointing in the same direction have distance zero even if their lengths differ.


<a id="reading-example-embeddings-lmx-2"></a>

### Distance inside SQLite

An in-memory SQLite database is created and sqlite-vec is loaded into it. The query requests L2 distance for two specified vectors.

```lmx
Standard\assert(db.sql\open(":memory:", @database) = SqliteNative.SQLITE_OK())
Standard\assert(db.sql\vector\sqlite3_vec_init(database, 0, 0) = SqliteNative.SQLITE_OK())
Standard\assert(db.sql\prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, @query, 0) = SqliteNative.SQLITE_OK())
Standard\assert(db.sql\step(query) = SqliteNative.SQLITE_ROW() && db.sql\column_double(query, 0) = 5.0)
Standard\assert(db.sql\step(query) = SqliteNative.SQLITE_DONE())
Standard\assert(db.sql\finalize(query) = SqliteNative.SQLITE_OK() && db.sql\close(database) = SqliteNative.SQLITE_OK())
```

The result is five. After reading the row, the query’s completion is checked and the database is closed.

Full example: [more\_data\_sqlite\_vec\_distance.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=en#line-10).

<a id="reading-figure-5"></a>

![Distance inside SQLite](images/embeddings-5.en.svg)

The L2 distance between (1,2) and (4,6) is five.

## Returning from numbers to the retrieved object

The final example uses ordinary geometry to separate length and direction. The coordinate difference has length five; normalization changes its length to one, and multiplying by two gives a step in the same direction. No language model is needed for this illustration.

Search has a different next step: open the source document associated with a retrieved vector and check its relevance. When the model changes, representations must be recomputed consistently. Evaluate real questions and useful documents rather than attractive clusters in a picture.

<a id="reading-example-embeddings-lmx-3"></a>

### Length and direction separately

start=(1, 2, 3), target=(4, 6, 3). difference, direction and step are allocated for successive results.

```lmx
math.linear\linmath\vec3_sub(difference target start)
distance :float math.linear\vec3_len(difference)
Standard\assert(distance > 0.0)
math.linear\linmath\vec3_norm(direction difference)
math.linear\linmath\vec3_scale(step direction 2.0)
```

Subtract the coordinates to get `(3, 4, 0)`. The [vector](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content) has length 5. Divide by 5 and multiply by 2 to obtain a step of `(6/5, 8/5, 0)`. Check the length by squaring the components. Their sum is `(36 + 64) / 25 = 4`, giving length 2.

If start and target coincide, the difference has zero length. This is where the check before division matters.

Full example: [linmath-unit-direction.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=en#line-13).

<a id="reading-figure-6"></a>

![Length and direction separately](images/embeddings-6.en.svg)

This geometrically illustrates normalization without a language-embedding model.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Machine learning](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-learning) · [How tensors, layers and learning turn examples into neural-network answers](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-connection-embeddings) · [How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-connection-embeddings) · [Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en#reading-connection-embeddings) · [How tables, queries and transactions organise a reliable database](../read.html?doc=html/reading/sql.en.md&lang=en#reading-connection-embeddings) · [How spatial grids and trees find nearby objects](../read.html?doc=html/reading/spatial-index.en.md&lang=en#reading-connection-embeddings)

<details>
<summary>Back to the full reference (8)</summary>

**embeddings:static\_embeddings — method reference**

- [lmx\_embedding\_status\_string](../read.html?doc=docs/core_catalog/bindings/help/embeddings_static_embeddings.md&lang=en#method-capi_2d81a5a9e0f0d3cc)
- [lmx\_static\_embeddings\_encode\_ids](../read.html?doc=docs/core_catalog/bindings/help/embeddings_static_embeddings.md&lang=en#method-capi_1366d11eaa6d7b12)

**sqlite\_vec:sqlite\_vec — method reference**

- [sqlite3\_vec\_init](../read.html?doc=docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md&lang=en#method-capi_ed587c8c4b279f1f)
- [sqlite3\_vec\_numpy\_init](../read.html?doc=docs/core_catalog/bindings/help/sqlite_vec_sqlite_vec.md&lang=en#method-capi_5cbd69000ecd14bb)

**Vector search in SQL**

- [sqlite3\_vec\_init](../read.html?doc=html/operators/db-sql-vector.en.md&lang=en#reading-method-capi_ed587c8c4b279f1f)
- [sqlite3\_vec\_numpy\_init](../read.html?doc=html/operators/db-sql-vector.en.md&lang=en#reading-method-capi_5cbd69000ecd14bb)

**Embeddings**

- [lmx\_embedding\_status\_string](../read.html?doc=html/operators/ml-embedding.en.md&lang=en#reading-method-capi_2d81a5a9e0f0d3cc)
- [lmx\_static\_embeddings\_encode\_ids](../read.html?doc=html/operators/ml-embedding.en.md&lang=en#reading-method-capi_1366d11eaa6d7b12)

</details>

<a id="reading-sources"></a>

Sources, translations and rights

<a id="reading-source-1"></a>

1. [Word embedding](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

<a id="reading-source-2"></a>

2. [sqlite-vec: cosine distance](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).

<a id="reading-source-3"></a>

3. [Keras: Embedding layer](https://keras.io/api/layers/core_layers/embedding/#embedding-class).

<details>
<summary>Related materials (9)</summary>

- [C source: sqlite-vec.c:10149 (sqlite\_vec: sqlite3\_vec\_numpy\_init)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsqlite_vec_amalgamation%2Fsqlite-vec.c&lang=en#line-10149)
- [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer)
- [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math)
- [Wikipedia: Database](https://en.wikipedia.org/wiki/Database)
- [Wikipedia: Vector database](https://en.wikipedia.org/wiki/Vector_database)
- [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding)
- [Repository: sqlite\_vec](https://github.com/asg017/sqlite-vec)
- [Repository: sqlite\_vec: sqlite3\_vec\_numpy\_init](https://github.com/asg017/sqlite-vec/blob/e9f598abfa0c06b328d8fe5da9c3760cce74be10/sqlite-vec.c#L10149)
- [Repository: static\_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

</details>


Wikipedia contributors: [Word embedding — contributors and revision history](https://en.wikipedia.org/wiki/Word_embedding?action=history). [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

Alex Garcia: [sqlite-vec: cosine distance](https://alexgarcia.xyz/sqlite-vec/api-reference.html). [Source terms](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).

Keras contributors: [Keras: Embedding layer](https://keras.io/api/layers/core_layers/embedding/).

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
