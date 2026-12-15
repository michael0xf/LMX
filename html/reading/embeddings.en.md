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

**Back to Reading for the Curious:** [Measurements, space and learning / Machine learning](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-learning) · [How tensors, layers and learning turn examples into neural-network answers](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-connection-embeddings) · [How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-connection-embeddings)

<a id="reading-content"></a>

# How vector representations help find similar words and objects

An embedding represents an object as a numerical vector. Words, sentences or images receive coordinates in which a chosen similarity measure can help retrieve related objects.

## Neighbourhoods depend on training

A model learns to map objects into a feature space, the numerical coordinate system in which their representations are compared. Training data and objectives determine what proximity means. Texts may be close because of topic, wording or other features. Individual coordinates generally are not ready-made human concepts. A two-dimensional diagram explains the idea but greatly simplifies the actual space.

<a id="reading-connection-neural-networks"></a>

[Neural networks](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-content) can learn an embedding whose proximity reflects a chosen task.

<a id="reading-connection-vectors-transforms"></a>

Embedding coordinates form a [vector](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content), but distance meaning depends on training and the chosen metric.

<a id="reading-figure-1"></a>

![An illustrative similarity space](images/embeddings-1.en.svg)

Point groups illustrate proximity; this is a teaching projection, not measured embeddings from a specific model.

<a id="reading-quote-1"></a>

Neighbourhoods are learned representations of linguistic relationships rather than a guarantee of truth.

> words that are closer in the vector space

