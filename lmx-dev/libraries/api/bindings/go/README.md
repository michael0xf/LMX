# Go · LMX ABI 1

Use Go 1.20 or newer and a C compiler. Set CGO_CFLAGS to the SDK include
directory with -I and CGO_LDFLAGS to its library directory with -L.
Put the shared library on the dynamic loader path. Run the Linux or macOS
example with `sh check.sh /path/to/LMX-Embedded`.

~~~go
import lmx "github.com/michael0xf/LMX/lmx-dev/libraries/api/bindings/go"

func ask(message string) (string, error) {
    c, err := lmx.Open()
    if err != nil { return "", err }
    defer c.Close()
    return c.Request(message)
}
~~~

Request copies UTF-8 into a Go string. Message returns a Value for direct
field access. Close every Value (including lookups) before its Context.
Copies of the same Go handle share its close state. Check the error
from Context.Close if the actor may still have pending work. One mutex per
context serializes individual calls. Keep multi-step edits within one
goroutine or synchronize them explicitly. The optional arguments of Do
take nil to omit a parameter and New(Null) for an LMX null.
LoaderCheck and LoaderApply return the loader's own exit code.
