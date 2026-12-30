# Rust · LMX ABI 1

A dependency-free Rust 2021 crate. From this directory on Linux or macOS run
`sh check.sh /path/to/LMX-Embedded`. For Cargo, use a path dependency on
this directory, add `-L native=/path/to/LMX-Embedded` to RUSTFLAGS and
put the shared library on the dynamic loader path.

~~~rust
fn ask(message: &str) -> lmx::Result<String> {
    let c = lmx::Context::open()?;
    c.request(message)
}
~~~

Keep Context between requests to preserve actor state. Message returns an
owned Value with a borrow of its context. Request returns a copied String.
Values and contexts release by Drop. Context::try_close reports a shutdown
error and returns the context so it can be retried. A context is confined
to one thread. Use None for omitted call arguments. Use
`c.new_value(lmx::Kind::Null)?` for an explicit null.
The loader helpers return the native loader exit code.
