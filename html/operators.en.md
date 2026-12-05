# Language operators

[Document catalog](catalog.en.md)

Lingvamyxa (LMX) operators and methods, grouped by purpose. Names retain their paths from the project documentation. Large groups have separate subject pages.

- **[Basic operators](operators/basic.en.md)** — assignment, declarations, control forms and links to specialized groups.
- **[System operators](operators/sys.en.md)** — types, memory, names, compilation and serialization.

The reference includes 33,256 adapter catalog entries, 221 standard-method paths and 24 named matrix operations, together with the basic language forms.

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

[Signatures and calls](operators/call.en.md#base-call-forms)

### [Structures and graph](operators/graph.en.md)

`graph` · Named operations: 26.

[Basic graph operations](operators/graph.en.md#base-graph-operations)

### [Optional values](operators/maybe.en.md)

`maybe` · Named operations: 10.

### [Messages](operators/message.en.md)

`message` · Named operations: 1.

[Message exchange and ownership](operators/message.en.md#base-message-operations)

### [Text patterns](operators/pattern.en.md)

`pattern` · Named operations: 41.

[Selecting a branch with Pattern](operators/pattern.en.md#base-match)

### [Results and failures](operators/result.en.md)

`result` · Named operations: 8.

[Named failures and handlers](operators/result.en.md#base-failures)

### [Sequences](operators/seq.en.md)

`seq` · Named operations: 541.

[Indexing, slices and broadcasting](operators/seq.en.md#base-array-access)

| Section | Operations |
| --- | ---: |
| [String sequences](operators/seq--strings.en.md) | 110 |
| [Buffers and stream blocks](operators/seq--buffers.en.md) | 55 |
| [Sizes, memory and container operations](operators/seq--utilities.en.md) | 94 |

### [Text](operators/text.en.md)

`text` · Named operations: 294.

### [Regular expressions](operators/text-regex.en.md)

`text\regex` · Named operations: 241.

### [Text search](operators/text-search.en.md)

`text\search` · Named operations: 18.

### [Unicode text](operators/text-unicode.en.md)

`text\unicode` · Named operations: 125.

<a id="theme-math"></a>
## Mathematics, numbers and computation

### [Astronomical calculations](operators/astro.en.md)

`astro` · Named operations: 254.

### [Geometry and coordinates](operators/geo.en.md)

`geo` · Named operations: 212.

### [Intersections and collisions](operators/geo-collision.en.md)

`geo\collision` · Named operations: 119.

### [Tessellation](operators/geo-tessellation.en.md)

`geo\tessellation` · Named operations: 11.

### [Mathematical operators](operators/math.en.md)

`math` · Named operations: 225.

[Basic mathematical operators](operators/math.en.md#base-operators)

### [Filters](operators/math-filter.en.md)

`math\filter` · Named operations: 31.

### [Curve fitting](operators/math-fit.en.md)

`math\fit` · Named operations: 26.

### [Numerical integration](operators/math-integrate.en.md)

`math\integrate` · Named operations: 367.

### [Linear algebra](operators/math-linear.en.md)

`math\linear` · Named operations: 2474.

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

`math\ode` · Named operations: 7.

### [Optimization](operators/math-optimize.en.md)

`math\optimize` · Named operations: 5.

### [Splines](operators/math-spline.en.md)

`math\spline` · Named operations: 89.

### [Signal transforms](operators/math-transform.en.md)

`math\transform` · Named operations: 131.

### [Machine learning](operators/ml.en.md)

`ml` · Named operations: 398.

### [Embeddings](operators/ml-embedding.en.md)

`ml\embedding` · Named operations: 2.

### [Neural-network computation](operators/ml-nnabla.en.md)

`ml\nnabla` · Named operations: 213.

### [Arbitrary-precision integers](operators/number-bigint.en.md)

`number\bigint` · Named operations: 284.

### [Decimal arithmetic](operators/number-decimal.en.md)

`number\decimal` · Named operations: 618.

| Section | Operations |
| --- | ---: |
| [Conversion and formatting](operators/number-decimal--conversion.en.md) | 202 |
| [Comparison and number classification](operators/number-decimal--comparison.en.md) | 127 |
| [Arithmetic](operators/number-decimal--arithmetic.en.md) | 114 |
| [Contexts, memory and diagnostics](operators/number-decimal--context.en.md) | 64 |

### [Fixed-point arithmetic](operators/number-fixed.en.md)

`number\fixed` · Named operations: 48.

### [Floating-point numbers](operators/number-float.en.md)

`number\float` · Named operations: 232.

### [Real arithmetic](operators/number-real.en.md)

`number\real` · Named operations: 206.

### [Orbits](operators/orbit.en.md)

`orbit` · Named operations: 14.

### [Random numbers](operators/random.en.md)

`random` · Named operations: 329.

### [Tensors](operators/tensor.en.md)

`tensor` · Named operations: 154.

<a id="theme-data"></a>
## Formats, databases and storage

### [Archives and compression](operators/archive.en.md)

`archive` · Named operations: 964.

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

### [Document databases](operators/db-document.en.md)

`db\document` · Named operations: 936.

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

`db\flash` · Named operations: 32.

### [Redis access](operators/db-redis.en.md)

`db\redis` · Named operations: 305.

### [SQL databases](operators/db-sql.en.md)

`db\sql` · Named operations: 592.

| Section | Operations |
| --- | ---: |
| [Connections and options](operators/db-sql--connection.en.md) | 82 |
| [Results, rows and columns](operators/db-sql--results.en.md) | 152 |
| [Transactions and persistence](operators/db-sql--transactions.en.md) | 55 |
| [Diagnostics and resources](operators/db-sql--diagnostics.en.md) | 178 |

### [Vector search in SQL](operators/db-sql-vector.en.md)

`db\sql\vector` · Named operations: 3.

### [Binary data formats](operators/document-binary.en.md)

`document\binary` · Named operations: 1170.

| Section | Operations |
| --- | ---: |
| [Byte buffers](operators/document-binary--buffers.en.md) | 51 |
| [Types and values](operators/document-binary--values.en.md) | 214 |
| [Decoding and reading — 1](operators/document-binary--read-01.en.md) | 302 |
| [Decoding and reading — 2](operators/document-binary--read-02.en.md) | 113 |
| [Encoding and writing — 1](operators/document-binary--write-01.en.md) | 298 |
| [Encoding and writing — 2](operators/document-binary--write-02.en.md) | 145 |

### [BSON documents](operators/document-bson.en.md)

`document\bson` · Named operations: 322.

### [Configuration formats](operators/document-config.en.md)

`document\config` · Named operations: 96.

### [Hierarchical scientific data](operators/document-hdf5.en.md)

`document\hdf5` · Named operations: 1016.

| Section | Operations |
| --- | ---: |
| [Files and drivers](operators/document-hdf5--files.en.md) | 197 |
| [Groups, links and objects](operators/document-hdf5--groups-links.en.md) | 197 |
| [Datatypes](operators/document-hdf5--datatypes.en.md) | 81 |
| [Datasets](operators/document-hdf5--datasets.en.md) | 62 |
| [Access and storage properties](operators/document-hdf5--properties.en.md) | 284 |

### [JSON data](operators/document-json.en.md)

`document\json` · Named operations: 214.

### [Map data](operators/document-map.en.md)

`document\map` · Named operations: 9.

### [Document markup](operators/document-markup.en.md)

`document\markup` · Named operations: 123.

### [Matrix files](operators/document-matrix.en.md)

`document\matrix` · Named operations: 65.

### [Multidimensional scientific data](operators/document-netcdf.en.md)

`document\netcdf` · Named operations: 1407.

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

`document\pdf` · Named operations: 247.

### [Data schemas](operators/document-schema.en.md)

`document\schema` · Named operations: 99.

### [Spreadsheets](operators/document-sheet.en.md)

`document\sheet` · Named operations: 67.

### [Tabular data](operators/document-table.en.md)

`document\table` · Named operations: 19.

### [XML documents](operators/document-xml.en.md)

`document\xml` · Named operations: 1073.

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

`document\xpath` · Named operations: 158.

### [Hashing](operators/hash.en.md)

`hash` · Named operations: 173.

<a id="theme-media"></a>
## Graphics, audio and interfaces

### [Audio](operators/audio.en.md)

`audio` · Named operations: 1275.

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

`audio\dsp` · Named operations: 2390.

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

`audio\modem` · Named operations: 82.

### [CSS styles](operators/document-css.en.md)

`document\css` · Named operations: 162.

### [DOM document trees](operators/document-dom.en.md)

`document\dom` · Named operations: 790.

| Section | Operations |
| --- | ---: |
| [Documents and page structure](operators/document-dom--document.en.md) | 122 |
| [Nodes and elements](operators/document-dom--nodes.en.md) | 153 |
| [Forms and input controls](operators/document-dom--forms.en.md) | 141 |
| [Tables](operators/document-dom--tables.en.md) | 103 |
| [Links, images and embedded objects](operators/document-dom--links-media.en.md) | 197 |

### [HTML documents](operators/document-html.en.md)

`document\html` · Named operations: 70.

### [Images](operators/image.en.md)

`image` · Named operations: 655.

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

`image\barcode` · Named operations: 81.

### [Image capture](operators/image-capture.en.md)

`image\capture` · Named operations: 15.

### [QR codes](operators/image-code.en.md)

`image\code` · Named operations: 24.

### [Graphics and GPU](operators/image-gpu.en.md)

`image\gpu` · Named operations: 4018.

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

`image\hdf5` · Named operations: 12.

### [Graphics scenes](operators/image-scene.en.md)

`image\scene` · Named operations: 42.

### [Sprites](operators/image-sprite.en.md)

`image\sprite` · Named operations: 16.

### [SVG vector images](operators/image-svg.en.md)

`image\svg` · Named operations: 3.

### [TIFF images](operators/image-tiff.en.md)

`image\tiff` · Named operations: 194.

### [Fonts](operators/text-font.en.md)

`text\font` · Named operations: 64.

### [User interfaces](operators/ui.en.md)

`ui` · Named operations: 702.

| Section | Operations |
| --- | ---: |
| [Layout and sizing](operators/ui--layout.en.md) | 57 |
| [Styles and colors](operators/ui--styles.en.md) | 68 |
| [Text, fonts and editing](operators/ui--text.en.md) | 162 |
| [Controls and widgets](operators/ui--widgets.en.md) | 84 |
| [Drawing and draw lists](operators/ui--drawing.en.md) | 154 |

### [Windows](operators/ui-window.en.md)

`ui\window` · Named operations: 114.

### [Video](operators/video.en.md)

`video` · Named operations: 251.

<a id="theme-network"></a>
## Networking and cryptography

### [Cryptography](operators/crypto.en.md)

`crypto` · Named operations: 1610.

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

`crypto\certificate` · Named operations: 77.

### [Network operations](operators/net.en.md)

`net` · Named operations: 868.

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

`net\can` · Named operations: 26.

### [Network service discovery](operators/net-discovery.en.md)

`net\discovery` · Named operations: 44.

### [DNS name resolution](operators/net-dns.en.md)

`net\dns` · Named operations: 139.

### [Network events](operators/net-event.en.md)

`net\event` · Named operations: 479.

| Section | Operations |
| --- | ---: |
| [Event loop and handlers](operators/net-event--loop.en.md) | 134 |
| [Buffers and stream I/O](operators/net-event--buffers.en.md) | 123 |
| [Name resolution](operators/net-event--dns.en.md) | 61 |
| [HTTP servers and requests](operators/net-event--http.en.md) | 107 |

### [HTTP requests](operators/net-http.en.md)

`net\http` · Named operations: 38.

### [Modbus communication](operators/net-modbus.en.md)

`net\modbus` · Named operations: 29.

### [MQTT messaging](operators/net-mqtt.en.md)

`net\mqtt` · Named operations: 108.

### [SSH connections](operators/net-ssh.en.md)

`net\ssh` · Named operations: 138.

### [TLS connections](operators/net-tls.en.md)

`net\tls` · Named operations: 160.

<a id="theme-system"></a>
## System, devices and tools

### [Error-correcting codes](operators/code-channel.en.md)

`code\channel` · Named operations: 42.

### [Machine-code generation](operators/code-jit.en.md)

`code\jit` · Named operations: 96.

### [Program testing](operators/code-test.en.md)

`code\test` · Named operations: 75.

### [Control systems](operators/control.en.md)

`control` · Named operations: 2.

### [Files and directories](operators/fs.en.md)

`fs` · Named operations: 264.

### [Input and output](operators/io.en.md)

`io` · Named operations: 59.

[Output and diagnostics](operators/io.en.md#base-output)

### [Devices](operators/io-device.en.md)

`io\device` · Named operations: 23.

### [Input devices](operators/io-input.en.md)

`io\input` · Named operations: 235.

### [Operating system](operators/os.en.md)

`os` · Named operations: 316.

### [Memory](operators/os-memory.en.md)

`os\memory` · Named operations: 158.

### [Filesystem paths](operators/os-path.en.md)

`os\path` · Named operations: 42.

### [Threads and synchronization](operators/os-thread.en.md)

`os\thread` · Named operations: 327.

[L2 structural synchronization](operators/os-thread.en.md#base-synchronized)

### [Time](operators/os-time.en.md)

`os\time` · Named operations: 35.

### [Sensors](operators/sensor.en.md)

`sensor` · Named operations: 70.

### [Terminal](operators/ui-terminal.en.md)

`ui\terminal` · Named operations: 156.

<a id="c-adapter-use"></a>
<a id="adapter-use"></a>
## Calling through adapters

A method name in a list links to its definition in the file from the Adapters column. The reader opens the source at the corresponding line. Each list starts with argument explanations: what to pass, where results are written and which units sizes use.

Adapters are stored in `.lm2` files, with one tree per top-level package. Within a library, methods with identical complete argument and result declarations share DATA. For example, the body `math\sdl\double\x\sqrt` is available through the typed name `math\sdl\sqrt`; `math\sqrt` selects the default implementation. Choose another library explicitly with `math\cephes\sqrt`. Method lists open callable declarations beside their shared argument and result fields. The Adapters column opens the library group in the appropriate package.

Tables retain native parameter names. An adapter that converts arguments adds the `arg_` prefix: for example, `key` becomes `arg_key`, and `arg1` becomes `arg_arg1`. Direct scalar adapters retain names without this prefix. Where the original declaration supplies only types, the meaning of `arg1`, `arg2` and later positions is explained for the specific method. Each field's type in the shared DATA defines the argument's LMX representation.

An adapter that converts arguments also takes `context`, the prepared call environment with selected conversions and resources. A native function's own `ctx` or `context` parameter is passed separately as `arg_ctx` or `arg_context`. This adapter returns `BridgeData\CallResult`: `ok` reports adapter success, `value` contains the function's return value and `error` describes a failure. Native output parameters write to the supplied result destinations.

In the examples, `package\library\prepared\method` takes a prepared `CallRequest` containing `context` and an `arguments` array. Direct scalar adapters use their published names, take their declared arguments and return the result directly. Keep buffers, resources and callbacks alive for the duration specified by the method; provide the required storage for output buffers beforehand.

[Adapter contracts](../docs/core_catalog/CATALOG_FORMAT.ru.md) · [Examples and request layout](../docs/core_catalog/help/FORMAT.md) · [Standard-method catalog](../docs/core_catalog/core/inventory.lmx)

<a id="adapter-examples"></a>
## Adapter examples in LMX

### Signatures and calls

- [Calling `lmx_sobol_i4_bit_hi1` through a named signature](../docs/core_catalog/signatures/examples/usage.lm2#L5)
- [Calling `genann_act_linear` with a `BridgeData\CallResult` result](../docs/core_catalog/signatures/examples/usage.lm2#L12)

### Callbacks

- [Binding `LinearActivation\apply` to the `genann_actfun` signature](../docs/core_catalog/signatures/examples/usage.lm2#L32)
- [Creating a callback adapter for `genann_actfun`](../docs/core_catalog/signatures/examples/usage.lm2#L53)
- [Creating an adapter with `CallbackFrame`](../docs/core_catalog/signatures/examples/usage.lm2#L78)
- [Retrieving allocation and deallocation functions through `json_get_alloc_funcs`](../docs/core_catalog/signatures/examples/callback_cells.lm2#L4)

### Mathematics

- [Matrix multiplication through `MatrixNativePrepared\liquidFloatMul`](../docs/core_catalog/signatures/examples/usage.lm2#L42)
- [A `sqrt` wrapper: argument validation and handling `NumericDomain`](../docs/core_catalog/core/wrapper_examples.lm2#L6)

### Graph catalog

- [Saving a graph in a SQLite catalog](../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L4)
- [Saving a graph parsed from LMX text in a SQLite catalog](../docs/core_catalog/sqlite_catalog/examples/catalogue_adapters.lm2#L16)

[Document catalog](catalog.en.md)
