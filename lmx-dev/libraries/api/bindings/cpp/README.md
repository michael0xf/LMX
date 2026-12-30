# C++11 · LMX Embedded

Include both the SDK directory and the directory with lmx.hpp. Link the
same library as for a C client. On Linux or macOS run
`sh check.sh /path/to/LMX-Embedded`. On Windows link the import library
and place lmx.dll next to the executable.

~~~cpp
#include "lmx.hpp"
#include <iostream>

int main() {
    lmx::context c;
    auto doc = c.read("count: 1\n");
    doc.put("count", doc.get("count").as_long() + 1);
    std::cout << doc.dumps();
}
~~~

Values are move-only and hold the context alive. Destructors release
their handles. Use `c.message_text(source)` for an independent string or
`c.message(source)` for a document. Avoid overlapping calls on one
context. A failed operation throws `lmx::error` carrying the ABI status.
For observable shutdown errors call `c.close()` explicitly after the
last value goes out of scope. A busy context remains open for retry.
