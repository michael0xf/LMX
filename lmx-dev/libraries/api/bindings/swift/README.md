# Swift · LMX ABI 1

Run `sh check.sh /path/to/LMX-Embedded` with Swift 6 on Linux or macOS.
Compile `LMX.swift` with your application. Pass `-I /path/to/bindings/swift`
for the CLMX module map, `-Xcc -I/path/to/LMX-Embedded` for the headers and
`-L /path/to/LMX-Embedded -llmx` for the library. Include the SDK directory
in the runtime loader path.

~~~swift
let context = try Context()
let doc = try context.read("count: 0\n")
try doc.putLong("count", 1)
print(try doc.dump())
doc.release()
let reply = try context.request(source)
try context.close()
~~~

Keep a context between requests to preserve actor state. Serialize access
to a context and its values. ARC keeps the context alive for each Value.
Use release and close for explicit cleanup. A failed close can be retried.
The message method returns an owned document. The request method releases
the document after copying its UTF-8 reply to a Swift String.
Use nil for omitted call arguments and `try context.new(.null)` for LMX null.
Loader.check and Loader.apply return the loader's own exit code.
