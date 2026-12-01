# Catalogue maintenance tools

The current generators and source checks are the `.py` programs in this
directory. They emit or inspect the current documented `.lmx` / `.lm3` forms.
Their source consistency results do not establish P0 parsing, translation,
LMX execution or native ABI acceptance.

## Retained historical bootstrap port

`check_lmx_sources.lm2` and its companion `check_lmx_sources.exe` are the
retained historical selfbuild port and executable. The source still contains
the old `fn`/type notation. They are archival implementation references,
not current LMX syntax examples, and this documentation migration neither
ports their compiler nor regenerates their executable.

Use `check_lmx_sources.py` for the current bounded source-layout check. It is
the maintained counterpart; its own docstring states the supported subset
and the limitations. Use `build_adapter_drafts.py --bindings-only` to rebuild
the current binding bodies while preserving the existing typed plans.
`check_adapter_drafts.py` then compares the canonical declarations, plans and
generated bodies, including the zero/singleton/mixed argument-vector cases.

Write fresh reports to new paths. Older validation receipts remain evidence
for their original inputs and must not be relabelled as runs of new sources.
