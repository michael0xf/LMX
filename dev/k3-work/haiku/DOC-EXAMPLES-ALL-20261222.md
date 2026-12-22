# DOC-EXAMPLES-ALL-20261222

Haiku, 22 December 2026. The ```lmx blocks of every `html/**/*.en.md` page that holds them, except `html/LMX_grammar.en.md` and `html/LMX_semantics.en.md`, which are in `DOC-EXAMPLES-20261222.md`. The same checker as `check_doc_examples` answers every block (`tools/lmx_dev/doc_examples.check`, the native kernel-3 parser). Nothing is changed: no page and no block. The state of the checker: fresh, binary sha256 7a4b89fb1e6a, source commit b62c4a4bc0c3691f8435b5bcc911d76a69bdd77a, built 2026-12-22T09:36:12.

«Not written yet, listed» means the message is a row of `lmx-dev/kernel-3/tests/not-written.lm2`; «NOT listed» is a message that the list does not hold. «Meant as an error» is judged by the sentence before the block: yes where it holds an error word, else no. The last column is the page's own first line that names another language or an old notation, if there is one.

Pages: 89; blocks: 297; accepted 293; not written yet, listed 1; not written yet, NOT listed 3; refused 0; unavailable 0.

Pages whose title or opening paragraph names another language or an old notation: `html/reading/json.en.md`.

## 1. Pages (largest first)

| page | bytes | blocks | accepted | not written, listed | not written, NOT listed | refused | body lines using a marker word | the page's title | the page's opening paragraph |
|---|---|---|---|---|---|---|---|---|---|
| `html/reading/graphics-pipeline.en.md` | 1416636 | 3 | 3 | 0 | 0 | 0 | 0 | How geometry moves through a graphics pipeline to the screen | A scene file stores object coordinates, while a screen needs the colours of pixels, its individual image elements. A graphics pipeline is the sequence of stages connecting these representations. Foll… |
| `html/reading/fourier.en.md` | 1052766 | 3 | 3 | 0 | 0 | 0 | 0 | How frequency and scale reveal the structure of a signal | A sound graph shows one complicated wave, although the ear may distinguish several notes. A spectrum, a frequency-based signal representation, helps examine those components separately. It answers a … |
| `html/reading/gui.en.md` | 1018815 | 3 | 3 | 0 | 0 | 0 | 0 | How windows, controls and input devices connect people to programs | Pressing a button should produce a clear action whether it was selected with a mouse, keyboard or finger. A GUI, or graphical user interface, is a visual way to interact with a program; it connects a… |
| `html/reading/vectors-transforms.en.md` | 888179 | 3 | 3 | 0 | 0 | 0 | 2 | How vectors, matrices and scene files describe objects in space | Imagine a character moving from one point to another. A vector describes the displacement by numerical components: how far to move along each axis. The same three numbers might describe a position or… |
| `html/reading/scientific-arrays.en.md` | 718142 | 3 | 3 | 0 | 0 | 0 | 0 | How scientific datasets keep large arrays together with their meaning | A million temperature readings reveal little without location, time and units. A scientific dataset is a body of scientific data together with its description; it must preserve both the numbers and t… |
| `html/reading/binary-messages.en.md` | 698638 | 3 | 3 | 0 | 0 | 0 | 0 | How compact binary messages carry records and arrays | A sensor sends a thousand records with the same structure. Long field names need not be repeated if sender and receiver agree on a representation. A compact record must still make clear where one val… |
| `html/reading/neural-networks.en.md` | 605726 | 3 | 3 | 0 | 0 | 0 | 0 | How tensors, layers and learning turn examples into neural-network answers | A neural network is a network of numerical computations whose parameters can be fitted from examples. Inputs might represent images, measurements or text; outputs might be estimates, categories or ot… |
| `html/reading/html-dom.en.md` | 520357 | 3 | 3 | 0 | 0 | 0 | 2 | How markup, document trees and styles create a web page | One article can fill a wide screen, fit a narrow phone column or be read aloud. HTML (Hypertext Markup Language) describes the roles of its parts so that these ways of reading can share one structure. |
| `html/reading/filters.en.md` | 487803 | 3 | 3 | 0 | 0 | 0 | 0 | How filtering and resampling reshape signals and control unwanted components | When neighbouring measurements fluctuate rapidly, smoothing may help. A digital filter is a rule for processing a sequence of samples, individual signal measurements, to change selected properties. S… |
| `html/reading/compression.en.md` | 478106 | 3 | 3 | 0 | 0 | 0 | 0 | How repetition and probability help compress data | Ten identical lines need not be stored ten times: one line and indications of where it repeats may suffice. Compression makes a representation smaller by using patterns like these. First decide wheth… |
| `html/reading/document-database.en.md` | 476061 | 3 | 3 | 0 | 0 | 0 | 0 | How document databases store and query flexible records | One book has a translator, another belongs to a series, and a third has a list of editions. A document database stores these records as documents, collections of named fields that can contain nested … |
| `html/reading/pixels.en.md` | 409004 | 3 | 3 | 0 | 0 | 0 | 0 | How pixels, colour and file formats form a digital image | Enlarge a photograph far enough and a smooth edge becomes a coloured staircase. Its steps are pixels, the individual elements of a digital image. A raster image stores them as a rectangular grid of v… |
| `html/reading/xml.en.md` | 393372 | 3 | 3 | 0 | 0 | 0 | 0 | How XML stores a document tree and lets you select its parts | A book has chapters, paragraphs and emphasized words inside sentences. XML (Extensible Markup Language) is a markup language that preserves this structure with named parts. One representation can ser… |
| `html/reading/floating-point.en.md` | 379073 | 3 | 3 | 0 | 0 | 0 | 0 | How binary, decimal and fixed-point numbers limit precision | Floating-point stores a number as significant digits and a scale, much like 1.25 × 10³. This accommodates widely different magnitudes in little memory. The convenience comes with gaps between numbers… |
| `html/operators/image-gpu--textures-01.en.md` | 375080 | 1 | 1 | 0 | 0 | 0 | 0 | Textures, images and samplers — 1 | Textures, images and samplers — the SDL 3 library. |
| `html/reading/maps-hashes.en.md` | 365574 | 3 | 3 | 0 | 0 | 0 | 0 | How keys, hash tables and hashes help find values | A game scene contains thousands of objects. Finding the north gate is easier by name than by rereading the whole scene. That question needs an association between a name and its object record. |
| `html/reading/digital-audio.en.md` | 341330 | 3 | 3 | 0 | 0 | 0 | 0 | How sound becomes samples, channels and buffers | A sound wave changes continuously, while a computer stores a finite series of numbers. Digital audio represents sound with such numbers, measuring a signal at equal time intervals. One measurement is… |
| `html/operators/image-gpu--vertices-01.en.md` | 335704 | 1 | 1 | 0 | 0 | 0 | 0 | Vertices and attributes — 1 | Vertices and attributes — the SDL 3 and Sokol libraries. |
| `html/operators/image-gpu--drawing-01.en.md` | 317420 | 1 | 1 | 0 | 0 | 0 | 0 | Drawing and dispatch — 1 | Drawing and dispatch — the SDL 3 and Sokol libraries. |
| `html/reading/unicode-text.en.md` | 309081 | 3 | 3 | 0 | 0 | 0 | 0 | Why a character, a byte and a visible letter have different lengths | The screen shows one letter é, while a program may count one text unit, two numeric codes or three bytes. All can describe the same spelling when e and its accent are stored separately. Each layer is… |
| `html/operators/math.en.md` | 308006 | 2 | 2 | 0 | 0 | 0 | 0 | Mathematical operators | Mathematical operators — the Cephes, Embedded Artistry libc, SDL 3 and stb libraries. |
| `html/reading/sockets.en.md` | 292531 | 3 | 3 | 0 | 0 | 0 | 0 | How sockets and packets carry bytes between programs | Two programs want to exchange messages across a network. A socket is a communication endpoint created by the operating system: a program uses it to send data or read what has arrived. Let us follow a… |
| `html/reading/ssh-files.en.md` | 291905 | 3 | 3 | 0 | 0 | 0 | 0 | How secure connections authenticate peers and carry data | We want to read a file on a remote machine and establish that we are talking to the intended machine. SSH, Secure Shell, protects the connection; SFTP, the SSH File Transfer Protocol, defines file an… |
| `html/operators/seq.en.md` | 288293 | 2 | 1 | 0 | 1 | 0 | 0 | Sequences | Sequences — the Apache APR, Apache APR-util, Embedded Artistry libc, gb, klib, netCDF, SDL 3, stb and STC libraries. |
| `html/reading/random-sampling.en.md` | 272259 | 3 | 3 | 0 | 0 | 0 | 0 | How random and low-discrepancy sequences explore possible outcomes | A pseudorandom number generator, or PRNG, computes a sequence with selected random-like properties. A seed is an input used to initialize its state and repeat an experiment. This is especially useful… |
| `html/reading/portable-c.en.md` | 268318 | 3 | 3 | 0 | 0 | 0 | 0 | What the standard library provides and how programs stay portable | A small program measures a string on a laptop, then moves to another system. What preserves its meaning when the library has different code inside? Start with the promises a library makes to its call… |
| `html/reading/sql.en.md` | 264826 | 3 | 3 | 0 | 0 | 0 | 0 | How tables, queries and transactions organise a reliable database | An order both reduces stock and increases the purchase total. A database, a system for storing and coordinating changes to data, needs to preserve both actions together. SQL, Structured Query Languag… |
| `html/operators/image-gpu--shaders-02.en.md` | 264405 | 1 | 1 | 0 | 0 | 0 | 0 | Shaders, programs and uniforms — 2 | Shaders, programs and uniforms — the SDL 3 and Sokol libraries. |
| `html/reading/arrays-lists.en.md` | 243452 | 3 | 3 | 0 | 0 | 0 | 0 | How sequences, trees and searches organise a collection | A passenger queue, a shelf of numbered boxes and a folder tree organize collections in three ways. One needs the next passenger, another box number 17, and the third the contents of a chosen folder. … |
| `html/reading/audio-formats.en.md` | 216227 | 3 | 3 | 0 | 0 | 0 | 1 | How audio codecs and containers preserve and reconstruct sound | An audio file must communicate not only numbers but how to read them. An audio codec specifies rules for encoding and reconstructing sound. A container stores streams, sequences of data, with descrip… |
| `html/reading/modems.en.md` | 213951 | 3 | 3 | 0 | 0 | 0 | 0 | How messages travel through noisy channels and are recovered | The message `LMX` is stored as bytes, but bytes themselves do not fly through the air. A modem performs modulation, turning data into distinguishable signal changes, and demodulation, recovering data… |
| `html/reading/big-integers.en.md` | 212285 | 3 | 3 | 0 | 0 | 0 | 0 | How large integers and modular arithmetic extend machine-word calculations | A big integer is an integer for which a library stores as many digits as needed. An ordinary integer has a fixed width, such as 64 bits. A big integer extends its representation across several parts,… |
| `html/reading/encryption.en.md` | 197873 | 3 | 3 | 0 | 0 | 0 | 0 | How encryption protects messages and why nonces matter | A message crosses a network operated by others. Encryption transforms its contents using a key to keep them confidential. A complete exchange must also verify the received message’s authenticity and … |
| `html/operators/image.en.md` | 194658 | 1 | 1 | 0 | 0 | 0 | 0 | Images | Images — the cute_png, gifdec, jo_gif, LibNSBMP, LibNSGIF, libspng, libwebp, LodePNG, msf_gif, NanoJPEG, Olive.c, QOI, SDL 3, stb, TJpgDec and tPNG libraries. |
| `html/reading/video-frames.en.md` | 193086 | 3 | 3 | 0 | 0 | 0 | 0 | How frames, a codec and timestamps create moving pictures | A small planet rolls across the screen. A player, a video-playback program, must prepare the images and present each at its intended moment. It reads file bytes, reconstructs frames—the sequence’s in… |
| `html/reading/pdf-print.en.md` | 186664 | 3 | 3 | 0 | 0 | 0 | 0 | How PDF preserves the arrangement of text and pictures on a page | On another computer, a poster should retain its labels, drawings and page numbers. PDF (Portable Document Format) describes layout, the placement of page contents. That placement can be reproduced se… |
| `html/reading/files-paths.en.md` | 186107 | 3 | 3 | 0 | 0 | 0 | 0 | How files, directories and storage media preserve program data | The name “savegame” seems simple until another folder, a second process and power loss during writing enter the picture. A filesystem manages files and directories, connecting their names to stored d… |
| `html/operators/image-gpu--buffers.en.md` | 185487 | 1 | 1 | 0 | 0 | 0 | 0 | Buffers and data transfer | Buffers and data transfer — the SDL 3 and Sokol libraries. |
| `html/operators/image-gpu--transforms.en.md` | 156816 | 1 | 1 | 0 | 0 | 0 | 0 | Coordinates and transformations | Coordinates and transformations — the SDL 3 and Sokol libraries. |
| `html/reading/key-value.en.md` | 154367 | 3 | 3 | 0 | 0 | 0 | 0 | How a key-value store finds data by name | Given a ticket number, retrieve its record. A key–value store associates a key, the lookup identifier, with a value, the stored data, making this its central operation. We move from that direct acces… |
| `html/operators/types.en.md` | 151950 | 1 | 1 | 0 | 0 | 0 | 0 | Types and declarations | The table connects the LMX types in method declarations with their exact C declarations. An **adapter** is an LMX method that passes arguments to an external library function. Each C source link is f… |
| `html/reading/events-async.en.md` | 147833 | 3 | 3 | 0 | 0 | 0 | 0 | How event loops keep programs responsive while operations wait | While an image downloads, the window should still respond to the mouse. Waiting for a result can be separated from actions ready to run now. Downloading then becomes a sequence of short steps, with o… |
| `html/reading/threads-locks.en.md` | 147690 | 3 | 3 | 0 | 0 | 0 | 0 | How threads share work and coordinate access to data | Two workers each add one to a shared counter whose value is 5. Each reads 5, adds one and writes 6. One increment is lost even though the individual actions look correct. Understanding why requires f… |
| `html/reading/http.en.md` | 137460 | 3 | 3 | 0 | 0 | 0 | 0 | How clients and servers exchange HTTP requests and responses | Following a link becomes a request for a resource. HTTP, the Hypertext Transfer Protocol, defines a common language for this exchange: a client, the program sending a request, contacts a server, the … |
| `html/reading/mqtt.en.md` | 124966 | 3 | 3 | 0 | 0 | 0 | 0 | How publish-subscribe messaging connects devices through topics | A sensor reports temperature without listing every display interested in it. MQTT is a messaging protocol using publish–subscribe: some participants publish data while others subscribe to topics of i… |
| `html/operators/image--colors.en.md` | 118114 | 1 | 1 | 0 | 0 | 0 | 0 | Colors, palettes and pixel formats | Colors, palettes and pixel formats — the cute_png, libwebp, LodePNG, NanoJPEG, Olive.c, SDL 3, stb and tPNG libraries. |
| `html/reading/names-addresses.en.md` | 116954 | 3 | 3 | 0 | 0 | 0 | 0 | How DNS turns names into addresses and discovers nearby devices | The name `example.org` is easy to copy and remember. DNS, the Domain Name System, is a distributed system of records that retrieves networking information by such a name. To understand the path to a … |
| `html/reading/integration.en.md` | 115182 | 3 | 3 | 0 | 0 | 0 | 0 | How sampling points approximate areas and multidimensional integrals | Numerical integration approximately combines many small contributions into one quantity. Speed accumulates into distance, power into energy, and probability density into probability. The area under a… |
| `html/reading/hash-authentication.en.md` | 114151 | 3 | 3 | 0 | 0 | 0 | 0 | How cryptographic hashes differ from message authentication codes | A file can have a fingerprint, a short value computed from its contents. Authenticating a message with a secret key requires a different contract. We separate hashing, MACs and result verification so… |
| `html/reading/terminal.en.md` | 109713 | 3 | 3 | 0 | 0 | 0 | 0 | How terminals converse with programs through text and commands | A text window can accept commands, display answers or show a continuously updated table. A terminal provides this interaction; a modern terminal emulator, a program reproducing that behaviour, stores… |
| `html/LMX_semantics_guide.en.md` | 105285 | 63 | 60 | 1 | 2 | 0 | 2 | Lingvamyxa (LMX): semantics through examples | What happens when you read `f(5)`? In data you can store the form intact. In a program body it calls a method named `f`. To follow `5` all the way to the result, start with where a value lives and ho… |
| `html/reading/barcodes.en.md` | 102401 | 3 | 3 | 0 | 0 | 0 | 0 | How a square barcode stores a message in light and dark cells | A camera sees a pattern, and an application obtains a message. A barcode is a graphical representation of data for machine reading that makes this transition possible. In a two-dimensional code, ligh… |
| `html/reading/checksums.en.md` | 98162 | 3 | 3 | 0 | 0 | 0 | 0 | How checksums help detect damaged data | A file arrives with the correct length, but one bit, a binary digit, changed on the way. A checksum is a short check value computed from the data that helps detect such corruption. Its usefulness dep… |
| `html/reading/fonts.en.md` | 97625 | 3 | 3 | 0 | 0 | 0 | 0 | How fonts turn characters into shapes and lines on the screen | A string in memory is not yet a line on a page. A font stores text shapes and rules; a glyph is one particular drawable form. Shaping turns a sequence of characters into suitable glyphs and determine… |
| `html/reading/jit-executables.en.md` | 97423 | 3 | 3 | 0 | 0 | 0 | 0 | How source operations become executable machine code | A calculator receives an expression that did not exist when the program was built. An interpreter, a program that executes operations step by step, can handle it directly. Another route prepares mach… |
| `html/reading/patterns-parsing.en.md` | 95614 | 3 | 3 | 0 | 0 | 0 | 2 | How text patterns and parsers recognise structure | A log needs an order number located, while an expression needs its parentheses understood. The first task finds a matching text fragment; the second reconstructs relationships between its parts. They… |
| `html/reading/spatial-index.en.md` | 94794 | 3 | 3 | 0 | 0 | 0 | 0 | How spatial grids and trees find nearby objects | A spatial index organizes objects by position so each query need not scan the whole map. It first identifies relevant regions, then checks objects inside them. This is useful for a geographic map, a … |
| `html/reading/configuration.en.md` | 92704 | 3 | 3 | 0 | 0 | 0 | 0 | How configuration files stay readable to people and programs | A game can become quieter without rebuilding it: change a setting. Both the person and the program must understand its name and value in the same way. A good configuration file helps expose mistakes … |
| `html/reading/sensor-fusion.en.md` | 92612 | 3 | 3 | 0 | 0 | 0 | 0 | How noisy measurements combine into a better state estimate | A sensor turns a physical observation into a signal. Sensor fusion combines such observations into an estimate of state: position, velocity or orientation. Different sources complement one another wh… |
| `html/reading/json.en.md` | 85272 | 3 | 3 | 0 | 0 | 0 | 1 | How JSON represents nested data as readable text | A character list must travel from an editor to a game. JSON (JavaScript Object Notation), a text format for storing and exchanging structured data, puts names, properties and nested collections in a … |
| `html/reading/public-key.en.md` | 80546 | 3 | 3 | 0 | 0 | 0 | 0 | How public keys establish shared secrets and verify signatures | A public key is the shareable part of a key pair; the private key, its secret counterpart, stays with the owner. The pair is used under different contracts for agreeing on a secret, verifying signatu… |
| `html/reading/astronomy.en.md` | 80343 | 3 | 3 | 0 | 0 | 0 | 0 | How time, coordinates and models describe the sky and satellite motion | Astrometry, the measurement of celestial positions, connects observation with computation. Finding a star’s direction or a satellite’s position requires more than its name: we need a time, an observe… |
| `html/reading/memory.en.md` | 79062 | 3 | 3 | 0 | 0 | 0 | 0 | How a program allocates memory and releases it after use | A tree has disappeared from the game world, but the impact sound and rendering queue still refer to its model. Its memory can be released only after the last such use. This small story joins two ques… |
| `html/reading/geodata.en.md` | 77212 | 3 | 3 | 0 | 0 | 0 | 0 | How geographic data connects object shapes with attributes | A geographic information system, or GIS, connects object locations with their descriptions. A road is more than a line on a map: it has a name, a type and other properties. Linking shape and descript… |
| `html/reading/archives.en.md` | 76530 | 3 | 3 | 0 | 0 | 0 | 0 | How archives package many files and recover them again | A folder of pictures, sounds and a game description needs to travel as one file. An archive packages separate entries with their names and contents, keeping the collection together. We will follow ho… |
| `html/reading/collisions.en.md` | 75183 | 3 | 3 | 0 | 0 | 0 | 0 | How programs detect shape intersections and triangulate contours | A ball is moving towards a wall. Before stopping it or calculating a bounce, the program must determine whether their shapes meet. This is collision detection, the task of finding intersections. In a… |
| `html/reading/elementary-functions.en.md` | 71024 | 3 | 3 | 0 | 0 | 0 | 0 | How powers, roots and trigonometry connect numerical quantities | Elementary functions connect familiar quantities: powers describe scale, exponentials describe growth, and sine and cosine locate points on a circle. We will first connect these relationships with th… |
| `html/reading/fieldbus.en.md` | 63555 | 3 | 3 | 0 | 0 | 0 | 0 | How controllers exchange compact messages over a shared bus | Sensors and controllers exchange short messages: measure a temperature, activate a drive, report that a device is running. A fieldbus is a communication network between such devices. Receiving a numb… |
| `html/reading/geodesy.en.md` | 49286 | 3 | 3 | 0 | 0 | 0 | 0 | How to measure distances and directions on the Earth | Geodesy studies Earth’s shape and ways to locate positions on it. A geodesic is a surface curve whose sufficiently short segments are shortest paths between their endpoints. For a long route, drawing… |
| `html/reading/optimization.en.md` | 39855 | 3 | 3 | 0 | 0 | 0 | 0 | How optimisation fits parameters and reduces error step by step | Optimization searches for parameters that improve a chosen score. For example, an instrument supplies readings and we want to fit a relationship converting them into the measured quantity. The search… |
| `html/reading/splines.en.md` | 36614 | 3 | 3 | 0 | 0 | 0 | 0 | How control points shape a smooth spline curve | A spline is a curve assembled from joined pieces. Instead of specifying hundreds of positions along a line, we provide a smaller controlling structure and let a library compute intermediate positions… |
| `html/reading/raster-vector.en.md` | 36037 | 3 | 3 | 0 | 0 | 0 | 0 | How vector shapes turn into pixels on a screen | A circle can be stored in two ways: describe its centre and radius, or record the colours of the cells on which it is drawn. A vector representation stores the shape description; a raster image store… |
| `html/reading/spreadsheets.en.md` | 33871 | 3 | 3 | 0 | 0 | 0 | 0 | How spreadsheet files store cells, sheets and their relationships | A price changes in one cell, a grid position, and the order total is recalculated. A spreadsheet joins a data grid to dependencies between calculations. The document is a workbook; its worksheets are… |
| `html/reading/special-functions.en.md` | 33730 | 3 | 3 | 0 | 0 | 0 | 0 | Why numerical work needs special functions and where they appear | Special functions are named mathematical relationships that recur in related problems. Instead of starting a derivation afresh for every oscillation, distribution or transport process, we can recogni… |
| `html/reading/keys-randomness.en.md` | 29675 | 3 | 3 | 0 | 0 | 0 | 0 | Where keys come from and why security needs special randomness | Random dots in a picture and a secret key serve different purposes. A picture needs visible variation; a key needs a source intended for cryptographic use. We follow how to obtain the required bytes,… |
| `html/operators/image-hdf5.en.md` | 26005 | 1 | 1 | 0 | 0 | 0 | 0 | Images in HDF5 | Images in HDF5 — the HDF5 library. |
| `html/reading/music-synthesis.en.md` | 21443 | 3 | 3 | 0 | 0 | 0 | 0 | How MIDI messages and sound banks turn into audible music | A pressed key can trigger a piano, flute or imaginary instrument. MIDI, the Musical Instrument Digital Interface, communicates musical instructions: which note to start and when to release it. The so… |
| `html/reading/sprites.en.md` | 19344 | 3 | 3 | 0 | 0 | 0 | 2 | How sprites form animated scenes and are drawn in batches | A character can cross the screen without its artwork being drawn from scratch each time. A sprite is an individual two-dimensional picture placed in a larger scene. The program changes its position a… |
| `html/reading/base64.en.md` | 18683 | 3 | 3 | 0 | 0 | 0 | 0 | How binary data travels through a text-only channel | A text channel needs to carry a picture or another byte sequence. Base64 is an encoding, a reversible change of representation, that expresses the bytes through a limited set of printable characters.… |
| `html/reading/differential-equations.en.md` | 16961 | 3 | 3 | 0 | 0 | 0 | 0 | How numerical solvers follow a system from its rate of change | An ordinary differential equation, or ODE, specifies how a state changes instead of giving its whole trajectory in advance. The state might contain position and velocity, temperature or concentration… |
| `html/reading/embeddings.en.md` | 16144 | 3 | 3 | 0 | 0 | 0 | 0 | How vector representations help find similar words and objects | An embedding represents an object as a vector, an ordered collection of numbers. Words, sentences or images become points in a shared space where a chosen proximity measure helps find related objects… |
| `html/reading/tilemaps.en.md` | 15853 | 3 | 3 | 0 | 0 | 0 | 0 | How a tile map builds a game world from cells, layers and objects | A meadow on a game screen may contain hundreds of cells but only a few grass pictures. A tile map stores their arrangement as a map of reusable tiles, small graphical elements. A separate tileset con… |
| `html/reading/feedback-control.en.md` | 14570 | 3 | 3 | 0 | 0 | 0 | 0 | How feedback guides a system towards a target | Feedback measures the result of an action and compares it with a target. A heater, for example, receives a new command after the temperature is measured. A PID controller forms that command from the … |
| `html/reading/markdown.en.md` | 13089 | 3 | 3 | 0 | 0 | 0 | 0 | How lightweight markup helps write connected documents | A draft should remain understandable both in an editor and on its published page. Markdown represents document structure with familiar text marks, keeping the content readable before publication. The… |
| `html/operators/call.en.md` | 7226 | 1 | 1 | 0 | 0 | 0 | 0 | Calls and method composition | Group: `call`. |
| `html/operators/graph.en.md` | 7215 | 1 | 1 | 0 | 0 | 0 | 0 | Structures and graph | Group: `graph`. |
| `html/introduction.en.md` | 6548 | 2 | 2 | 0 | 0 | 0 | 2 |  | The **runtime** is the environment that executes a program and holds its working state. In LMX it supports **persistence**: the current state can be saved and later restored. Converting that state to… |
| `html/operators/sys.en.md` | 6131 | 2 | 2 | 0 | 0 | 0 | 3 | System operators | The `sys\` group contains methods for inspecting, changing, checking and executing the graph. Below, S denotes a supplied Array or Structure reference; a whole named Structure is passed as `@S`. |
| `html/operators/archive.en.md` | 1579 | 1 | 1 | 0 | 0 | 0 | 0 | Archives and compression | Archives and compression — the heatshrink, LZ4, LZMA SDK, microtar, miniz, MiniZip, xxHash, zip, zlib and Zstandard libraries. |

## 2. Refusals and forms not written yet, grouped by message

| kind | message | blocks | pages | example (file:line) |
|---|---|---|---|---|
| not written yet | form not written yet: a quoted text glued to what follows it | 3 | 2 | `html/operators/seq.en.md:5347` |
| not written yet | form not written yet: a word glued after a closing bracket | 1 | 1 | `html/LMX_semantics_guide.en.md:453` |

## 3. Every block, in page order (largest page first)

| block (file:line of its first line) | first line | answer | place in the block | message | meant as an error | sentence before the block |
|---|---|---|---|---|---|---|
| `html/reading/graphics-pipeline.en.md:1836` | `mesh :@image.scene\fast_obj\fastObjMesh image.scene\fast_obj_read("triangle.obj")` | accepted |  |  |  |  |
| `html/reading/graphics-pipeline.en.md:1873` | `Standard\assert(image.scene\cgltf_parse(@options, @json[0], Standard\strlen(@json[0]), @d…` | accepted |  |  |  |  |
| `html/reading/graphics-pipeline.en.md:1911` | `math.linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)` | accepted |  |  |  |  |
| `html/reading/fourier.en.md:1517` | `math.transform\kissfft\kiss_fftr_cfg:` | accepted |  |  |  |  |
| `html/reading/fourier.en.md:1559` | `math.transform\kiss_fftri(inverse @spectrum[0] @restored[0])` | accepted |  |  |  |  |
| `html/reading/fourier.en.md:1589` | `wave :math.transform\wavelib\wave_object math.transform\wave_init("haar")` | accepted |  |  |  |  |
| `html/reading/gui.en.md:2303` | `context :ui.microui\mu_Context` | accepted |  |  |  |  |
| `html/reading/gui.en.md:2357` | `memory :[32]char` | accepted |  |  |  |  |
| `html/reading/gui.en.md:2394` | `original :int ui.tinyfiledialogs\tinyfd_getGlobalInt("tinyfd_forceConsole")` | accepted |  |  |  |  |
| `html/reading/vectors-transforms.en.md:862` | `math.linear\linmath\vec3_sub(difference target start)` | accepted |  |  |  |  |
| `html/reading/vectors-transforms.en.md:903` | `math.linear\linmath\vec3_sub(ab b a)` | accepted |  |  |  |  |
| `html/reading/vectors-transforms.en.md:939` | `rotation :math.linear\linmath\quat [0.0, 0.0, 0.0, 1.0]` | accepted |  |  |  |  |
| `html/reading/scientific-arrays.en.md:203` | `file_id :int 0` | accepted |  |  |  |  |
| `html/reading/scientific-arrays.en.md:225` | `file_id :int` | accepted |  |  |  |  |
| `html/reading/scientific-arrays.en.md:265` | `file_id :int 0` | accepted |  |  |  |  |
| `html/reading/binary-messages.en.md:1453` | `file :@Standard\File Standard\tmpfile()` | accepted |  |  |  |  |
| `html/reading/binary-messages.en.md:1474` | `file :@Standard\File Standard\tmpfile()` | accepted |  |  |  |  |
| `html/reading/binary-messages.en.md:1517` | `file :@Standard\File Standard\tmpfile()` | accepted |  |  |  |  |
| `html/reading/neural-networks.en.md:1337` | `net\layers[1]\neurons[0]\weights[0] := 2` | accepted |  |  |  |  |
| `html/reading/neural-networks.en.md:1378` | `prediction :@double ml.genann_run(network @input[0])` | accepted |  |  |  |  |
| `html/reading/neural-networks.en.md:1422` | `Standard\assert(ml.nnabla\allocate_relu_local_context(@operation) = NnablaNative.success(…` | accepted |  |  |  |  |
| `html/reading/html-dom.en.md:707` | `source :[]char "<ul><li>Io<li>Europa</ul>\0"` | accepted |  |  |  |  |
| `html/reading/html-dom.en.md:726` | `tagName :[]char "li\0"` | accepted |  |  |  |  |
| `html/reading/html-dom.en.md:749` | `source :[]char "<ul><li>Io<li>Europa</ul>\0"` | accepted |  |  |  |  |
| `html/reading/filters.en.md:345` | `[3]float:` | accepted |  |  |  |  |
| `html/reading/filters.en.md:390` | `expected :[4]float [1.0, 1.0, 1.0, -3.0]` | accepted |  |  |  |  |
| `html/reading/filters.en.md:436` | `Standard\assert(audio.miniaudio\ma_audio_buffer_ref_seek_to_pcm_frame(@buffer 3) = Miniau…` | accepted |  |  |  |  |
| `html/reading/compression.en.md:979` | `capacity :int archive.lz4\compressBound(input_size)` | accepted |  |  |  |  |
| `html/reading/compression.en.md:997` | `compressed_size :int archive.lz4\compress_default(source compressed source_size capacity)` | accepted |  |  |  |  |
| `html/reading/compression.en.md:1035` | `restored_size :int archive.lz4\decompress_safe(compressed restored compressed_size restor…` | accepted |  |  |  |  |
| `html/reading/document-database.en.md:549` | `db.document\mongo_c_driver\mongoc_init()` | accepted |  |  |  |  |
| `html/reading/document-database.en.md:573` | `documentOut :@document.bson\mongo_c_driver\bson_t` | accepted |  |  |  |  |
| `html/reading/document-database.en.md:602` | `error :document.bson\mongo_c_driver\bson_error_t` | accepted |  |  |  |  |
| `html/reading/pixels.en.md:818` | `encoded :@ image.qoi\qoi_encode(@pixels[0] @format @size)` | accepted |  |  |  |  |
| `html/reading/pixels.en.md:855` | `error := image.lodepng_decode32(@rgba @width @height png size)` | accepted |  |  |  |  |
| `html/reading/pixels.en.md:889` | `pixels :[12]uint` | accepted |  |  |  |  |
| `html/reading/xml.en.md:150` | `source :[]char "<sky><moon name=\"Io\"/></sky>\0"` | accepted |  |  |  |  |
| `html/reading/xml.en.md:171` | `source :[]char "<sky><moon name=\"Io\"/></sky>\0"` | accepted |  |  |  |  |
| `html/reading/xml.en.md:206` | `source :[]char "<sky><moon name=\"Io\"/></sky>\0"` | accepted |  |  |  |  |
| `html/reading/floating-point.en.md:499` | `a\v := 0x3ff0000000000000` | accepted |  |  |  |  |
| `html/reading/floating-point.en.md:538` | `stored :uint16_t number.float\fp16_ieee_from_fp32_value(1.5)` | accepted |  |  |  |  |
| `html/reading/floating-point.en.md:574` | `number.decimal\decContextDefault(@ctx DecNumberNative.decimal64Context())` | accepted |  |  |  |  |
| `html/operators/image-gpu--textures-01.en.md:23` | `TextureRow:` | accepted |  |  |  |  |
| `html/reading/maps-hashes.en.md:876` | `data :[]uchar [97 98 99]` | accepted |  |  |  |  |
| `html/reading/maps-hashes.en.md:895` | `state :@hash.xxhash_modern\XXH32_state_t hash.xxhash_modern\XXH32_createState()` | accepted |  |  |  |  |
| `html/reading/maps-hashes.en.md:922` | `state :@hash.xxhash_modern\XXH32_state_t hash.xxhash_modern\XXH32_createState()` | accepted |  |  |  |  |
| `html/reading/digital-audio.en.md:367` | `Standard\assert(audio.dr_wav\drwav_init_memory_write(@writer @bytes @size @format 0))` | accepted |  |  |  |  |
| `html/reading/digital-audio.en.md:406` | `samples :[]short [10 20 30 40]` | accepted |  |  |  |  |
| `html/reading/digital-audio.en.md:440` | `samples :[]float [-1.0, -0.5, 0.0, 0.5, 1.0]` | accepted |  |  |  |  |
| `html/operators/image-gpu--vertices-01.en.md:24` | `Vertices:` | accepted |  |  |  |  |
| `html/operators/image-gpu--drawing-01.en.md:24` | `DispatchSize:` | accepted |  |  |  |  |
| `html/reading/unicode-text.en.md:775` | `accentBytes :[]char [65 204 129 0]` | accepted |  |  |  |  |
| `html/reading/unicode-text.en.md:795` | `accentBytes :[]char [65 204 129 0]` | accepted |  |  |  |  |
| `html/reading/unicode-text.en.md:823` | `accentBytes :[]char [65 204 129 0]` | accepted |  |  |  |  |
| `html/operators/math.en.md:32` | `L2:` | accepted |  |  |  |  |
| `html/operators/math.en.md:6366` | `int: normal := 2 + 3 * 4, sequential := linear(2 + 3 * 4)` | accepted |  |  |  |  |
| `html/reading/sockets.en.md:528` | `net.enet\enet_initialize()` | accepted |  |  |  |  |
| `html/reading/sockets.en.md:548` | `payload :[]uchar [80 73 78 71]` | accepted |  |  |  |  |
| `html/reading/sockets.en.md:581` | `payload :[]uchar [80 73 78 71]` | accepted |  |  |  |  |
| `html/reading/ssh-files.en.md:316` | `buffer :[1024]char` | accepted |  |  |  |  |
| `html/reading/ssh-files.en.md:335` | `payload :[]char "hello"` | accepted |  |  |  |  |
| `html/reading/ssh-files.en.md:368` | `net.ssh\libssh2\sftp_close_handle(handle)` | accepted |  |  |  |  |
| `html/operators/seq.en.md:33` | `OrderLine:` | accepted |  |  |  |  |
| `html/operators/seq.en.md:5347` | `ScalarFill:` | not written yet, NOT listed | 5350:23 | form not written yet: a quoted text glued to what follows it | no | each corresponding extent must equal the destination extent or be 1. |
| `html/reading/random-sampling.en.md:609` | `random.pcg_setseq_64_srandom_r(@generator 42 54)` | accepted |  |  |  |  |
| `html/reading/random-sampling.en.md:642` | `random.pcg_setseq_64_srandom_r(@first 42 54)` | accepted |  |  |  |  |
| `html/reading/random-sampling.en.md:689` | `i :int 0` | accepted |  |  |  |  |
| `html/reading/portable-c.en.md:416` | `word :[]char "orbit"` | accepted |  |  |  |  |
| `html/reading/portable-c.en.md:435` | `buffer :[]char "ABCDE"` | accepted |  |  |  |  |
| `html/reading/portable-c.en.md:460` | `first :[]char "orbit"` | accepted |  |  |  |  |
| `html/reading/sql.en.md:508` | `connection :@db.sql\sqlite3\sqlite3 0` | accepted |  |  |  |  |
| `html/reading/sql.en.md:531` | `connection :@db.sql\sqlite3\sqlite3 0` | accepted |  |  |  |  |
| `html/reading/sql.en.md:569` | `connection :@db.sql\sqlite3\sqlite3 0` | accepted |  |  |  |  |
| `html/operators/image-gpu--shaders-02.en.md:24` | `FrameParameters:` | accepted |  |  |  |  |
| `html/reading/arrays-lists.en.md:560` | `sourceText :[]char "banana"` | accepted |  |  |  |  |
| `html/reading/arrays-lists.en.md:580` | `sourceText :[]char "banana"` | accepted |  |  |  |  |
| `html/reading/arrays-lists.en.md:609` | `sourceText :[]char "banana"` | accepted |  |  |  |  |
| `html/reading/audio-formats.en.md:661` | `Standard\assert(audio.dr_wav\drwav_init_memory_write(@writer @bytes @size @format 0))` | accepted |  |  |  |  |
| `html/reading/audio-formats.en.md:700` | `decoder :@audio.dr_flac\drflac audio.dr_flac\drflac_open_memory(@(SystemsFixtures\flac[0]…` | accepted |  |  |  |  |
| `html/reading/audio-formats.en.md:739` | `samples :[]float [-1.0, -0.5, 0.0, 0.5, 1.0]` | accepted |  |  |  |  |
| `html/reading/modems.en.md:432` | `encoder :@audio.modem\quiet\quiet_encoder audio.modem\quiet_encoder_create(eo 44100)` | accepted |  |  |  |  |
| `html/reading/modems.en.md:474` | `audio.modem\quiet_decoder_flush(decoder)` | accepted |  |  |  |  |
| `html/reading/modems.en.md:509` | `Standard\assert(code.channel\libcorrect\correct_reed_solomon_encode(codec @message[0] 247…` | accepted |  |  |  |  |
| `html/reading/big-integers.en.md:418` | `value :number.bigint\libtommath\mp_int` | accepted |  |  |  |  |
| `html/reading/big-integers.en.md:456` | `Standard\assert(number.bigint\mp_rat_set_value(a 1 6) = ImathNative.okay())` | accepted |  |  |  |  |
| `html/reading/big-integers.en.md:497` | `Standard\assert(number.bigint\op_2expt(@value 100) = LibTomMathNative.okay())` | accepted |  |  |  |  |
| `html/reading/encryption.en.md:199` | `key :[32]uint8_t` | accepted |  |  |  |  |
| `html/reading/encryption.en.md:232` | `key :[32]uint8_t` | accepted |  |  |  |  |
| `html/reading/encryption.en.md:278` | `key :[32]uint8_t` | accepted |  |  |  |  |
| `html/operators/image.en.md:58` | `Pixels:` | accepted |  |  |  |  |
| `html/reading/video-frames.en.md:435` | `fps :double video.pl_mpeg\plm_get_framerate(player)` | accepted |  |  |  |  |
| `html/reading/video-frames.en.md:494` | `stride :int 2 * 3` | accepted |  |  |  |  |
| `html/reading/video-frames.en.md:521` | `header :[]uchar [0x1a 0x45 0xdf 0xa3 0x87 0x42 0x82 0x84 119 101 98 109]` | accepted |  |  |  |  |
| `html/reading/pdf-print.en.md:523` | `pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdf_create(200 100 0)` | accepted |  |  |  |  |
| `html/reading/pdf-print.en.md:544` | `pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdfgen\pdf_create(200 100 0)` | accepted |  |  |  |  |
| `html/reading/pdf-print.en.md:568` | `pdf :@document.pdf\pdfgen\struct_pdf_doc document.pdf\pdfgen\pdf_create(200 100 0)` | accepted |  |  |  |  |
| `html/reading/files-paths.en.md:520` | `path :[]char "/sky/moon.txt\0"` | accepted |  |  |  |  |
| `html/reading/files-paths.en.md:539` | `base :[]char "/sky"` | accepted |  |  |  |  |
| `html/reading/files-paths.en.md:566` | `path :[]char "/sky/./moon.txt\0"` | accepted |  |  |  |  |
| `html/operators/image-gpu--buffers.en.md:24` | `Triangle:` | accepted |  |  |  |  |
| `html/operators/image-gpu--transforms.en.md:24` | `Viewport:` | accepted |  |  |  |  |
| `html/reading/key-value.en.md:378` | `connection := db.redis\hiredis\redisConnect("127.0.0.1" 6379)` | accepted |  |  |  |  |
| `html/reading/key-value.en.md:401` | `connection := db.redis\hiredis\redisConnect("127.0.0.1" 6379)` | accepted |  |  |  |  |
| `html/reading/key-value.en.md:445` | `connection := db.redis\hiredis\redisConnect("127.0.0.1" 6379)` | accepted |  |  |  |  |
| `html/operators/types.en.md:240` | `ArrayArgumentTransfer:` | accepted |  |  |  |  |
| `html/reading/events-async.en.md:325` | `net.dyad\dyad_init()` | accepted |  |  |  |  |
| `html/reading/events-async.en.md:345` | `net.dyad\dyad_init()` | accepted |  |  |  |  |
| `html/reading/events-async.en.md:369` | `net.dyad\dyad_init()` | accepted |  |  |  |  |
| `html/reading/threads-locks.en.md:349` | `if: os.thread\cute_sync\cute_lock(mutex) = 0` | accepted |  |  |  |  |
| `html/reading/threads-locks.en.md:371` | `previous :int os.thread\cute_sync\cute_atomic_add(counter 1)` | accepted |  |  |  |  |
| `html/reading/threads-locks.en.md:393` | `available :os.thread\cute_sync\cute_semaphore_t os.thread\cute_sync\cute_semaphore_create…` | accepted |  |  |  |  |
| `html/reading/http.en.md:332` | `net.curl\curl_global_init(0)` | accepted |  |  |  |  |
| `html/reading/http.en.md:351` | `net.curl\curl_global_init(0)` | accepted |  |  |  |  |
| `html/reading/http.en.md:389` | `net.curl\curl_global_init(0)` | accepted |  |  |  |  |
| `html/reading/mqtt.en.md:356` | `context :net.mqtt\coremqtt\MQTTContext_t` | accepted |  |  |  |  |
| `html/reading/mqtt.en.md:375` | `context :net.mqtt\coremqtt\MQTTContext_t` | accepted |  |  |  |  |
| `html/reading/mqtt.en.md:410` | `context :net.mqtt\coremqtt\MQTTContext_t` | accepted |  |  |  |  |
| `html/operators/image--colors.en.md:30` | `Red:` | accepted |  |  |  |  |
| `html/reading/names-addresses.en.md:211` | `literal :[]char "::1\0"` | accepted |  |  |  |  |
| `html/reading/names-addresses.en.md:231` | `address :[]uchar [0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1]` | accepted |  |  |  |  |
| `html/reading/names-addresses.en.md:261` | `channel :@net.dns\cares\ares_channel_t` | accepted |  |  |  |  |
| `html/reading/integration.en.md:106` | `math.integrate\lmx_sparse_gqu(3 @x[0] @w[0])` | accepted |  |  |  |  |
| `html/reading/integration.en.md:143` | `Standard\assert(math.integrate\lmx_stroud_cn_leg_03_1_size(2) = 4)` | accepted |  |  |  |  |
| `html/reading/integration.en.md:187` | `error :double` | accepted |  |  |  |  |
| `html/reading/hash-authentication.en.md:177` | `crypto.libsodium\init()` | accepted |  |  |  |  |
| `html/reading/hash-authentication.en.md:203` | `authKey :[32]uchar` | accepted |  |  |  |  |
| `html/reading/hash-authentication.en.md:243` | `hashKey :[32]uchar` | accepted |  |  |  |  |
| `html/reading/terminal.en.md:268` | `terminal :@ui.terminal\libvterm\VTerm ui.terminal\libvterm\vterm_new(2 8)` | accepted |  |  |  |  |
| `html/reading/terminal.en.md:305` | `cursor :ui.terminal\libvterm\VTermPos` | accepted |  |  |  |  |
| `html/reading/terminal.en.md:338` | `text :[]char "Aé猫"` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:35` | `x :int 5` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:42` | `Counter:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:50` | `Model:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:81` | `ptr :@` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:97` | `link :lmx @Model` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:122` | `Point:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:136` | `Record(count :int 3)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:140` | `Record: count :int 3` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:144` | `Record:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:168` | `S :@ (` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:189` | `SquareData:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:206` | `First:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:242` | `mark()` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:261` | `int: normal := 2 + 3 * 4, sequential := linear(2 + 3 * 4)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:288` | `operators:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:314` | `S: 2 + 3` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:322` | `1 + 2 + S + 4` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:331` | `1 + 2 + S1 S2 + 4` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:337` | `print(1 + 2 + S + 4)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:348` | `S1: 3 +` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:357` | `Producer:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:373` | `a + b` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:394` | `SumContext:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:417` | `call(code := @C)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:429` | `state :@ @closed` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:453` | `Model:` | not written yet, listed | 458:20 | form not written yet: a word glued after a closing bracket | no | The same declarations can be selected through a graph path and used as a call's DATA places: |
| `html/LMX_semantics_guide.en.md:500` | `f(a := 1, b := 2)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:522` | `PairData:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:537` | `Shared:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:552` | `Example:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:595` | `CodeGraph:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:648` | `SumSignature :: (int: a b; return: int)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:662` | `sumPtr(b := 3, a := 2)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:671` | `SelectSignature :: (count :int; text :[]char; return: int)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:681` | `PrioritiesTemplate:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:707` | `f :: (int -> (int int))` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:745` | `Worker:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:766` | `T :lmx` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:830` | `cycles:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:879` | `cycles\iterate(` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:910` | `p :@int` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:934` | `Half:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:949` | `p :@Model` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:974` | `var :[][3]int [1 2 3 4 5 6]` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:992` | `[][N]int: [1 2 3 4 5 6]` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1011` | `Struct[2] := [a b]` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1050` | `OverlapShift:` | not written yet, NOT listed | 1053:45 | form not written yet: a quoted text glued to what follows it | no | Shift the Array’s first four values one position to the right, leaving the first element in place: |
| `html/LMX_semantics_guide.en.md:1067` | `ScalarFill:` | not written yet, NOT listed | 1070:23 | form not written yet: a quoted text glued to what follows it | no | Fill the whole Array with one value, then change only its second element: |
| `html/LMX_semantics_guide.en.md:1108` | `Data:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1140` | `obj :[]int [1 2 3]` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1163` | `Identity:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1174` | `Arithmetic:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1188` | `light:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1224` | `Item:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1251` | `D :@ (` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1267` | `D :@ (` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1301` | `Source:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1335` | `Product:` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1394` | `result :@ trampoline(first)` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1399` | `answer :int trampoline(first)@` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1416` | `values :[]int [1 2 3]` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1434` | `wholeMatch(utf8Text("AB-09"), ((within("A", "Z") times 2) then "-" then (asciiDigit times…` | accepted |  |  |  |  |
| `html/LMX_semantics_guide.en.md:1463` | `send: exit(exit_code: a; stdout: ""; stderr: "")` | accepted |  |  |  |  |
| `html/reading/barcodes.en.md:311` | `if: image.code\qrcodegen_encodeText(@payload[0] @work[0] @code[0] QrcodeNative.qrcodegen_…` | accepted |  |  |  |  |
| `html/reading/barcodes.en.md:354` | `if: image.code\qrcodegen_encodeBinary(@data[0] 40 @code[0] QrcodeNative.qrcodegen_Ecc_MED…` | accepted |  |  |  |  |
| `html/reading/barcodes.en.md:387` | `encoder :@image.barcode\libdmtx\DmtxEncode image.barcode\dmtxEncodeCreate()` | accepted |  |  |  |  |
| `html/reading/checksums.en.md:206` | `data :[]uchar [77 79 79 78]` | accepted |  |  |  |  |
| `html/reading/checksums.en.md:225` | `data :[]uchar [77 79 79 78]` | accepted |  |  |  |  |
| `html/reading/checksums.en.md:257` | `[]uchar:` | accepted |  |  |  |  |
| `html/reading/fonts.en.md:336` | `int: ascent descent lineGap` | accepted |  |  |  |  |
| `html/reading/fonts.en.md:368` | `scale :float text.font\stbtt_ScaleForPixelHeight(@font 28.0)` | accepted |  |  |  |  |
| `html/reading/fonts.en.md:393` | `int: advance bearing` | accepted |  |  |  |  |
| `html/reading/jit-executables.en.md:284` | `compiler :@code.jit\sljit\struct_sljit_compiler code.jit\sljit\sljit_create_compiler(0)` | accepted |  |  |  |  |
| `html/reading/jit-executables.en.md:303` | `compiler :@code.jit\sljit\struct_sljit_compiler code.jit\sljit\sljit_create_compiler(0)` | accepted |  |  |  |  |
| `html/reading/jit-executables.en.md:333` | `compiler :@code.jit\sljit\struct_sljit_compiler code.jit\sljit\sljit_create_compiler(0)` | accepted |  |  |  |  |
| `html/reading/patterns-parsing.en.md:184` | `digits :[]char "[0-9]+\0"` | accepted |  |  |  |  |
| `html/reading/patterns-parsing.en.md:203` | `digits :[]char "[0-9]+\0"` | accepted |  |  |  |  |
| `html/reading/patterns-parsing.en.md:229` | `whole :[]char "^[0-9]+$\0"` | accepted |  |  |  |  |
| `html/reading/spatial-index.en.md:324` | `Standard\assert(geo.rtree_insert(tree @amin[0] @amax[0] @first))` | accepted |  |  |  |  |
| `html/reading/spatial-index.en.md:369` | `Standard\assert(geo.stringToH3("8928308280fffff" @cell) = H3Native.success())` | accepted |  |  |  |  |
| `html/reading/spatial-index.en.md:404` | `geo.collision\ccdVec3Set(@a 0 0 0)` | accepted |  |  |  |  |
| `html/reading/configuration.en.md:295` | `sourceBytes :[]char "retries = 3\n\0"` | accepted |  |  |  |  |
| `html/reading/configuration.en.md:317` | `sourceBytes :[]char "retries = 3\n\0"` | accepted |  |  |  |  |
| `html/reading/configuration.en.md:343` | `sourceBytes :[]char "retries = \"3\"\n\0"` | accepted |  |  |  |  |
| `html/reading/sensor-fusion.en.md:325` | `math.filter\kalman_correct(@filter @observation)` | accepted |  |  |  |  |
| `html/reading/sensor-fusion.en.md:358` | `angles :sensor.fusion\FusionEuler sensor.FusionQuaternionToEuler(q)` | accepted |  |  |  |  |
| `html/reading/sensor-fusion.en.md:387` | `math.linear\mf16_mul(@out @a @b)` | accepted |  |  |  |  |
| `html/reading/json.en.md:342` | `root :@document.json\cjson\cJSON document.json\cjson\ParseWithLength(input input_size)` | accepted |  |  |  |  |
| `html/reading/json.en.md:362` | `item :@document.json\cjson\cJSON document.json\cjson\GetObjectItemCaseSensitive(root name)` | accepted |  |  |  |  |
| `html/reading/json.en.md:391` | `root :@document.json\cjson\cJSON document.json\CreateObject()` | accepted |  |  |  |  |
| `html/reading/public-key.en.md:206` | `crypto.libsodium\init()` | accepted |  |  |  |  |
| `html/reading/public-key.en.md:232` | `message :[]uchar [77 111 111 110]` | accepted |  |  |  |  |
| `html/reading/public-key.en.md:259` | `crypto.libsodium\init()` | accepted |  |  |  |  |
| `html/reading/astronomy.en.md:128` | `double: base day fraction` | accepted |  |  |  |  |
| `html/reading/astronomy.en.md:161` | `Standard\assert(astro.eraJd2cal(base day @year @month @date @fraction) = 0)` | accepted |  |  |  |  |
| `html/reading/astronomy.en.md:192` | `orbit.parseLines(@tle @line1[0] @line2[0])` | accepted |  |  |  |  |
| `html/reading/memory.en.md:277` | `block :@ os.memory\tlsf\tlsf_malloc(pool 64)` | accepted |  |  |  |  |
| `html/reading/memory.en.md:297` | `allocated_bytes :size_t os.memory\tlsf\tlsf_block_size(block)` | accepted |  |  |  |  |
| `html/reading/memory.en.md:346` | `storage :@ Standard\malloc(8192)` | accepted |  |  |  |  |
| `html/reading/geodata.en.md:285` | `table :geo.shapelib\DBFHandle geo.DBFCreate("attributes.dbf")` | accepted |  |  |  |  |
| `html/reading/geodata.en.md:319` | `table := geo.DBFOpen("attributes.dbf" "rb")` | accepted |  |  |  |  |
| `html/reading/geodata.en.md:354` | `geo.geod_init(@earth 6378137.0 1.0 / 298.257223563)` | accepted |  |  |  |  |
| `html/reading/archives.en.md:260` | `tar :archive.microtar\mtar_t` | accepted |  |  |  |  |
| `html/reading/archives.en.md:281` | `tar :archive.microtar\mtar_t` | accepted |  |  |  |  |
| `html/reading/archives.en.md:313` | `tar :archive.microtar\mtar_t` | accepted |  |  |  |  |
| `html/reading/collisions.en.md:204` | `Standard\assert(geo.collision\cute_c2\c2CircletoCircle(a b))` | accepted |  |  |  |  |
| `html/reading/collisions.en.md:242` | `geo.collision\ccdVec3Set(@a 0 0 0)` | accepted |  |  |  |  |
| `html/reading/collisions.en.md:274` | `contour :[8]float [0, 0, 2, 0, 2, 2, 0, 2]` | accepted |  |  |  |  |
| `html/reading/elementary-functions.en.md:197` | `double:` | accepted |  |  |  |  |
| `html/reading/elementary-functions.en.md:232` | `coefficients :[3]double [2.0, -3.0, 5.0]` | accepted |  |  |  |  |
| `html/reading/elementary-functions.en.md:268` | `rotation :math.linear\linmath\quat [0.0, 0.0, 0.0, 1.0]` | accepted |  |  |  |  |
| `html/reading/fieldbus.en.md:245` | `device :net.modbus\nanomodbus\nmbs_t` | accepted |  |  |  |  |
| `html/reading/fieldbus.en.md:265` | `device :net.modbus\nanomodbus\nmbs_t` | accepted |  |  |  |  |
| `html/reading/fieldbus.en.md:302` | `device :net.modbus\nanomodbus\nmbs_t` | accepted |  |  |  |  |
| `html/reading/geodesy.en.md:196` | `geo.geod_init(@earth 6378137.0 1.0 / 298.257223563)` | accepted |  |  |  |  |
| `html/reading/geodesy.en.md:229` | `geo.geod_direct(@earth 0.0 0.0 bearing distance @latitude @longitude @endBearing)` | accepted |  |  |  |  |
| `html/reading/geodesy.en.md:257` | `fix :geo.minmea\struct_minmea_sentence_rmc` | accepted |  |  |  |  |
| `html/reading/optimization.en.md:156` | `parameters :math.optimize\liblbfgs\lbfgs_parameter_t` | accepted |  |  |  |  |
| `html/reading/optimization.en.md:211` | `parameters :[2]double [0, 0]` | accepted |  |  |  |  |
| `html/reading/optimization.en.md:243` | `[1]double:` | accepted |  |  |  |  |
| `html/reading/splines.en.md:113` | `spline :math.spline\tinyspline\tsBSpline math.spline\ts_bspline_init()` | accepted |  |  |  |  |
| `html/reading/splines.en.md:143` | `Standard\assert(math.spline\ts_bspline_eval(@spline 0.25 @net 0) = TinySplineNative.succe…` | accepted |  |  |  |  |
| `html/reading/splines.en.md:177` | `float:` | accepted |  |  |  |  |
| `html/reading/raster-vector.en.md:157` | `diagram :@image.svg\libsvgtiny\struct_svgtiny_diagram image.svg\svgtiny_create()` | accepted |  |  |  |  |
| `html/reading/raster-vector.en.md:195` | `pixels :[12]uint` | accepted |  |  |  |  |
| `html/reading/raster-vector.en.md:228` | `contour :[8]float [0, 0, 2, 0, 2, 2, 0, 2]` | accepted |  |  |  |  |
| `html/reading/spreadsheets.en.md:161` | `writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx" …` | accepted |  |  |  |  |
| `html/reading/spreadsheets.en.md:185` | `writer :document.sheet\xlsxio\xlsxiowriter document.sheet\xlsxiowrite_open("values.xlsx" …` | accepted |  |  |  |  |
| `html/reading/spreadsheets.en.md:215` | `reader :document.sheet\xlsxio\xlsxioreader document.sheet\xlsxioread_open("values.xlsx")` | accepted |  |  |  |  |
| `html/reading/special-functions.en.md:97` | `double:` | accepted |  |  |  |  |
| `html/reading/special-functions.en.md:131` | `double:` | accepted |  |  |  |  |
| `html/reading/special-functions.en.md:168` | `node :double 2.4048255576957728` | accepted |  |  |  |  |
| `html/reading/keys-randomness.en.md:163` | `crypto.libsodium\init()` | accepted |  |  |  |  |
| `html/reading/keys-randomness.en.md:183` | `index :uint32_t random.libsodium\randombytes_uniform(6)` | accepted |  |  |  |  |
| `html/reading/keys-randomness.en.md:212` | `key :[32]uchar` | accepted |  |  |  |  |
| `html/operators/image-hdf5.en.md:270` | `IndexedImage:` | accepted |  |  |  |  |
| `html/reading/music-synthesis.en.md:107` | `first :@audio.TinySoundFont\tml_message audio.TinySoundFont\tml_load_memory(@(SystemsFixt…` | accepted |  |  |  |  |
| `html/reading/music-synthesis.en.md:144` | `Standard\assert(audio.TinySoundFont\tml_get_info(first @channels @programs @notes @start …` | accepted |  |  |  |  |
| `html/reading/music-synthesis.en.md:172` | `audio.tsf_note_on(font 0 60 1.0)` | accepted |  |  |  |  |
| `html/reading/sprites.en.md:99` | `i :int 0` | accepted |  |  |  |  |
| `html/reading/sprites.en.md:143` | `image.stbrp_init_target(@context 8 8 @nodes[0] 8)` | accepted |  |  |  |  |
| `html/reading/sprites.en.md:179` | `sprite :@image.sprite\cute_aseprite\ase_t image.sprite\cute_aseprite\cute_aseprite_load_f…` | accepted |  |  |  |  |
| `html/reading/base64.en.md:119` | `input :[]uchar [77 97 110]` | accepted |  |  |  |  |
| `html/reading/base64.en.md:138` | `input :[]uchar [77 97 110]` | accepted |  |  |  |  |
| `html/reading/base64.en.md:168` | `textBytes :[]char "TWFu"` | accepted |  |  |  |  |
| `html/reading/differential-equations.en.md:140` | `context\function := LsodaNative.decayDerivative()` | accepted |  |  |  |  |
| `html/reading/differential-equations.en.md:180` | `Standard\assert(math.ode\lsoda(@context @state[0] @time 2) = 2)` | accepted |  |  |  |  |
| `html/reading/differential-equations.en.md:213` | `error :double` | accepted |  |  |  |  |
| `html/reading/embeddings.en.md:101` | `out :[2]float` | accepted |  |  |  |  |
| `html/reading/embeddings.en.md:142` | `Standard\assert(db.sql\open(":memory:", @database) = SqliteNative.SQLITE_OK())` | accepted |  |  |  |  |
| `html/reading/embeddings.en.md:173` | `math.linear\linmath\vec3_sub(difference target start)` | accepted |  |  |  |  |
| `html/reading/tilemaps.en.md:103` | `map :@document.map\cute_tiled\cute_tiled_map_t document.map\cute_tiled\cute_tiled_load_ma…` | accepted |  |  |  |  |
| `html/reading/tilemaps.en.md:141` | `image.stbrp_init_target(@context 8 8 @nodes[0] 8)` | accepted |  |  |  |  |
| `html/reading/tilemaps.en.md:169` | `Standard\assert(image.sdl\GetRectIntersection(@first @second @overlap))` | accepted |  |  |  |  |
| `html/reading/feedback-control.en.md:103` | `pid\Kp := 2` | accepted |  |  |  |  |
| `html/reading/feedback-control.en.md:144` | `Standard\assert(control.PIDController_Update(@pid 25 20) = 8)` | accepted |  |  |  |  |
| `html/reading/feedback-control.en.md:177` | `Standard\assert(control.PIDController_Update(@pid 25 24) = 2)` | accepted |  |  |  |  |
| `html/reading/markdown.en.md:109` | `source :[]char "*moon*\0"` | accepted |  |  |  |  |
| `html/reading/markdown.en.md:129` | `source :[]char "`*moon*`\0"` | accepted |  |  |  |  |
| `html/reading/markdown.en.md:153` | `source :[]char "*moon*"` | accepted |  |  |  |  |
| `html/operators/call.en.md:115` | `SumData:` | accepted |  |  |  |  |
| `html/operators/graph.en.md:104` | `Original:` | accepted |  |  |  |  |
| `html/introduction.en.md:2` | `observer:` | accepted |  |  |  |  |
| `html/introduction.en.md:42` | `light:` | accepted |  |  |  |  |
| `html/operators/sys.en.md:23` | `obj :[]int [1 2 3]` | accepted |  |  |  |  |
| `html/operators/sys.en.md:58` | `spelling :[]char sys.name(userField)` | accepted |  |  |  |  |
| `html/operators/archive.en.md:27` | `CompressionCapacity:` | accepted |  |  |  |  |