[words that are closer in the vector space…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## Search requires compatible representations

Queries and documents need compatible embeddings. A distance or similarity measure then ranks candidates. Normalization puts vectors on a chosen scale, often unit length. This and the metric, the rule for measuring distance, affect ordering; equal dimensionality does not make different models interchangeable. A vector database stores representations and supports neighbour search, while metadata connects each result to its original document.

<a id="reading-figure-2"></a>

![From a query to documents](images/embeddings-2.en.svg)

Search results lead back to original documents that can be read and checked.

<a id="reading-quote-2"></a>

Different modelling approaches can produce embeddings, so their coordinates depend on how they were constructed.

> explicit representation in terms of the context in which words appear

[explicit representation in terms of the context in…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## A similar document still needs reading

Nearest-neighbour search returns similarity under a metric, not automatic truth or satisfaction of every requirement. Attribute filters and further inspection of retrieved text are useful. Model changes usually require consistent re-embedding. Evaluate real queries and useful expected documents instead of judging quality from attractive clusters in a plot.

<a id="reading-figure-3"></a>

![The nearest document can fail a requirement](images/embeddings-3.en.svg)

Illustrative candidate A has a higher similarity score but belongs to 2020 and fails the query requirement. Candidate B passes the 2026 filter, but its original text still needs to be read and checked.

<a id="reading-example-embeddings-lmx-1"></a>

### Average and normalize two tokens

table contains vectors (3,0),(0,3); ids=[0,1], dimension=2.

```lmx
out :[2]float
Standard\assert(ml\embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = StaticEmbeddingsNative\okay())
Standard\assert(math\fabsf(out[0] - 0.7071067811865475) < 1e-6)
Standard\assert(math\fabsf(out[1] - out[0]) < 1e-6)
Standard\assert(math\fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
```

The output (1/√2,1/√2) has length one.

Example and operations: [more\_science\_mean\_token\_vector.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=en#line-16) · [ml\\embedding\\lmx\_static\_embeddings\_encode\_ids](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-244) · [math\\fabsf](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-36891).

<a id="reading-figure-4"></a>

![Average and normalize two tokens](images/embeddings-4.en.svg)

The output (1/√2,1/√2) has length one.

## Mean pooling can be checked by hand

Token vectors (3, 0) and (0, 3) have mean (1.5, 1.5). Normalization, scaling to length one, produces (1/√2, 1/√2). This mean pooling averages several vectors and discards token order: reordering them leaves the result unchanged. That is a limitation of this encoder, not a property of every embedding method.

<a id="reading-quote-3"></a>

> Calculates the cosine distance between vectors a and b.

[Calculates the cosine distance between vectors a and…](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).


<a id="reading-example-embeddings-lmx-2"></a>

### Distance inside SQLite

database and query are declared; sqlite-vec is initialized for this database.

```lmx
Standard\assert(db\sql\open(":memory:", @database) = SqliteNative\SQLITE_OK())
Standard\assert(db\sql\vector\sqlite3_vec_init(database, 0, 0) = SqliteNative\SQLITE_OK())
Standard\assert(db\sql\prepare_v2(database, "SELECT vec_distance_L2('[1,2]', '[4,6]')", -1, @query, 0) = SqliteNative\SQLITE_OK())
Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_ROW() && db\sql\column_double(query, 0) = 5.0)
Standard\assert(db\sql\step(query) = SqliteNative\SQLITE_DONE())
Standard\assert(db\sql\finalize(query) = SqliteNative\SQLITE_OK() && db\sql\close(database) = SqliteNative\SQLITE_OK())
```

The L2 distance between (1,2) and (4,6) is five.

Example and operations: [more\_data\_sqlite\_vec\_distance.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_sqlite_vec_distance.lm3&lang=en#line-10) · [db\\sql\\open](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-24497) · [db\\sql\\vector\\sqlite3\_vec\_init](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-31117) · [db\\sql\\prepare\_v2](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-25593) · [db\\sql\\step](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-28921) · [db\\sql\\column\_double](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-27460) · [db\\sql\\finalize](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-29011) · [db\\sql\\close](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fdb.lm2&lang=en#line-28372).

<a id="reading-figure-5"></a>

![Distance inside SQLite](images/embeddings-5.en.svg)

The L2 distance between (1,2) and (4,6) is five.

## Distance and search need compatible conventions

The L2 distance between (1, 2) and (4, 6) is 5. Cosine distance compares directions and treats vector magnitude differently. In a vector database, a store supporting vector search, query and document vectors need a compatible model and dimension. Metadata filters constrain ordinary fields alongside similarity: a semantically nearby document may have the wrong date, language or source.

<a id="reading-example-embeddings-lmx-3"></a>

### Length and direction separately

start=(1,2,3), target=(4,6,3); output vectors are declared.

```lmx
math\linear\linmath\vec3_sub(difference target start)
distance :float math\linear\vec3_len(difference)
Standard\assert(distance > 0.0)
math\linear\linmath\vec3_norm(direction difference)
math\linear\linmath\vec3_scale(step direction 2.0)
```

This geometrically illustrates normalization without a language-embedding model.

Example and operations: [linmath-unit-direction.lm3](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=en#line-13) · [math\\linear\\linmath\\vec3\_sub](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-25681) · [math\\linear\\vec3\_len](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-33735) · [math\\linear\\linmath\\vec3\_norm](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-26166) · [math\\linear\\linmath\\vec3\_scale](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20642).

<a id="reading-figure-6"></a>

![Length and direction separately](images/embeddings-6.en.svg)

This geometrically illustrates normalization without a language-embedding model.

<a id="reading-navigation-bottom"></a>

**Back to Reading for the Curious:** [Measurements, space and learning / Machine learning](../read.html?doc=html/reading/index.en.md&lang=en#reading-science-learning) · [How tensors, layers and learning turn examples into neural-network answers](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-connection-embeddings) · [How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-connection-embeddings)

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

1. Word embedding — [words that are closer in the vector space…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

<a id="reading-source-2"></a>

2. Word embedding — [explicit representation in terms of the context in…](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).

<a id="reading-source-3"></a>

3. sqlite-vec: cosine distance — [Calculates the cosine distance between vectors a and…](https://alexgarcia.xyz/sqlite-vec/api-reference.html#vec-distance-cosine-a-b).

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

This page's text, translations and illustrations were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page, link the licence and identify your changes.
