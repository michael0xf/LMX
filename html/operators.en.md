# Language operators

[LMX Commander](read.html?doc=commander&lang=en) — a two-pane file manager that is itself an LMX document.

<a id="reading-index-link"></a>

[Reading for the Curious](read.html?doc=html/reading/index.en.md&lang=en) — concepts and mechanisms, with explanations, diagrams and source passages.

[Project documents LMX](index.html?lang=en)

Choose a task and open its group. The name above the table gives the path to its methods. For external libraries see the [call examples](#adapter-examples).

- **[Basic operators](operators/basic.en.md)** — assignment, declarations, control forms and links to specialized groups.
- **[The `mcp` package](operators/basic.en.md#mcp-api)** — text messages, tool calls, graph export and SQLite catalogues.
- **[The `wwm` package](operators/basic.en.md#wwm-api)** — navigate the Mix tree and edit a shared document using cursors.
- **[Types and implementations](operators/types.en.md)** — native C99 representations, library-backed types, conversions and implementation code.
- **[System operators](operators/sys.en.md)** — types, memory, names, compilation and serialization.

The basic forms define the structure of a program. The remaining sections group methods by the data they work with.

<a id="operator-paths"></a>
## From a string to a value

Suppose a program receives the string `{"count":0}`. We need to know whether the sender included `count`, even when its value is zero. Follow the steps in order.

1. [Parse the string](reading/json.en.md#reading-example-json-parse) and look up the result of the [parsing method](operators/document-json.en.md). [Check when to use a default](operators/sys.en.md#operator-read).
2. [Distinguish absence from zero](operators/maybe.en.md#operator-absence). If the input is malformed, keep the [reason for failure](operators/result.en.md#base-failures).
3. Decide where the result belongs. [Assignment](operators/basic.en.md#operator-swap) changes a selected place. To pass the result to another worker, use [messages](operators/message.en.md#base-message-operations).

![Parsing the string yields a count field containing 0.](figures/operators-counter.en.svg)

The field might contain the string `"7x"`. A [digit search](operators/pattern.en.md#operator-match) finds the 7. [Validating the field](operators/result.en.md#operator-error) locates the extra character. If you need to divide by the count, [check for zero](operators/basic.en.md#operator-guard) first.

## Contents

- [Structures, calls and data processing](#theme-core)
- [Mathematics, numbers and computation](#theme-math)
- [Formats, databases and storage](#theme-data)
- [Graphics, audio and interfaces](#theme-media)
- [Networking and cryptography](#theme-network)
- [System, devices and tools](#theme-system)
- [Calling through adapters](#adapter-use)
- [Adapter examples in LMX](#adapter-examples)

<a id="theme-core"></a>
## Structures, calls and data processing

### [Calls and method composition](operators/call.en.md)

`call` · Named operations: 36.

Where does the second argument go? Compare [named arguments](LMX_semantics.en.md#named-actuals) with [passing parameters in C](reading/portable-c.en.md#reading-content).

[Signatures and calls](operators/call.en.md#base-call-forms) · [Choosing the default multiplier](operators/call.en.md#operator-default)

### [Structures and graph](operators/graph.en.md)

`graph` · Named operations: 26.

After a [copy](LMX_semantics.en.md#copy-shared-target-example), two fields may still refer to the same object. Trace [its lifetime](reading/memory.en.md#reading-content).

[Basic graph operations](operators/graph.en.md#base-graph-operations) · [`type`, `type@`, `choose`](operators/graph.en.md#base-graph-composition) · [Copying a shared reference](operators/graph.en.md#operator-copy)

### [Optional values](operators/maybe.en.md)

`maybe` · Named operations: 10.

A missing [configuration](reading/configuration.en.md#reading-content) field and an explicit zero can call for different actions.

### [Messages](operators/message.en.md)

`message` · Named operations: 1.

Follow a [request](LMX_semantics.en.md#thread-message-api) to the [event that lets work resume](reading/events-async.en.md#reading-content).

[Message exchange and ownership](operators/message.en.md#base-message-operations) · [A request and reply with two queues](operators/message.en.md#operator-reply)

### [Text patterns](operators/pattern.en.md)

`pattern` · Named operations: 41.

To pick out a span of text and examine its structure, start with [patterns and parsing](reading/patterns-parsing.en.md#reading-content).

[Selecting a branch with Pattern](operators/pattern.en.md#base-match) · [A whole string or a fragment](operators/pattern.en.md#operator-match)

### [Results and failures](operators/result.en.md)

`result` · Named operations: 8.

If a [file](reading/files-paths.en.md#reading-content) fails to open, what reaches the caller? See [failures and handlers](LMX_semantics.en.md#exceptions).

[Named failures and handlers](operators/result.en.md#base-failures) · [Checking a numeric field](operators/result.en.md#operator-error)

### [Sequences](operators/seq.en.md)

`seq` · Named operations: 541.

Compare [arrays, lists and queues](reading/arrays-lists.en.md#reading-content) by looking at indexed access and appending.

[Indexing, slices and broadcasting](operators/seq.en.md#base-array-access) · [Slice bounds](operators/seq.en.md#operator-index)

| Section | Operations |
| --- | ---: |
| [String sequences](operators/seq--strings.en.md) | 110 |
| [Buffers and stream blocks](operators/seq--buffers.en.md) | 55 |
| [Sizes, memory and container operations](operators/seq--utilities.en.md) | 94 |

### [Text](operators/text.en.md)

`text` · Named operations: 294.

Follow a line of [Markdown](reading/markdown.en.md#reading-content) from source text to a heading with a link.

### [Regular expressions](operators/text-regex.en.md)

`text.regex` · Named operations: 241.

[Compile the pattern](reading/patterns-parsing.en.md#reading-example-patterns-parsing-compile) once for a series of checks. Decide whether to search for a fragment or require a whole match.

### [Text search](operators/text-search.en.md)

`text.search` · Named operations: 18.

The two occurrences of `ana` in `banana` overlap. A [suffix array search](reading/arrays-lists.en.md#reading-example-arrays-lists-suffix-search) can find both.

### [Unicode text](operators/text-unicode.en.md)

`text.unicode` · Named operations: 125.

What counts as the next character? [Unicode](reading/unicode-text.en.md#reading-content) distinguishes bytes, code points and graphemes.

<a id="theme-math"></a>
## Mathematics, numbers and computation

### [Astronomical calculations](operators/astro.en.md)

`astro` · Named operations: 254.

Why does [locating a star](reading/astronomy.en.md#reading-content) require both coordinates and time?

### [Geometry and coordinates](operators/geo.en.md)

`geo` · Named operations: 212.

A [map feature](reading/geodata.en.md#reading-content) has geometry and attributes. A [spatial index](reading/spatial-index.en.md#reading-content) finds neighbours, and [geodesy](reading/geodesy.en.md#reading-content) measures distances on Earth.

### [Intersections and collisions](operators/geo-collision.en.md)

`geo.collision` · Named operations: 119.

How can we tell whether [two outlines intersect](reading/collisions.en.md#reading-content)?

### [Tessellation](operators/geo-tessellation.en.md)

`geo.tessellation` · Named operations: 11.

A polygon with a hole can be split into triangles for the [graphics pipeline](reading/graphics-pipeline.en.md#reading-content).

### [Mathematical operators](operators/math.en.md)

`math` · Named operations: 225.

What does a method compute? Explore [elementary](reading/elementary-functions.en.md#reading-content) and [special functions](reading/special-functions.en.md#reading-content). For grouping within an argument, see [operator precedence](LMX_semantics.en.md#expression-priority).

[Basic mathematical operators](operators/math.en.md#base-operators) · [Grouping powers](operators/math.en.md#operator-power)

### [Filters](operators/math-filter.en.md)

`math.filter` · Named operations: 31.

How can we [reduce noise](reading/filters.en.md#reading-content) and see [which frequencies remain](reading/fourier.en.md#reading-content)?

### [Curve fitting](operators/math-fit.en.md)

`math.fit` · Named operations: 26.

Compute a residual for each point by subtracting the prediction from the observation. Minimizing the sum of squared residuals is an [optimization problem](reading/optimization.en.md#reading-content).

### [Numerical integration](operators/math-integrate.en.md)

`math.integrate` · Named operations: 367.

Use [numerical integration](reading/integration.en.md#reading-content) to estimate distance from speed readings.

### [Linear algebra](operators/math-linear.en.md)

`math.linear` · Named operations: 2474.

Read about [coordinate transforms](reading/vectors-transforms.en.md#reading-content) alongside the [matrix multiplication rules](LMX_semantics.en.md#matrix-operations).

| Section | Operations |
| --- | ---: |
| [Vectors — 1](operators/math-linear--vectors-01.en.md) | 300 |
| [Vectors — 2](operators/math-linear--vectors-02.en.md) | 300 |
| [Vectors — 3](operators/math-linear--vectors-03.en.md) | 300 |
| [Vectors — 4](operators/math-linear--vectors-04.en.md) | 207 |
| [Matrices and linear systems — 1](operators/math-linear--matrices-01.en.md) | 300 |
| [Matrices and linear systems — 2](operators/math-linear--matrices-02.en.md) | 54 |
| [Quaternions](operators/math-linear--quaternions.en.md) | 188 |
| [Translation, rotation and scale](operators/math-linear--transforms.en.md) | 172 |
| [Cameras and projections — 1](operators/math-linear--projection-01.en.md) | 300 |
| [Cameras and projections — 2](operators/math-linear--projection-02.en.md) | 122 |
| [Bounds, intersections and visibility](operators/math-linear--bounds.en.md) | 103 |
| [Curves and interpolation](operators/math-linear--interpolation.en.md) | 77 |

### [Differential equations](operators/math-ode.en.md)

`math.ode` · Named operations: 7.

If speed itself depends on position, [compute the next state of the system](reading/differential-equations.en.md#reading-content).

### [Optimization](operators/math-optimize.en.md)

`math.optimize` · Named operations: 5.

How do we choose parameters to [reduce the error](reading/optimization.en.md#reading-content)?

### [Splines](operators/math-spline.en.md)

`math.spline` · Named operations: 89.

What happens to a [curve](reading/splines.en.md#reading-content) when one control point moves?

### [Signal transforms](operators/math-transform.en.md)

`math.transform` · Named operations: 131.

A [Fourier transform](reading/fourier.en.md#reading-content) takes a sequence of samples. To label the frequency axis in hertz, you also need the sampling rate.

### [Machine learning](operators/ml.en.md)

`ml` · Named operations: 398.

Trace the path from input to prediction through the [layers of a network](reading/neural-networks.en.md#reading-content).

### [Embeddings](operators/ml-embedding.en.md)

`ml.embedding` · Named operations: 2.

How can a vector represent a word and [lead to similar words](reading/embeddings.en.md#reading-content)?

### [Neural-network computation](operators/ml-nnabla.en.md)

`ml.nnabla` · Named operations: 213.

The size of the input array depends on whether a [neural network](reading/neural-networks.en.md#reading-content) takes individual samples or batches.

### [Arbitrary-precision integers](operators/number-bigint.en.md)

`number.bigint` · Named operations: 284.

Where does a carry go when an [integer](reading/big-integers.en.md#reading-content) spans several machine words?

### [Decimal arithmetic](operators/number-decimal.en.md)

`number.decimal` · Named operations: 618.

For a price calculation, check how `0.1` is represented and at which step [rounding](reading/floating-point.en.md#reading-content) occurs.

| Section | Operations |
| --- | ---: |
| [Conversion and formatting](operators/number-decimal--conversion.en.md) | 202 |
| [Comparison and number classification](operators/number-decimal--comparison.en.md) | 127 |
| [Arithmetic](operators/number-decimal--arithmetic.en.md) | 114 |
| [Contexts, memory and diagnostics](operators/number-decimal--context.en.md) | 64 |

### [Fixed-point arithmetic](operators/number-fixed.en.md)

`number.fixed` · Named operations: 48.

At a fixed scale of 1/256, the stored integer 384 represents 1.5. Compare this step with [spacing between floating-point values](reading/floating-point.en.md#reading-content).

### [Floating-point numbers](operators/number-float.en.md)

`number.float` · Named operations: 232.

How does representation affect [numeric precision](reading/floating-point.en.md#reading-content)?

### [Real arithmetic](operators/number-real.en.md)

`number.real` · Named operations: 206.

When evaluating an [elementary function](reading/elementary-functions.en.md#reading-content), allow enough precision for intermediate values.

### [Orbits](operators/orbit.en.md)

`orbit` · Named operations: 14.

A satellite position refers to a particular instant. Comparing it with an observation requires the same [reference frame and time scale](reading/astronomy.en.md#reading-content).

### [Random numbers](operators/random.en.md)

`random` · Named operations: 329.

Estimate an area by [sampling points in a rectangle](reading/random-sampling.en.md#reading-content) and counting the fraction inside the shape.

### [Tensors](operators/tensor.en.md)

`tensor` · Named operations: 154.

To extract one frame from a series, fix the time coordinate and select an [array slice](reading/scientific-arrays.en.md#reading-example-scientific-arrays-slice).

<a id="theme-data"></a>
## Formats, databases and storage

### [Archives and compression](operators/archive.en.md)

`archive` · Named operations: 964.

An [archive](reading/archives.en.md#reading-content) stores file names and contents. [Compression](reading/compression.en.md#reading-content) affects how much space the data takes.

| Section | Operations |
| --- | ---: |
| [Archive entries and files](operators/archive--archives.en.md) | 267 |
| [Decompression](operators/archive--decompression.en.md) | 139 |
| [Compression](operators/archive--compression.en.md) | 165 |
| [Dictionaries and stream options](operators/archive--dictionaries.en.md) | 116 |
| [Checksums](operators/archive--checksums.en.md) | 54 |
| [Buffers and support operations](operators/archive--support.en.md) | 223 |

### [Data stores](operators/db.en.md)

`db` · Named operations: 45.

[LMX database clients](operators/db-client.en.md) · [MySQL](operators/db-mysql.en.md) · [PostgreSQL](operators/db-postgresql.en.md) · [MongoDB](operators/db-mongodb.en.md)

Inspect the [reply to a key lookup](reading/key-value.en.md#reading-example-key-value-reply) to distinguish an empty value from a missing entry.

### [Document databases](operators/db-document.en.md)

`db.document` · Named operations: 936.

How do we [find a document by a nested field](reading/document-database.en.md#reading-content)?

| Section | Operations |
| --- | ---: |
| [Clients, servers and connection options](operators/db-document--connection.en.md) | 89 |
| [Collections, queries and indexes](operators/db-document--collections.en.md) | 73 |
| [Bulk updates](operators/db-document--bulk.en.md) | 114 |
| [Sessions, transactions and guarantees](operators/db-document--transactions.en.md) | 99 |
| [Encryption and key management](operators/db-document--encryption.en.md) | 103 |
| [Monitoring and diagnostics](operators/db-document--monitoring.en.md) | 136 |
| [Protocol and network streams](operators/db-document--protocol.en.md) | 115 |

### [Flash databases](operators/db-flash.en.md)

`db.flash` · Named operations: 32.

A device may have no stored setting at first startup. [Check whether the key exists](reading/configuration.en.md#reading-example-configuration-exists) before reading its value.

### [Redis access](operators/db-redis.en.md)

`db.redis` · Named operations: 305.

Compare looking up a key [in memory](reading/maps-hashes.en.md#reading-content) and [in a separate store](reading/key-value.en.md#reading-content).

### [SQL databases](operators/db-sql.en.md)

`db.sql` · Named operations: 592.

See how to [prepare a parameterized SQL query](reading/sql.en.md#reading-example-sql-prepare).

| Section | Operations |
| --- | ---: |
| [Connections and options](operators/db-sql--connection.en.md) | 82 |
| [Results, rows and columns](operators/db-sql--results.en.md) | 152 |
| [Transactions and persistence](operators/db-sql--transactions.en.md) | 55 |
| [Diagnostics and resources](operators/db-sql--diagnostics.en.md) | 178 |

### [Vector search in SQL](operators/db-sql-vector.en.md)

`db.sql\vector` · Named operations: 3.

For similarity search, represent the query and stored records as [vectors](reading/embeddings.en.md#reading-content) of the same dimension in a common coordinate system.

### [Binary data formats](operators/document-binary.en.md)

`document.binary` · Named operations: 1170.

How do we pack fields into a [binary message](reading/binary-messages.en.md#reading-content) and send it [through a text channel](reading/base64.en.md#reading-content)?

| Section | Operations |
| --- | ---: |
| [Byte buffers](operators/document-binary--buffers.en.md) | 51 |
| [Types and values](operators/document-binary--values.en.md) | 214 |
| [Decoding and reading — 1](operators/document-binary--read-01.en.md) | 302 |
| [Decoding and reading — 2](operators/document-binary--read-02.en.md) | 113 |
| [Encoding and writing — 1](operators/document-binary--write-01.en.md) | 298 |
| [Encoding and writing — 2](operators/document-binary--write-02.en.md) | 145 |

### [BSON documents](operators/document-bson.en.md)

`document.bson` · Named operations: 322.

A query may return several documents. As you [advance to each document](reading/document-database.en.md#reading-example-document-database-next), check the types of the fields you need before reading them.

### [Configuration formats](operators/document-config.en.md)

`document.config` · Named operations: 96.

Compare reading an [integer setting](reading/configuration.en.md#reading-example-configuration-integer) with parsing an entry that has trailing characters.

### [Hierarchical scientific data](operators/document-hdf5.en.md)

`document.hdf5` · Named operations: 1016.

In [scientific datasets](reading/scientific-arrays.en.md#reading-content), an array can also carry axis names and units.

| Section | Operations |
| --- | ---: |
| [Files and drivers](operators/document-hdf5--files.en.md) | 197 |
| [Groups, links and objects](operators/document-hdf5--groups-links.en.md) | 197 |
| [Datatypes](operators/document-hdf5--datatypes.en.md) | 81 |
| [Datasets](operators/document-hdf5--datasets.en.md) | 62 |
| [Access and storage properties](operators/document-hdf5--properties.en.md) | 284 |

### [JSON data](operators/document-json.en.md)

`document.json` · Named operations: 214.

Start with [parsing JSON](reading/json.en.md#reading-example-json-parse), then compare selecting a field by name and [by occurrence](LMX_semantics.en.md#graph-field-occurrences).

### [Map data](operators/document-map.en.md)

`document.map` · Named operations: 9.

A tile’s row and column map to a [single index](reading/tilemaps.en.md#reading-example-measure-tilemaps) in a layer array.

### [Document markup](operators/document-markup.en.md)

`document.markup` · Named operations: 123.

A markup parser can emit [events](reading/markdown.en.md#reading-example-markdown-events) while reading a document. To count headings, track the start of each heading.

### [Matrix files](operators/document-matrix.en.md)

`document.matrix` · Named operations: 65.

Before reading a matrix, check the [variable metadata](reading/scientific-arrays.en.md#reading-example-scientific-arrays-variable), number of dimensions and length of each axis.

### [Multidimensional scientific data](operators/document-netcdf.en.md)

`document.netcdf` · Named operations: 1407.

To read a time interval, specify the start and length of the [slice](reading/scientific-arrays.en.md#reading-example-scientific-arrays-slice).

| Section | Operations |
| --- | ---: |
| [Opening, creation and closing](operators/document-netcdf--files.en.md) | 58 |
| [Types and compound values](operators/document-netcdf--types.en.md) | 58 |
| [Variable definitions](operators/document-netcdf--variables.en.md) | 71 |
| [Attributes](operators/document-netcdf--attributes.en.md) | 86 |
| [Reading variables — 1](operators/document-netcdf--read-01.en.md) | 300 |
| [Reading variables — 2](operators/document-netcdf--read-02.en.md) | 151 |
| [Writing variables — 1](operators/document-netcdf--write-01.en.md) | 300 |
| [Writing variables — 2](operators/document-netcdf--write-02.en.md) | 228 |
| [Parallel operations and requests](operators/document-netcdf--parallel.en.md) | 53 |

### [PDF documents](operators/document-pdf.en.md)

`document.pdf` · Named operations: 247.

How do we preserve [the positions of text and graphics on a page](reading/pdf-print.en.md#reading-content)?

### [Data schemas](operators/document-schema.en.md)

`document.schema` · Named operations: 99.

A well-formed document may lack a required field. Distinguish an [XML parsing error](reading/xml.en.md#reading-example-xml-parse-error) from a schema violation.

### [Spreadsheets](operators/document-sheet.en.md)

`document.sheet` · Named operations: 67.

When one [spreadsheet](reading/spreadsheets.en.md#reading-content) cell changes, which formulas need to run again?

### [Tabular data](operators/document-table.en.md)

`document.table` · Named operations: 19.

Check the column type before choosing a cell representation. Compare [reading an integer from a spreadsheet](reading/spreadsheets.en.md#reading-example-spreadsheets-integer-cell).

### [XML documents](operators/document-xml.en.md)

`document.xml` · Named operations: 1073.

How do we get from the root of an [XML tree](reading/xml.en.md#reading-content) to a particular child?

| Section | Operations |
| --- | ---: |
| [XML parsing and SAX](operators/document-xml--parsing.en.md) | 239 |
| [Streaming input](operators/document-xml--read.en.md) | 83 |
| [Nodes, attributes and tree structure](operators/document-xml--tree.en.md) | 171 |
| [Text, encodings and URIs](operators/document-xml--strings.en.md) | 72 |
| [DTD and document validation](operators/document-xml--validation.en.md) | 134 |
| [Catalogs and external resources](operators/document-xml--catalogs.en.md) | 94 |
| [Streaming output and serialization](operators/document-xml--write.en.md) | 122 |
| [Memory, errors and options](operators/document-xml--utilities.en.md) | 75 |

### [XPath queries](operators/document-xpath.en.md)

`document.xpath` · Named operations: 158.

Trace the lookup of a [child element](reading/xml.en.md#reading-example-xml-child) to see how one step of a path selects a node.

### [Hashing](operators/hash.en.md)

`hash` · Named operations: 173.

Compare a [checksum](reading/checksums.en.md#reading-content) with [message authentication](reading/hash-authentication.en.md#reading-content).

<a id="theme-media"></a>
## Graphics, audio and interfaces

### [Audio](operators/audio.en.md)

`audio` · Named operations: 1275.

[Samples and channels](reading/digital-audio.en.md#reading-content) describe a signal. A [codec and container](reading/audio-formats.en.md#reading-content) describe how to store it. Where do samples come from in [sound synthesis](reading/music-synthesis.en.md#reading-content)?

| Section | Operations |
| --- | ---: |
| [Devices and streams](operators/audio--devices.en.md) | 89 |
| [Audio engine and processing graph](operators/audio--engine.en.md) | 83 |
| [Files, containers and seeking](operators/audio--files.en.md) | 61 |
| [Reading and decoding](operators/audio--decoding.en.md) | 143 |
| [Buffers and data sources](operators/audio--buffers.en.md) | 146 |
| [Sample formats and channels](operators/audio--conversion.en.md) | 91 |
| [Filters and effects](operators/audio--filters.en.md) | 159 |
| [Synthesis and instruments](operators/audio--synthesis.en.md) | 78 |
| [Spatial audio](operators/audio--spatial.en.md) | 136 |
| [Playback and sound control](operators/audio--sound.en.md) | 126 |
| [Memory, synchronization and diagnostics](operators/audio--utilities.en.md) | 66 |

### [Signal processing](operators/audio-dsp.en.md)

`audio.dsp` · Named operations: 2390.

One way to smooth a short pulse is to [average three adjacent samples](reading/filters.en.md#reading-example-measure-filters).

| Section | Operations |
| --- | ---: |
| [Oscillators and signal generation](operators/audio-dsp--oscillators.en.md) | 145 |
| [Gain and automatic gain control](operators/audio-dsp--gain.en.md) | 81 |
| [Filters — 1](operators/audio-dsp--filters-01.en.md) | 300 |
| [Filters — 2](operators/audio-dsp--filters-02.en.md) | 215 |
| [Resampling](operators/audio-dsp--resampling.en.md) | 217 |
| [Spectral transforms](operators/audio-dsp--transforms.en.md) | 154 |
| [Vector and matrix calculations](operators/audio-dsp--vector-math.en.md) | 260 |
| [Numeric and special functions](operators/audio-dsp--numeric.en.md) | 56 |
| [Modulation and demodulation](operators/audio-dsp--modulation.en.md) | 178 |
| [Frames and packet transmission](operators/audio-dsp--framing.en.md) | 194 |
| [Coding and error detection](operators/audio-dsp--coding.en.md) | 62 |
| [Synchronization and channel estimation](operators/audio-dsp--synchronization.en.md) | 255 |
| [Buffers and delays](operators/audio-dsp--buffers.en.md) | 82 |
| [Optimization and genetic algorithms](operators/audio-dsp--optimization.en.md) | 54 |

### [Data over audio](operators/audio-modem.en.md)

`audio.modem` · Named operations: 82.

How do we send [a message over a noisy channel](reading/modems.en.md#reading-content)?

### [CSS styles](operators/document-css.en.md)

`document.css` · Named operations: 162.

A selector that depends on surrounding elements uses relationships in the [HTML tree](reading/html-dom.en.md#reading-example-html-dom-html-tree).

### [DOM document trees](operators/document-dom.en.md)

`document.dom` · Named operations: 790.

Follow [page markup as it becomes a tree of nodes](reading/html-dom.en.md#reading-content).

| Section | Operations |
| --- | ---: |
| [Documents and page structure](operators/document-dom--document.en.md) | 122 |
| [Nodes and elements](operators/document-dom--nodes.en.md) | 153 |
| [Forms and input controls](operators/document-dom--forms.en.md) | 141 |
| [Tables](operators/document-dom--tables.en.md) | 103 |
| [Links, images and embedded objects](operators/document-dom--links-media.en.md) | 197 |

### [HTML documents](operators/document-html.en.md)

`document.html` · Named operations: 70.

After building the tree, [look up the tag name](reading/html-dom.en.md#reading-example-html-dom-tag) of each node of interest.

### [Images](operators/image.en.md)

`image` · Named operations: 655.

How does [a line turn into pixels](reading/raster-vector.en.md#reading-content), and [what determines each pixel’s colour](reading/pixels.en.md#reading-content)?

| Section | Operations |
| --- | ---: |
| [Decoding and reading](operators/image--decoding.en.md) | 112 |
| [Colors, palettes and pixel formats](operators/image--colors.en.md) | 66 |
| [Tiles, voxels and connectivity](operators/image--tiles.en.md) | 54 |
| [Frames and animation](operators/image--animation.en.md) | 66 |
| [Metadata and file chunks](operators/image--metadata.en.md) | 59 |
| [Encoding and writing](operators/image--encoding.en.md) | 107 |
| [Contexts, memory and diagnostics](operators/image--utilities.en.md) | 85 |

### [Barcodes](operators/image-barcode.en.md)

`image.barcode` · Named operations: 81.

Where does the data in a [QR code](reading/barcodes.en.md#reading-content) begin?

### [Image capture](operators/image-capture.en.md)

`image.capture` · Named operations: 15.

Check the row stride of a captured frame. Padding can move the [start of the second row](reading/pixels.en.md#reading-example-measure-pixels) beyond the first row’s pixel data.

### [QR codes](operators/image-code.en.md)

`image.code` · Named operations: 24.

Encoding produces a grid of modules. Reading a [QR code](reading/barcodes.en.md#reading-content) in a photograph requires locating the grid.

### [Graphics and GPU](operators/image-gpu.en.md)

`image.gpu` · Named operations: 4018.

What happens to a [scene on its way to the screen](reading/graphics-pipeline.en.md#reading-content)?

| Section | Operations |
| --- | ---: |
| [Devices, contexts and surfaces — 1](operators/image-gpu--context-01.en.md) | 300 |
| [Devices, contexts and surfaces — 2](operators/image-gpu--context-02.en.md) | 20 |
| [Buffers and data transfer](operators/image-gpu--buffers.en.md) | 160 |
| [Textures, images and samplers — 1](operators/image-gpu--textures-01.en.md) | 300 |
| [Textures, images and samplers — 2](operators/image-gpu--textures-02.en.md) | 301 |
| [Textures, images and samplers — 3](operators/image-gpu--textures-03.en.md) | 63 |
| [Shaders, programs and uniforms — 1](operators/image-gpu--shaders-01.en.md) | 301 |
| [Shaders, programs and uniforms — 2](operators/image-gpu--shaders-02.en.md) | 259 |
| [Vertices and attributes — 1](operators/image-gpu--vertices-01.en.md) | 324 |
| [Vertices and attributes — 2](operators/image-gpu--vertices-02.en.md) | 284 |
| [Framebuffers and render targets](operators/image-gpu--framebuffers.en.md) | 157 |
| [Coordinates and transformations](operators/image-gpu--transforms.en.md) | 150 |
| [Color, depth and raster state — 1](operators/image-gpu--raster-state-01.en.md) | 283 |
| [Color, depth and raster state — 2](operators/image-gpu--raster-state-02.en.md) | 62 |
| [Drawing and dispatch — 1](operators/image-gpu--drawing-01.en.md) | 249 |
| [Drawing and dispatch — 2](operators/image-gpu--drawing-02.en.md) | 37 |
| [Commands and graphics pipelines](operators/image-gpu--commands.en.md) | 114 |
| [Pixel processing and convolution](operators/image-gpu--image-processing.en.md) | 113 |
| [GPU synchronization](operators/image-gpu--synchronization.en.md) | 87 |
| [State and result queries](operators/image-gpu--queries.en.md) | 164 |
| [Diagnostics and implementation information](operators/image-gpu--diagnostics.en.md) | 61 |

### [Images in HDF5](operators/image-hdf5.en.md)

`image.hdf5` · Named operations: 12.

A rectangular region of an image in a dataset can be described as an [array slice](reading/scientific-arrays.en.md#reading-example-scientific-arrays-slice).

### [Graphics scenes](operators/image-scene.en.md)

`image.scene` · Named operations: 42.

Before rendering, [transform model vertices into scene coordinates](reading/vectors-transforms.en.md#reading-content).

### [Sprites](operators/image-sprite.en.md)

`image.sprite` · Named operations: 16.

Compare [moving objects](reading/sprites.en.md#reading-content) with [a map made of repeated tiles](reading/tilemaps.en.md#reading-content).

### [SVG vector images](operators/image-svg.en.md)

`image.svg` · Named operations: 3.

A boundary pixel may be only partly inside a shape. See how to estimate [pixel coverage](reading/raster-vector.en.md#reading-example-measure-raster-vector).

### [TIFF images](operators/image-tiff.en.md)

`image.tiff` · Named operations: 194.

For scanline processing, check the [row size in bytes](reading/pixels.en.md#reading-example-measure-pixels), including any buffer padding.

### [Fonts](operators/text-font.en.md)

`text.font` · Named operations: 64.

How does [Unicode text](reading/unicode-text.en.md#reading-content) become [a row of glyphs](reading/fonts.en.md#reading-content)?

### [User interfaces](operators/ui.en.md)

`ui` · Named operations: 702.

What happens between a button click and [a window update](reading/gui.en.md#reading-content)?

| Section | Operations |
| --- | ---: |
| [Layout and sizing](operators/ui--layout.en.md) | 57 |
| [Styles and colors](operators/ui--styles.en.md) | 68 |
| [Text, fonts and editing](operators/ui--text.en.md) | 162 |
| [Controls and widgets](operators/ui--widgets.en.md) | 84 |
| [Drawing and draw lists](operators/ui--drawing.en.md) | 154 |

### [Windows](operators/ui-window.en.md)

`ui.window` · Named operations: 114.

A resize goes through the [event loop](reading/events-async.en.md#reading-example-events-async-turn). Recompute the layout before the next repaint.

### [Video](operators/video.en.md)

`video` · Named operations: 251.

When should the [next frame](reading/video-frames.en.md#reading-content) appear?

<a id="theme-network"></a>
## Networking and cryptography

### [Cryptography](operators/crypto.en.md)

`crypto` · Named operations: 1610.

From [key preparation](reading/keys-randomness.en.md#reading-content), follow the path to [protecting a message](reading/encryption.en.md#reading-content) or [verifying a signature](reading/public-key.en.md#reading-content).

| Section | Operations |
| --- | ---: |
| [Passwords and key derivation](operators/crypto--passwords.en.md) | 191 |
| [Key agreement](operators/crypto--key-exchange.en.md) | 93 |
| [Asymmetric encryption and keys](operators/crypto--public-key.en.md) | 101 |
| [Symmetric ciphers](operators/crypto--symmetric.en.md) | 223 |
| [Authenticated encryption](operators/crypto--aead.en.md) | 166 |
| [Message authentication](operators/crypto--mac.en.md) | 99 |
| [Cryptographic hashes](operators/crypto--hashing.en.md) | 195 |
| [Digital signatures](operators/crypto--signatures.en.md) | 143 |
| [Elliptic curves](operators/crypto--elliptic-curves.en.md) | 74 |
| [Encoding and parsing](operators/crypto--encoding.en.md) | 67 |
| [Memory and secret clearing](operators/crypto--memory.en.md) | 47 |
| [Configuration and diagnostics](operators/crypto--configuration.en.md) | 56 |

### [Certificates](operators/crypto-certificate.en.md)

`crypto.certificate` · Named operations: 77.

Verifying a certificate signature is an example of [public-key signature verification](reading/public-key.en.md#reading-example-public-key-verify).

### [Network operations](operators/net.en.md)

`net` · Named operations: 868.

Start with a [socket](reading/sockets.en.md#reading-content) and compare a stream of bytes with an individual datagram.

| Section | Operations |
| --- | ---: |
| [Addresses and name resolution](operators/net--address.en.md) | 84 |
| [Network interfaces and routing](operators/net--interfaces.en.md) | 125 |
| [IP, ICMP and packets](operators/net--ip.en.md) | 77 |
| [TCP connections](operators/net--tcp.en.md) | 71 |
| [Sockets and connection operations](operators/net--sockets.en.md) | 130 |
| [Peer communication](operators/net--peer.en.md) | 62 |
| [Data transfers and requests](operators/net--http-transfer.en.md) | 166 |
| [Buffers, timers and system services](operators/net--runtime.en.md) | 89 |

### [CAN communication](operators/net-can.en.md)

`net.can` · Named operations: 26.

How can several controllers [share a bus](reading/fieldbus.en.md#reading-content)?

### [Network service discovery](operators/net-discovery.en.md)

`net.discovery` · Named operations: 44.

When discovery returns a host name, [resolve its network addresses](reading/names-addresses.en.md#reading-example-names-addresses-resolve).

### [DNS name resolution](operators/net-dns.en.md)

`net.dns` · Named operations: 139.

How does [a service name resolve to an address](reading/names-addresses.en.md#reading-content)?

### [Network events](operators/net-event.en.md)

`net.event` · Named operations: 479.

How much work happens in [one turn of an event loop](reading/events-async.en.md#reading-example-events-async-turn)?

| Section | Operations |
| --- | ---: |
| [Event loop and handlers](operators/net-event--loop.en.md) | 134 |
| [Buffers and stream I/O](operators/net-event--buffers.en.md) | 123 |
| [Name resolution](operators/net-event--dns.en.md) | 61 |
| [HTTP servers and requests](operators/net-event--http.en.md) | 107 |

### [HTTP requests](operators/net-http.en.md)

`net.http` · Named operations: 38.

Trace an [HTTP request and response](reading/http.en.md#reading-content) from client to server and back.

### [Modbus communication](operators/net-modbus.en.md)

`net.modbus` · Named operations: 29.

A device read request specifies the starting address and [number of registers to read](reading/fieldbus.en.md#reading-example-fieldbus-registers).

### [MQTT messaging](operators/net-mqtt.en.md)

`net.mqtt` · Named operations: 108.

How does [a topic subscription](reading/mqtt.en.md#reading-content) connect a sender with its recipients?

### [SSH connections](operators/net-ssh.en.md)

`net.ssh` · Named operations: 138.

How do we [read a file on another machine](reading/ssh-files.en.md#reading-example-ssh-files-read)?

### [TLS connections](operators/net-tls.en.md)

`net.tls` · Named operations: 160.

Distinguish the [socket connection](reading/sockets.en.md#reading-content) from the negotiation of a secure session over it.

<a id="theme-system"></a>
## System, devices and tools

### [Error-correcting codes](operators/code-channel.en.md)

`code.channel` · Named operations: 42.

To help the receiver correct errors in a [received signal](reading/modems.en.md#reading-content), the sender adds redundancy to the data.

### [Machine-code generation](operators/code-jit.en.md)

`code.jit` · Named operations: 96.

What lies between [intermediate operations and machine code](reading/jit-executables.en.md#reading-content)?

### [Program testing](operators/code-test.en.md)

`code.test` · Named operations: 75.

Test indexing with distinct array values and compare the result with the [known third element](reading/arrays-lists.en.md#reading-example-measure-arrays-lists).

### [Control systems](operators/control.en.md)

`control` · Named operations: 2.

How can [feedback](reading/feedback-control.en.md#reading-content) keep the temperature at a target value?

### [Files and directories](operators/fs.en.md)

`fs` · Named operations: 264.

How do we go from [a file name to reading data](reading/files-paths.en.md#reading-content)?

### [Input and output](operators/io.en.md)

`io` · Named operations: 59.

[Output and diagnostics](operators/io.en.md#base-output)

### [Devices](operators/io-device.en.md)

`io.device` · Named operations: 23.

A device report arrives as bytes. Check offsets and sizes before [reading the fields](reading/binary-messages.en.md#reading-example-binary-messages-read).

### [Input devices](operators/io-input.en.md)

`io.input` · Named operations: 235.

For keyboard input, distinguish [text input and key state](reading/gui.en.md#reading-example-gui-lmx-1).

### [Operating system](operators/os.en.md)

`os` · Named operations: 316.

When several threads update a shared object, determine which operations require [mutual exclusion](reading/threads-locks.en.md#reading-example-threads-locks-mutex).

### [Memory](operators/os-memory.en.md)

`os.memory` · Named operations: 158.

Who allocates and releases [a buffer](reading/memory.en.md#reading-example-memory-allocate)?

### [Filesystem paths](operators/os-path.en.md)

`os.path` · Named operations: 42.

When building a path, [join directory and file names](reading/files-paths.en.md#reading-example-files-paths-join) according to the platform’s rules.

### [Threads and synchronization](operators/os-thread.en.md)

`os.thread` · Named operations: 327.

Compare [locking shared memory](reading/threads-locks.en.md#reading-content) with [owning a message graph](LMX_semantics.en.md#one-owner-one-active-turn).

[L2 structural synchronization](operators/os-thread.en.md#base-synchronized)

### [Time](operators/os-time.en.md)

`os.time` · Named operations: 35.

Use the refresh rate to compute the [interval between frames](reading/video-frames.en.md#reading-example-video-frame-period).

### [Sensors](operators/sensor.en.md)

`sensor` · Named operations: 70.

How can [readings from several sensors](reading/sensor-fusion.en.md#reading-content) yield one position estimate?

### [Terminal](operators/ui-terminal.en.md)

`ui.terminal` · Named operations: 156.

How does a [terminal](reading/terminal.en.md#reading-content) display an input line and handle keystrokes?

<a id="c-adapter-use"></a>
<a id="adapter-use"></a>
## Calling through adapters

An **adapter** presents a library call as an LMX method and passes its arguments to the library function. For example, `math.sqrt` computes the square root using the default implementation. To choose a specific library, include it in the path, as in `math.sdl\sqrt` or `math.cephes\sqrt`.

A method entry matches C parameters to LMX declarations. Find the inputs first, then check where to read the result. A function can return it directly or write it to an address you supply.

When a function writes to a buffer, allocate space first and check the units. An element count equals a byte count only for one-byte elements. Each function specifies how to recognise errors and who releases memory.

A call needs the definitions from `bindings/` and the library itself. In `math.sdl\sqrt`, `math` comes from the file name [math.lm2](../docs/core_catalog/bindings/math.lm2). The file declares `sdl` at the top level. The [first dot](LMX_grammar.en.md#field-paths-and-updates) separates the package name from the library name. The path stays the same whether you use `include` or access the kernel package directly.

Methods with matching inputs and results can share a DATA description. The public reference `math.sdl\sqrt` points to the method body at `math.sdl\case\double\x\sqrt`.

The examples below put these rules together. A numeric function may need only a value. Compression also needs a destination for the result.

[Adapter organization](../docs/core_catalog/GROUPED_ADAPTERS.en.md) · [Help and example format](../docs/core_catalog/help/FORMAT.md) · [Standard-method catalogue](../docs/core_catalog/core/inventory.lmx)

<a id="adapter-examples"></a>
## Adapter examples in LMX

- [Distinguishing the HTTP code from the method result](../docs/core_catalog/bindings/help/base_curl.md#worked-capi_cf6f10ba3fefb776).
- [Building a DNS query for example.com](../docs/core_catalog/bindings/help/network_extra_cares.md#worked-capi_d3385e7b78e22336).
- [Finding the roots of x² − 1](../docs/core_catalog/bindings/help/acoustic_liquid_dsp.md#worked-capi_171fdad98ae31e9c).
- [SDL mathematical functions](../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example).
- [LZ4 output capacity](../docs/core_catalog/bindings/help/systems_lz4.md#example).
- [Reading the Zstandard version](../docs/core_catalog/bindings/help/archives_zstd.md#example).
- [JSON parsing with jsmn](../docs/core_catalog/bindings/help/systems_jsmn.md#example).
- [Linear activation in Genann](../docs/core_catalog/bindings/help/genann_genann.md#example).
- [A `sqrt` wrapper: argument validation and handling `NumericDomain`](../docs/core_catalog/core/wrapper_examples.lm2#L6).

[Project documents LMX](index.html?lang=en)
