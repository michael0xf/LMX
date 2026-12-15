# Documentation maintenance tools

The Python files in this directory maintain source listings, exact local mirrors,
source hashes and narrowly scoped host reference models. They do not implement
production P0, translation or the LMX runtime. A source synchronization result
must remain separate from an LMX execution result.

## Current example registration

Run registrars from the LMX project root. `--check` compares the expected files
without writing them. Canonical behavioral examples and checks remain LMX
`.lm3` sources under `docs/spec/examples`; Python only maintains their listings
and receipts.

- `python3 -B docs/spec/tools/register_array_expression_examples.py --check`
- `python3 -B docs/spec/tools/register_array_storage_examples.py --check`
- `python3 -B docs/spec/tools/register_assignment_examples.py --check`
- `python3 -B docs/spec/tools/register_expression_slices_examples.py --check`
- `python3 -B docs/spec/tools/register_operator_depth_examples.py --check`
- `python3 -B docs/spec/examples/data_frames/register.py --docs-only --check`
- `python3 -B docs/spec/examples/dynamic_binding/register.py --check`

## Structural L2 utility draft

`register_expression_slices_examples.lm2` is a source-only draft of the Python
registrar. Each helper is a DATA Structure with a `run` child; calls of these
helpers name that child explicitly. Types use the current prefix spelling.
CODE locals remain in `run`, independently of its parent DATA.

The source still needs the host-support helpers for files, paths, strings and
Windows text conversion; their implementations are not bundled with this port.
Compilation and runtime parity are **NOT_RUN**. The executable from the earlier
source edition was removed, because it cannot validate these edited bytes.
Use `register_expression_slices_examples.py` for current registration.
