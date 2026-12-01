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

## Preserved historical utility port

`register_expression_slices_examples.lm2` is a historical L2 port of the Python
registrar. Its header identifies that provenance; its `fn`-based declarations
belong to the earlier bootstrap syntax. The adjacent
`register_expression_slices_examples.exe` is also retained as a historical
utility artifact. Neither is a current-language example or evidence that the
current LMX grammar/runtime accepts that source.

Use `register_expression_slices_examples.py` for current registration. The
archival source and binary are preserved unchanged; the current example
catalogue names the Python command. A future port must be reviewed against the
current grammar before either historical artifact is advertised as executable
current LMX.
