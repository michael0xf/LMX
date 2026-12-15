<a id="reading-navigation-top"></a>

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

<a id="reading-content"></a>

# How vector representations help find similar words and objects

An embedding represents an object as a numerical vector. Words, sentences or images receive coordinates in which a chosen similarity measure can help retrieve related objects.

## Neighbourhoods depend on training

A model learns to map objects into a feature space. Training data and objectives determine what proximity means. Texts may be close because of topic, wording or other features. Individual coordinates generally are not ready-made human concepts. A two-dimensional diagram explains the idea but greatly simplifies the actual space.

<a id="reading-connection-neural-networks"></a>

[Neural networks](../read.html?doc=html/reading/neural-networks.en.md&lang=en#reading-content) can learn an embedding whose proximity reflects a chosen task.

<a id="reading-connection-vectors-transforms"></a>

Embedding coordinates form a [vector](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en#reading-content), but distance meaning depends on training and the chosen metric.

![An illustrative similarity space](images/embeddings-1.en.svg)

Point groups illustrate proximity; this is a teaching projection, not measured embeddings from a specific model.

<a id="reading-quote-1"></a>

Neighbourhoods are learned representations of linguistic relationships rather than a guarantee of truth.

> words that are closer in the vector space

[Source: Word embedding](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## Search requires compatible representations

Queries and documents need compatible embeddings. A distance or similarity measure then ranks candidates. Normalization and metric choice affect ordering; equal dimensionality does not make different models interchangeable. A vector database stores representations and supports neighbour search, while metadata connects each result to its original document.

![From a query to documents](images/embeddings-2.en.svg)

Search results lead back to original documents that can be read and checked.

<a id="reading-quote-2"></a>

Different modelling approaches can produce embeddings, so their coordinates depend on how they were constructed.

> explicit representation in terms of the context in which words appear

[Source: Word embedding](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text).


## A similar document still needs reading

Nearest-neighbour search returns similarity under a metric, not automatic truth or satisfaction of every requirement. Attribute filters and further inspection of retrieved text are useful. Model changes usually require consistent re-embedding. Evaluate real queries and useful expected documents instead of judging quality from attractive clusters in a plot.

<a id="reading-sources"></a>

## Sources, translations and rights

<a id="reading-source-1"></a>

1. **Word embedding** — [cited passage](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text), [contributors and revision history](https://en.wikipedia.org/wiki/Word_embedding?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Block quotations reproduce the indicated short excerpt; the surrounding explanation is newly written.

<a id="reading-source-2"></a>

2. **Word embedding** — [cited passage](https://en.wikipedia.org/w/index.php?title=Word_embedding&oldid=1391467987#mw-content-text), [contributors and revision history](https://en.wikipedia.org/wiki/Word_embedding?action=history). Wikipedia contributors; [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Block quotations reproduce the indicated short excerpt; the surrounding explanation is newly written.

The new explanations, translations and SVG illustrations on this page were created for LMX and are available under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). When redistributing, credit this page and the listed sources, link the licence, and identify your changes. All diagrams are original; no third-party images were copied.

<details>
<summary>All related material retained from the reference (9)</summary>

External manuals, DevDocs entries, source files and repositories retain their own licences. DevDocs combines documentation from different projects: consult the corresponding upstream terms. Listing a resource here does not relicense its documentation or code.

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
